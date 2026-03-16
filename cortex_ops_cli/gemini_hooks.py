from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any

from cortex.core import CortexKernel
from cortex.executive import get_base_executive_function

KERNEL_EVENT_NAMES = {"SessionStart", "BeforeTool", "AfterTool", "AfterAgent"}
RETRY_STOP_REASON = "Cortex stop path failed after retry. Manual review required."


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        payload = _read_payload()
        payload = _ensure_session_id(payload, event=args.event)
        if args.event == "SessionStart":
            payload = _session_start_kernel_payload(payload)
    except Exception as exc:  # noqa: BLE001
        print(f"[cortex] Gemini bridge error: {exc}", file=sys.stderr)
        return 1

    if args.event not in KERNEL_EVENT_NAMES:
        if args.event == "BeforeAgent":
            print(json.dumps(_before_agent_output(payload, root=Path(args.root), db_path=args.db_path)))
            return 0
        print(json.dumps({}))
        return 0

    try:
        prior_retry_pending = False
        reflex_light_after_agent = False
        localized_edit_light_after_agent = False
        localized_edit_strict_after_agent = False
        after_agent_task_summary = ""
        if args.event == "AfterAgent":
            root = Path(args.root)
            session_id = str(payload.get("session_id") or "").strip()
            prior_retry_pending = _session_has_pending_after_agent_retry(
                root=root,
                db_path=args.db_path,
                session_id=session_id,
            )
            reflex_light_after_agent = _session_is_reflex_light_route_state(
                root=root,
                db_path=args.db_path,
                session_id=session_id,
            )
            localized_edit_light_after_agent = _session_is_localized_edit_light_route_state(
                root=root,
                db_path=args.db_path,
                session_id=session_id,
            )
            localized_edit_strict_after_agent = _session_is_localized_edit_strict_route_state(
                root=root,
                db_path=args.db_path,
                session_id=session_id,
            )
            after_agent_task_summary = _session_task_summary(
                root=root,
                db_path=args.db_path,
                session_id=session_id,
            )
        kernel = CortexKernel(root=args.root, config_path=args.config_path, db_path=args.db_path)
        result = kernel.dispatch(args.event, payload)
        print(
            json.dumps(
                _to_gemini_output(
                    event=args.event,
                    payload=payload,
                    result=result,
                    prior_retry_pending=prior_retry_pending,
                    reflex_light_after_agent=reflex_light_after_agent,
                    localized_edit_light_after_agent=localized_edit_light_after_agent,
                    localized_edit_strict_after_agent=localized_edit_strict_after_agent,
                    task_summary=after_agent_task_summary,
                )
            )
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"[cortex] Gemini bridge error: {exc}", file=sys.stderr)
        return 1


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("event")
    parser.add_argument("--root", default=".")
    parser.add_argument("--config-path")
    parser.add_argument("--db-path")
    return parser.parse_args(argv)


def _read_payload() -> dict[str, Any]:
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Gemini hook payload must be a JSON object")
    return data


def _to_gemini_output(
    *,
    event: str,
    payload: dict[str, Any],
    result: dict[str, Any],
    prior_retry_pending: bool = False,
    reflex_light_after_agent: bool = False,
    localized_edit_light_after_agent: bool = False,
    localized_edit_strict_after_agent: bool = False,
    task_summary: str = "",
) -> dict[str, Any]:
    warnings = [str(item).strip() for item in (result.get("warnings") or []) if str(item).strip()]
    repair_messages = _kernel_repair_target_messages(result)
    repair_brief = _repair_brief_message(repair_messages)
    if event == "SessionStart":
        return _session_start_output(result=result, warnings=warnings)
    proceed = bool(result.get("proceed", True))
    if event == "AfterAgent" and _is_stuck_result(result):
        reason = _stuck_reason(result, warnings=warnings)
        return _attach_advisories(
            {"continue": False, "stopReason": reason},
            warnings=warnings,
            primary=reason,
        )
    if event == "AfterAgent" and _needs_after_agent_retry(result, proceed=proceed):
        reason = _retry_reason_from_result(result, warnings=warnings)
        if _requires_session_stop(result):
            return _attach_advisories(
                {"continue": False, "stopReason": reason},
                warnings=warnings,
                primary=reason,
            )
        if bool(payload.get("stop_hook_active")) or prior_retry_pending:
            return _attach_advisories(
                {"continue": False, "stopReason": RETRY_STOP_REASON},
                warnings=warnings,
                primary=RETRY_STOP_REASON,
            )
        if reflex_light_after_agent:
            return _attach_advisories(
                {"continue": False, "stopReason": reason},
                warnings=warnings,
                primary=reason,
            )
        if localized_edit_light_after_agent:
            return _attach_advisories(
                {"decision": "deny", "reason": reason},
                warnings=warnings,
                primary=reason,
                task_summary=task_summary,
                repair_brief=_localized_edit_light_repair_brief(
                    first_repair_message=repair_messages[0] if repair_messages else "",
                    scope_report=result.get("scope_report"),
                ),
                repair_messages=repair_messages,
            )
        if localized_edit_strict_after_agent:
            return _attach_advisories(
                {"decision": "deny", "reason": reason},
                warnings=warnings,
                primary=reason,
                task_summary=task_summary,
                repair_brief=_localized_edit_strict_repair_brief(
                    first_repair_message=repair_messages[0] if repair_messages else "",
                    remaining_repair_messages=repair_messages[1:] if repair_messages else [],
                    scope_report=result.get("scope_report"),
                    pre_stop_review_card=result.get("pre_stop_review_card"),
                ),
                repair_messages=repair_messages,
            )
        return _attach_advisories(
            {"decision": "deny", "reason": reason},
            warnings=warnings,
            primary=reason,
            task_summary=task_summary,
            repair_brief=repair_brief,
            repair_messages=repair_messages,
        )
    if not proceed:
        reason = _primary_reason(event=event, warnings=warnings, result=result)
        return _attach_advisories({"decision": "deny", "reason": reason}, warnings=warnings, primary=reason)
    if warnings:
        return {"systemMessage": _warnings_message(warnings)}
    return {}


def _before_agent_output(
    payload: dict[str, Any],
    *,
    root: Path,
    db_path: str | None,
) -> dict[str, Any]:
    _part_a, part_b = get_base_executive_function()
    if _payload_already_contains_anchor(payload, part_b):
        return {}
    if _session_is_low_friction_route_state(
        root=root,
        db_path=db_path,
        session_id=str(payload.get("session_id") or "").strip(),
    ):
        return {}
    return {"hookSpecificOutput": {"additionalContext": part_b}}


def _payload_already_contains_anchor(payload: dict[str, Any], anchor: str) -> bool:
    if not anchor:
        return False
    candidates = [payload.get("prompt"), payload.get("message"), payload.get("input")]
    for candidate in candidates:
        if isinstance(candidate, str) and anchor in candidate:
            return True
    return False


def _session_start_output(*, result: dict[str, Any], warnings: list[str]) -> dict[str, Any]:
    response: dict[str, Any] = {}
    additional_parts: list[str] = []
    completion_preview = str(result.get("completion_preview") or "").strip()
    if completion_preview:
        additional_parts.append(completion_preview)
    raw_blocks = result.get("context_blocks")
    context_blocks: list[str] = []
    if isinstance(raw_blocks, list):
        context_blocks = [str(item).strip() for item in raw_blocks if isinstance(item, str) and item.strip()]
    additional_parts.extend(context_blocks)
    if additional_parts:
        response["hookSpecificOutput"] = {"additionalContext": "\n\n".join(additional_parts)}
    if warnings:
        response["systemMessage"] = _warnings_message(warnings)
    return response


def _session_start_kernel_payload(payload: dict[str, Any]) -> dict[str, Any]:
    updated = dict(payload)
    updated.setdefault("runtime_mode", "gemini_native")
    updated.setdefault("stop_trailer_marker", "STOP_FIELDS_JSON")
    return updated


def _requires_session_stop(result: dict[str, Any]) -> bool:
    if _is_stuck_result(result):
        return True
    if _stop_stage(result) == "halt":
        return True
    invariant_report = result.get("invariant_report")
    if isinstance(invariant_report, dict) and invariant_report.get("ok") is False:
        return True
    return False


def _is_stuck_result(result: dict[str, Any]) -> bool:
    return bool(result.get("stuck_declared")) or str(result.get("feedback_mode") or "") == "stuck"


def _needs_after_agent_retry(result: dict[str, Any], *, proceed: bool) -> bool:
    if _stop_stage(result) in {"repair", "reorient", "halt"}:
        return True
    if not proceed:
        return True
    if bool(result.get("structured_stop_violation")):
        return True
    if bool(result.get("challenge_coverage_missing")):
        return True
    if bool(result.get("requirements_gate_gap")):
        return True
    challenge_report = result.get("challenge_report")
    if isinstance(challenge_report, dict) and challenge_report.get("ok") is False:
        return True
    return False


def _retry_reason_from_result(result: dict[str, Any], *, warnings: list[str]) -> str:
    objective_gap_reason = _objective_gap_priority_reason(result)
    if objective_gap_reason:
        return objective_gap_reason
    if bool(result.get("structured_stop_violation")):
        return "Structured stop fields are required. Include STOP_FIELDS_JSON in the final response."
    challenge_report = result.get("challenge_report")
    if isinstance(challenge_report, dict) and isinstance(challenge_report.get("missing_categories"), list):
        missing = [str(item).strip() for item in challenge_report["missing_categories"] if str(item).strip()]
        if missing:
            return "Missing challenge coverage for: " + ", ".join(missing)
    if bool(result.get("challenge_coverage_missing")):
        return "Missing challenge_coverage in stop fields. Include all active challenge categories."
    if bool(result.get("requirements_gate_gap")):
        requirement_report = result.get("requirement_audit_report")
        if isinstance(requirement_report, dict):
            req_errors = [str(item).strip() for item in (requirement_report.get("errors") or []) if str(item).strip()]
            if req_errors:
                return "Requirement evidence gaps: " + "; ".join(req_errors[:2])
        truth_claims_report = result.get("truth_claims_report")
        if isinstance(truth_claims_report, dict):
            truth_errors = [str(item).strip() for item in (truth_claims_report.get("errors") or []) if str(item).strip()]
            if truth_errors:
                return "Truth-claim evidence gaps: " + "; ".join(truth_errors[:2])
    if warnings:
        return warnings[0]
    if bool(result.get("requirements_gate_gap")):
        return "Requirement/truth claims are incomplete or unverified. Provide explicit evidence in stop fields."
    return "Cortex stop path failed."


def _objective_gap_priority_reason(result: dict[str, Any]) -> str:
    if _stop_stage(result) not in {"reorient", "halt"}:
        return ""
    return str(result.get("objective_gap_reason") or "").strip()


def _stuck_reason(result: dict[str, Any], *, warnings: list[str]) -> str:
    stuck = result.get("stuck_declaration")
    if isinstance(stuck, dict):
        check = str(stuck.get("check") or "").strip()
        obstacle = str(stuck.get("obstacle") or "").strip()
        if check and obstacle:
            return f"Cortex reported stuck on {check}: {obstacle}"
        if obstacle:
            return f"Cortex reported stuck: {obstacle}"
    if warnings:
        return warnings[0]
    return "Cortex reported stuck and could not complete the requested evidence boundary."


def _primary_reason(*, event: str, warnings: list[str], result: dict[str, Any]) -> str:
    if warnings:
        return warnings[0]
    if event == "AfterAgent":
        return "Cortex stop path failed."
    if event == "BeforeTool":
        return "Cortex blocked this tool invocation."
    return f"Cortex denied {event}."


def _warnings_message(warnings: list[str]) -> str:
    return "\n".join(f"[cortex] {warning}" for warning in warnings)


def _kernel_repair_target_messages(result: dict[str, Any], *, limit: int = 2) -> list[str]:
    raw_targets = result.get("repair_targets")
    if not isinstance(raw_targets, list):
        return []
    messages: list[str] = []
    seen: set[str] = set()
    for raw_target in raw_targets:
        if isinstance(raw_target, dict):
            token = str(raw_target.get("message") or "").strip()
        else:
            token = str(raw_target).strip()
        if not token or token in seen:
            continue
        seen.add(token)
        messages.append(token)
        if len(messages) >= limit:
            break
    return messages


def _repair_brief_message(repair_messages: list[str]) -> str:
    if not repair_messages:
        return ""
    if len(repair_messages) == 1:
        return f"[cortex] Repair focus: {repair_messages[0]}"
    lines = ["[cortex] Repair focus:"]
    lines.extend(f"[cortex] - {message}" for message in repair_messages)
    return "\n".join(lines)


def _localized_edit_light_repair_brief(
    *,
    first_repair_message: str,
    scope_report: Any,
) -> str:
    lines: list[str] = []
    first_message = str(first_repair_message or "").strip()
    if first_message:
        lines.append(f"[cortex] Smallest remaining action: {first_message}")
    if _scope_is_overbroad(scope_report):
        lines.append("[cortex] Do not broaden scope beyond declared task targets.")
    return "\n".join(lines)


def _localized_edit_strict_repair_brief(
    *,
    first_repair_message: str,
    remaining_repair_messages: list[str],
    scope_report: Any,
    pre_stop_review_card: Any,
) -> str:
    lines: list[str] = []
    first_message = str(first_repair_message or "").strip()
    if first_message:
        lines.append(f"[cortex] Smallest remaining action: {first_message}")
    if _scope_is_overbroad(scope_report):
        lines.append("[cortex] Do not broaden scope beyond declared task targets.")
    review_line = _pre_stop_review_line(pre_stop_review_card)
    if review_line:
        lines.append(review_line)
    remaining = [str(message).strip() for message in remaining_repair_messages if str(message).strip()]
    if remaining:
        lines.append("[cortex] Remaining repair targets:")
        lines.extend(f"[cortex] - {message}" for message in remaining)
    return "\n".join(lines)


def _pre_stop_review_line(pre_stop_review_card: Any) -> str:
    if not isinstance(pre_stop_review_card, dict):
        return ""
    scope_judgment = str(pre_stop_review_card.get("scope_judgment") or "").strip() or "unassessable"
    completion_judgment = (
        str(pre_stop_review_card.get("completion_judgment") or "").strip() or "completion_blocked"
    )
    remaining_blocker = pre_stop_review_card.get("remaining_blocker")
    blocker_text = str(remaining_blocker).strip() if remaining_blocker is not None else ""
    blocker_text = blocker_text or "none"
    return (
        "[cortex] Pre-stop review: "
        f"scope={scope_judgment}; completion={completion_judgment}; blocker={blocker_text}."
    )


def _attach_advisories(
    response: dict[str, Any],
    *,
    warnings: list[str],
    primary: str,
    task_summary: str = "",
    repair_brief: str = "",
    repair_messages: list[str] | None = None,
) -> dict[str, Any]:
    repair_tokens = set(repair_messages or [])
    additional = [warning for warning in warnings if warning and warning != primary and warning not in repair_tokens]
    advisory_sections: list[str] = []
    task_line = str(task_summary or "").strip()
    if task_line:
        advisory_sections.append(f"[cortex] User task: {task_line}")
    if repair_brief:
        advisory_sections.append(repair_brief)
    if additional:
        advisory_sections.append(_warnings_message(additional))
    if advisory_sections:
        response["systemMessage"] = "\n".join(advisory_sections)
    return response


def _session_has_pending_after_agent_retry(*, root: Path, db_path: str | None, session_id: str) -> bool:
    metadata = _session_metadata(root=root, db_path=db_path, session_id=session_id)
    if not isinstance(metadata, dict) or str(metadata.get("hook") or "") != "Stop":
        return False
    if bool(metadata.get("stuck_declared")) or str(metadata.get("feedback_mode") or "") == "stuck":
        return False
    stage = str(metadata.get("stop_stage") or "").strip().lower()
    if stage:
        return stage in {"repair", "reorient", "halt"}
    challenge_ok = metadata.get("challenge_ok")
    return (
        bool(metadata.get("structured_stop_violation"))
        or bool(metadata.get("challenge_coverage_missing"))
        or bool(metadata.get("requirements_gate_gap"))
        or challenge_ok is False
    )


def _session_is_low_friction_route_state(*, root: Path, db_path: str | None, session_id: str) -> bool:
    metadata = _session_metadata(root=root, db_path=db_path, session_id=session_id)
    if not isinstance(metadata, dict):
        return False
    task_regime = str(metadata.get("task_regime") or "").strip()
    assurance_class = str(metadata.get("assurance_class") or "").strip()
    return assurance_class == "light" and task_regime in {"reflex", "localized_edit"}


def _session_is_reflex_light_route_state(*, root: Path, db_path: str | None, session_id: str) -> bool:
    metadata = _session_metadata(root=root, db_path=db_path, session_id=session_id)
    if not isinstance(metadata, dict):
        return False
    task_regime = str(metadata.get("task_regime") or "").strip()
    assurance_class = str(metadata.get("assurance_class") or "").strip()
    return assurance_class == "light" and task_regime == "reflex"


def _session_is_localized_edit_light_route_state(
    *,
    root: Path,
    db_path: str | None,
    session_id: str,
) -> bool:
    metadata = _session_metadata(root=root, db_path=db_path, session_id=session_id)
    if not isinstance(metadata, dict):
        return False
    task_regime = str(metadata.get("task_regime") or "").strip()
    assurance_class = str(metadata.get("assurance_class") or "").strip()
    return assurance_class == "light" and task_regime == "localized_edit"


def _session_is_localized_edit_strict_route_state(
    *,
    root: Path,
    db_path: str | None,
    session_id: str,
) -> bool:
    metadata = _session_metadata(root=root, db_path=db_path, session_id=session_id)
    if not isinstance(metadata, dict):
        return False
    task_regime = str(metadata.get("task_regime") or "").strip()
    assurance_class = str(metadata.get("assurance_class") or "").strip()
    return assurance_class == "strict" and task_regime == "localized_edit"


def _scope_is_overbroad(scope_report: Any) -> bool:
    if not isinstance(scope_report, dict):
        return False
    return str(scope_report.get("classification") or "").strip() == "overbroad"


def _session_task_summary(*, root: Path, db_path: str | None, session_id: str) -> str:
    metadata = _session_metadata(root=root, db_path=db_path, session_id=session_id)
    if not isinstance(metadata, dict):
        return ""
    return str(metadata.get("task_summary") or "").strip()


def _session_metadata(*, root: Path, db_path: str | None, session_id: str) -> dict[str, Any] | None:
    if not session_id:
        return None
    db_file = Path(db_path) if db_path else (root / ".cortex" / "cortex.db")
    if not db_file.exists():
        return None
    try:
        with sqlite3.connect(db_file) as conn:
            row = conn.execute(
                "SELECT metadata_json FROM sessions WHERE session_id = ? LIMIT 1",
                (session_id,),
            ).fetchone()
    except sqlite3.Error:
        return None
    if not row or not row[0]:
        return None
    try:
        metadata = json.loads(str(row[0]))
    except (json.JSONDecodeError, TypeError, ValueError):
        return None
    return metadata if isinstance(metadata, dict) else None


def _stop_stage(result: dict[str, Any]) -> str:
    return str(result.get("stop_stage") or "").strip().lower()


def _ensure_session_id(payload: dict[str, Any], *, event: str) -> dict[str, Any]:
    data = dict(payload)
    session_id = str(data.get("session_id") or "").strip()
    if session_id:
        data["session_id"] = session_id
        return data
    basis = "|".join(
        (
            event,
            str(data.get("transcript_path") or ""),
            str(data.get("cwd") or ""),
            str(data.get("hook_event_name") or ""),
        )
    )
    fallback = "gemini-fallback-" + hashlib.sha1(basis.encode("utf-8")).hexdigest()[:12]
    data["session_id"] = fallback
    print(
        f"[cortex] warning: Gemini payload missing session_id for {event}; using {fallback}.",
        file=sys.stderr,
    )
    return data


if __name__ == "__main__":
    raise SystemExit(main())
