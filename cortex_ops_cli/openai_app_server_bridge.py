from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from cortex.core import CortexKernel
from cortex.stop_payload import parse_stop_fields_json
from cortex.utils import _as_string_list, _unique_list

from ._openai_bridge_probe import probe_approval_blocking as _probe_approval_blocking_impl
from ._openai_bridge_probe import probe_model as _probe_model_impl
from ._openai_bridge_protocol import (
    AppServerClient,
    BridgeError,
    COMMAND_APPROVAL_METHOD,
    DEFAULT_APPROVAL_POLICY_CANDIDATES,
    FILE_CHANGE_APPROVAL_METHOD,
    execute_turn as _protocol_execute_turn,
    execute_thread_turn as _protocol_execute_thread_turn,
    initialize_app_server as _initialize_app_server,
    open_session as _protocol_open_session,
    start_thread_with_policy_fallback,
)

SCHEMA_VERSION = "openai_app_server_v1"
RUNTIME_MODE_NATIVE = "native"
RUNTIME_MODE_ASSISTED = "assisted"
ASSISTED_TERMINAL_STATE_COMPLETED = "completed"
ASSISTED_TERMINAL_STATE_STUCK = "stuck"
ASSISTED_TERMINAL_STATE_BOUNDED_HALT = "bounded_halt"
ASSISTED_TERMINAL_STATE_BOUNDED_INCOMPLETE = "bounded_incomplete"
_ASSISTED_CORRECTION_STOP_STAGES = {"repair", "reorient"}
_start_thread_with_policy_fallback = start_thread_with_policy_fallback
_OPENAI_BRIDGE_PROFILE_FILENAME = "cortex_openai_bridge.json"


_STOP_RESULT_FORWARD_KEYS = (
    "session_status",
    "proceed",
    "recommend_revert",
    "feedback_mode",
    "terminate_session",
    "stop_stage",
    "objective_gap_state",
    "objective_gap_signature",
    "objective_gap_reason",
    "repair_targets",
    "stuck_declared",
    "stuck_declaration",
    "structured_stop_violation",
    "challenge_coverage_missing",
    "requirement_audit_gap",
    "truth_claims_gap",
    "requirements_gate_gap",
    "contract_diagnostic",
    "stop_fields_fallback_used",
)


def _extract_stop_fields_from_final_text(final_text: str) -> tuple[dict[str, Any] | None, str, str]:
    parsed, marker_found, parse_error = parse_stop_fields_json(final_text)
    if parsed is not None:
        return dict(parsed), "payload.stop_fields", ""
    if marker_found:
        return None, "none", str(parse_error or "invalid_stop_fields_json")
    return None, "none", ""


def _bridge_stop_summary(stop_result: dict[str, Any]) -> dict[str, Any]:
    summary: dict[str, Any] = {}
    warnings = stop_result.get("warnings")
    if isinstance(warnings, list):
        normalized_warnings = [str(item) for item in warnings if str(item).strip()]
        if normalized_warnings:
            summary["warnings"] = normalized_warnings
    for key in _STOP_RESULT_FORWARD_KEYS:
        if key in stop_result:
            summary[key] = stop_result[key]
    return summary


def _approval_request_methods(turn_result: dict[str, Any]) -> list[str]:
    methods = {
        str(item.get("method") or "").strip()
        for item in (turn_result.get("approval_requests") or [])
        if isinstance(item, dict) and str(item.get("method") or "").strip()
    }
    return sorted(methods)


def _stop_result_detail(stop_result: dict[str, Any]) -> str:
    session_status = str(stop_result.get("session_status") or "").strip()
    if session_status:
        return session_status
    stop_stage = str(stop_result.get("stop_stage") or "").strip()
    if stop_stage:
        return stop_stage
    objective_gap_state = str(stop_result.get("objective_gap_state") or "").strip()
    if objective_gap_state:
        return objective_gap_state
    if bool(stop_result.get("stuck_declared")):
        return "stuck_declared"
    return ""


def _stop_result_class(*, turn_summary: dict[str, Any]) -> tuple[str, str]:
    stop_result = turn_summary["stop_result"]
    stop_fields_parse_error = str(turn_summary.get("stop_fields_parse_error") or "").strip()
    stop_fields_source = str(turn_summary.get("stop_fields_source") or "").strip()
    session_status = str(stop_result.get("session_status") or "").strip()

    if stop_fields_parse_error:
        return "malformed_stop_fields", stop_fields_parse_error
    if bool(stop_result.get("stuck_declared")) or str(stop_result.get("feedback_mode") or "") == "stuck":
        return "truthful_stuck", _stop_result_detail(stop_result) or "stuck"
    if session_status == "completed":
        return "completed", session_status
    if session_status == "failed_stop_contract":
        return "failed_stop_contract", session_status
    if bool(stop_result.get("structured_stop_violation")):
        if stop_fields_source == "none":
            return "failed_stop_contract", session_status or "structured_stop_violation"
        return "malformed_structured_stop", session_status or "structured_stop_violation"
    if bool(stop_result.get("terminate_session")) or str(stop_result.get("stop_stage") or "").strip() == "halt":
        return "bounded_halt", _stop_result_detail(stop_result)
    if session_status in {"missing_challenge_coverage", "failed_requirements"} or any(
        bool(stop_result.get(key))
        for key in (
            "challenge_coverage_missing",
            "requirement_audit_gap",
            "truth_claims_gap",
            "requirements_gate_gap",
        )
    ):
        return "semantic_gate_failure", _stop_result_detail(stop_result)
    if session_status == "needs_retry" or str(stop_result.get("stop_stage") or "").strip() in {
        "repair",
        "reorient",
    }:
        return "bounded_incomplete", _stop_result_detail(stop_result)
    return "nonclosing_stop", _stop_result_detail(stop_result)


def _bridge_error_class(message: str) -> str:
    normalized = str(message or "").strip().lower()
    if "timed out" in normalized or "timeout" in normalized:
        return "timeout"
    if any(
        token in normalized
        for token in (
            "json-rpc",
            "app-server",
            "stdout unavailable",
            "stdin unavailable",
            "invalid json-rpc payload",
        )
    ):
        return "transport_failure"
    return "host_failure"


def _kernel_pretool_decision(
    *,
    kernel: CortexKernel,
    session_id: str,
    method: str,
    params: dict[str, Any],
) -> tuple[bool, dict[str, Any]]:
    if method == COMMAND_APPROVAL_METHOD:
        command = str(params.get("command") or "")
        tool_name = "command_execution"
    elif method == FILE_CHANGE_APPROVAL_METHOD:
        command = "file_change"
        tool_name = "file_change"
    else:
        return True, {"warnings": [f"unhandled_approval_method:{method}"]}

    payload = {
        "session_id": session_id,
        "tool_name": tool_name,
        "command": command,
        "approval_method": method,
        "approval_id": str(params.get("approvalId") or ""),
        "item_id": str(params.get("itemId") or ""),
    }
    cwd = str(params.get("cwd") or "")
    if cwd:
        payload["cwd"] = cwd
    reason = str(params.get("reason") or "")
    if reason:
        payload["reason"] = reason
    grant_root = str(params.get("grantRoot") or "")
    if grant_root:
        payload["grant_root"] = grant_root
    if isinstance(params.get("networkApprovalContext"), dict):
        payload["network_approval_context_present"] = True
    if params.get("additionalPermissions"):
        payload["additional_permissions_present"] = True
    if params.get("proposedExecpolicyAmendment"):
        payload["proposed_execpolicy_amendment_present"] = True
    if params.get("proposedNetworkPolicyAmendments"):
        payload["proposed_network_policy_amendments_present"] = True
    kernel_response = kernel.dispatch("pre_tool_use", payload)
    return bool(kernel_response.get("proceed", True)), kernel_response


def _handle_post_tool(
    *,
    kernel: CortexKernel,
    session_id: str,
    item: dict[str, Any],
) -> None:
    if str(item.get("type") or "") != "commandExecution":
        return
    status = str(item.get("status") or "").strip().lower()
    mapped_status = "ok"
    if status in {"failed"}:
        mapped_status = "error"
    elif status in {"declined"}:
        mapped_status = "declined"
    kernel.dispatch(
        "post_tool_use",
        {
            "session_id": session_id,
            "tool_name": "command_execution",
            "status": mapped_status,
            "tool_response": {
                "stdout": str(item.get("aggregatedOutput") or ""),
                "stderr": "",
                "exit_code": item.get("exitCode"),
            },
            "command": str(item.get("command") or ""),
            "cwd": str(item.get("cwd") or ""),
            "raw_status": status,
        },
    )


def _normalize_command_for_witness(command: str) -> str:
    raw = str(command or "").strip()
    if not raw:
        return ""
    try:
        tokens = shlex.split(raw)
    except ValueError:
        return raw
    if len(tokens) >= 3 and Path(tokens[0]).name.lower() in {"bash", "sh", "zsh"} and tokens[1] == "-lc":
        inner = str(tokens[2]).strip()
        return inner or raw
    return raw


def _execute_turn(
    *,
    codex_bin: str,
    cwd: Path,
    prompt: str,
    model: str | None,
    timeout_seconds: float,
    approval_policy_candidates: tuple[str, ...] = DEFAULT_APPROVAL_POLICY_CANDIDATES,
    approval_handler: Any,
) -> dict[str, Any]:
    return _protocol_execute_turn(
        codex_bin=codex_bin,
        cwd=cwd,
        prompt=prompt,
        model=model,
        timeout_seconds=timeout_seconds,
        approval_policy_candidates=approval_policy_candidates,
        approval_handler=approval_handler,
        client_cls=AppServerClient,
    )


def _open_bridge_session(
    *,
    codex_bin: str,
    cwd: Path,
    model: str | None,
    timeout_seconds: float,
    approval_policy_candidates: tuple[str, ...],
) -> tuple[AppServerClient, str, str]:
    return _protocol_open_session(
        codex_bin=codex_bin,
        cwd=cwd,
        model=model,
        timeout_seconds=timeout_seconds,
        approval_policy_candidates=approval_policy_candidates,
        client_cls=AppServerClient,
    )


def _execute_thread_turn(
    *,
    client: AppServerClient,
    thread_id: str,
    cwd: Path,
    prompt: str,
    approval_policy_used: str,
    approval_policy_candidates: tuple[str, ...],
    approval_handler: Any,
) -> dict[str, Any]:
    return _protocol_execute_thread_turn(
        client=client,
        thread_id=thread_id,
        cwd=cwd,
        prompt=prompt,
        approval_policy_used=approval_policy_used,
        approval_policy_candidates=approval_policy_candidates,
        approval_handler=approval_handler,
    )


def _approval_handler_for_kernel(
    *,
    kernel: CortexKernel,
    coverage_gaps: list[str],
    session_id_holder: dict[str, str],
) -> Any:
    def _approval_handler(method: str, params: dict[str, Any]) -> tuple[str | dict[str, Any], dict[str, Any]]:
        thread_id = str(params.get("threadId") or "").strip()
        if thread_id:
            session_id_holder["value"] = thread_id
        session_id = session_id_holder["value"] or thread_id or f"openai-session-{int(time.time())}"
        proceed, kernel_response = _kernel_pretool_decision(
            kernel=kernel,
            session_id=session_id,
            method=method,
            params=params,
        )
        approval_transport = kernel_response.get("approval_transport")
        if not isinstance(approval_transport, (str, dict)):
            approval_transport = None
        if isinstance(approval_transport, (str, dict)):
            decision = approval_transport
        else:
            decision = "accept" if proceed else "decline"
        if method not in {COMMAND_APPROVAL_METHOD, FILE_CHANGE_APPROVAL_METHOD}:
            coverage_gaps.append(f"pre_tool_use_coverage_gap:{method}")
        return decision, kernel_response

    return _approval_handler


def _merge_turn_coverage(
    *,
    existing_gaps: list[str],
    turn_result: dict[str, Any],
) -> tuple[list[str], dict[str, Any], list[str], list[str]]:
    command_surface = turn_result.get("command_surface") if isinstance(turn_result.get("command_surface"), dict) else {}
    command_items_without_approval = [
        str(item)
        for item in command_surface.get("command_items_without_approval", [])
        if str(item).strip()
    ]
    nonblocking_declines = [
        str(item) for item in command_surface.get("nonblocking_declines", []) if str(item).strip()
    ]
    merged = list(existing_gaps)
    if command_items_without_approval:
        merged.append("pre_tool_use_partial_surface_trusted_commands")
    if nonblocking_declines:
        merged.append("pre_tool_use_nonblocking_approval")
    merged.extend(str(v) for v in turn_result.get("coverage_gaps") or [])
    return sorted(set(merged)), command_surface, command_items_without_approval, nonblocking_declines


def _dispatch_post_tool_events(
    *,
    kernel: CortexKernel,
    session_id: str,
    cwd: Path,
    turn_result: dict[str, Any],
) -> None:
    approval_command_by_item_id: dict[str, dict[str, str]] = {}
    for request in turn_result.get("approval_requests") or []:
        if not isinstance(request, dict):
            continue
        item_id = str(request.get("item_id") or "").strip()
        if not item_id:
            continue
        approval_command_by_item_id[item_id] = {
            "command": str(request.get("command") or "").strip(),
            "cwd": str(request.get("cwd") or "").strip(),
        }

    for item in turn_result.get("command_completion_items") or []:
        if not isinstance(item, dict):
            continue
        item_id = str(item.get("item_id") or "").strip()
        completion_command = str(item.get("command") or "").strip()
        completion_cwd = str(item.get("cwd") or "").strip()
        fallback_command = approval_command_by_item_id.get(item_id, {}).get("command", "")
        fallback_cwd = approval_command_by_item_id.get(item_id, {}).get("cwd", "")
        resolved_command = completion_command or fallback_command
        resolved_cwd = completion_cwd or fallback_cwd or str(cwd)
        normalized_command = _normalize_command_for_witness(resolved_command)
        _handle_post_tool(
            kernel=kernel,
            session_id=session_id,
            item={
                "type": "commandExecution",
                "status": item.get("status"),
                "exitCode": item.get("exit_code"),
                "aggregatedOutput": item.get("aggregated_output"),
                "command": normalized_command,
                "cwd": resolved_cwd,
            },
        )


def _collect_turn_summary(
    *,
    kernel: CortexKernel,
    cwd: Path,
    session_id: str,
    turn_result: dict[str, Any],
    coverage_gaps: list[str],
) -> dict[str, Any]:
    merged_coverage_gaps, command_surface, command_items_without_approval, nonblocking_declines = _merge_turn_coverage(
        existing_gaps=coverage_gaps,
        turn_result=turn_result,
    )
    _dispatch_post_tool_events(
        kernel=kernel,
        session_id=session_id,
        cwd=cwd,
        turn_result=turn_result,
    )
    final_text = str(turn_result.get("text") or "")
    stop_fields, stop_fields_source, stop_fields_parse_error = _extract_stop_fields_from_final_text(final_text)
    stop_payload: dict[str, Any] = {
        "session_id": session_id,
        "last_assistant_message": final_text,
        "final_text": final_text,
    }
    if stop_fields is not None:
        stop_payload["stop_fields"] = stop_fields
    stop_result = kernel.dispatch("stop", stop_payload)
    return {
        "text": final_text,
        "thread_id": turn_result.get("thread_id"),
        "turn_id": turn_result.get("turn_id"),
        "approval_policy_used": turn_result.get("approval_policy_used"),
        "coverage_gaps": merged_coverage_gaps,
        "command_surface": command_surface,
        "command_items_without_approval": command_items_without_approval,
        "nonblocking_declines": nonblocking_declines,
        "command_items_with_approval_count": len(command_surface.get("command_items_with_approval", [])),
        "command_items_without_approval_count": len(command_items_without_approval),
        "nonblocking_decline_count": len(nonblocking_declines),
        "duplicate_turn_completed_count": int(turn_result.get("duplicate_turn_completed_count") or 0),
        "approval_request_count": len(turn_result.get("approval_requests") or []),
        "approval_request_methods": _approval_request_methods(turn_result),
        "command_completion_count": len(turn_result.get("command_completion_items") or []),
        "file_change_completion_count": len(turn_result.get("file_change_completion_items") or []),
        "task_complete_fallback_used": bool(turn_result.get("task_complete_fallback_used")),
        "task_complete_fallback_count": int(turn_result.get("task_complete_fallback_count") or 0),
        "stop_fields_present": bool(stop_fields is not None),
        "stop_fields_parse_error": stop_fields_parse_error,
        "stop_fields_source": stop_fields_source,
        "elapsed_seconds": turn_result.get("elapsed_seconds"),
        "stop_result": stop_result,
    }


def _bridge_response(
    *,
    turn_summary: dict[str, Any],
    session_id: str,
    runtime_mode: str,
    elapsed_seconds: float | None,
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    stop_result_class, stop_result_detail = _stop_result_class(turn_summary=turn_summary)
    response = {
        "ok": True,
        "runtime_mode": runtime_mode,
        "text": turn_summary["text"],
        "session_id": session_id,
        "thread_id": turn_summary.get("thread_id"),
        "turn_id": turn_summary.get("turn_id"),
        "approval_policy_used": turn_summary.get("approval_policy_used"),
        "coverage_gaps": turn_summary["coverage_gaps"],
        "command_items_with_approval_count": int(turn_summary.get("command_items_with_approval_count") or 0),
        "command_items_without_approval_count": int(turn_summary.get("command_items_without_approval_count") or 0),
        "nonblocking_decline_count": int(turn_summary.get("nonblocking_decline_count") or 0),
        "duplicate_turn_completed_count": int(turn_summary.get("duplicate_turn_completed_count") or 0),
        "approval_request_count": int(turn_summary.get("approval_request_count") or 0),
        "approval_request_methods": list(turn_summary.get("approval_request_methods") or []),
        "command_completion_count": int(turn_summary.get("command_completion_count") or 0),
        "file_change_completion_count": int(turn_summary.get("file_change_completion_count") or 0),
        "stop_fields_present": bool(turn_summary.get("stop_fields_present")),
        "stop_fields_parse_error": str(turn_summary.get("stop_fields_parse_error") or ""),
        "stop_fields_source": str(turn_summary.get("stop_fields_source") or "none"),
        "task_complete_fallback_used": bool(turn_summary.get("task_complete_fallback_used")),
        "task_complete_fallback_count": int(turn_summary.get("task_complete_fallback_count") or 0),
        "stop_result_class": stop_result_class,
        "stop_result_detail": stop_result_detail,
        "elapsed_seconds": elapsed_seconds,
    }
    response.update(_bridge_stop_summary(turn_summary["stop_result"]))
    if extra:
        response.update(extra)
    return response


def _compose_assisted_initial_prompt(
    *,
    prompt: str,
    session_start_result: dict[str, Any],
) -> str:
    context_blocks = [
        str(block).strip()
        for block in session_start_result.get("context_blocks", [])
        if str(block).strip()
    ]
    completion_preview = str(session_start_result.get("completion_preview") or "").strip()
    evidence_expectation = str(session_start_result.get("evidence_expectation") or "").strip()
    warnings = [str(item).strip() for item in session_start_result.get("warnings", []) if str(item).strip()]
    lines = ["Cortex assisted runtime is active for this run."]
    if completion_preview:
        lines.extend(["", completion_preview])
    if evidence_expectation:
        lines.extend(["", evidence_expectation])
    lines.extend(["", "User task:", prompt])
    if context_blocks:
        lines.append("")
        lines.append("Cortex session context:")
        for block in context_blocks:
            lines.append(block)
            lines.append("")
        if lines[-1] == "":
            lines.pop()
    if warnings:
        lines.append("")
        lines.append("Session-start notes:")
        lines.extend(f"- {warning}" for warning in warnings[:6])
    return "\n".join(lines).strip()


def _assisted_required_requirement_ids(*, root: Path, cwd: Path, cli_ids: list[str]) -> list[str]:
    explicit_cli_ids = _unique_list(_as_string_list(cli_ids))
    if explicit_cli_ids:
        return explicit_cli_ids
    profile_path = (root / ".codex" / _OPENAI_BRIDGE_PROFILE_FILENAME).resolve()
    if not profile_path.exists():
        profile_path = (cwd / ".codex" / _OPENAI_BRIDGE_PROFILE_FILENAME).resolve()
    try:
        data = json.loads(profile_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    if not isinstance(data, dict):
        return []
    return _unique_list(_as_string_list(data.get("required_requirement_ids")))


def _assisted_feedback_items(
    stop_result: dict[str, Any],
    *,
    exclude: list[str] | None = None,
    include_warnings: bool = True,
    limit: int = 6,
) -> list[str]:
    items: list[tuple[str, str]] = []
    excluded = {
        token.strip().casefold()
        for token in (exclude or [])
        if token and token.strip()
    }

    def _diagnostic_text(value: Any) -> str:
        if value is None:
            return ""
        if isinstance(value, dict):
            gap_description = str(value.get("gap_description") or "").strip()
            if gap_description:
                return gap_description
            evidence_expected = value.get("evidence_expected")
            evidence_found = value.get("evidence_found")
            parts: list[str] = []
            if isinstance(evidence_expected, list) and evidence_expected:
                parts.append("expected: " + ", ".join(str(item).strip() for item in evidence_expected if str(item).strip()))
            if isinstance(evidence_found, list) and evidence_found:
                parts.append("found: " + ", ".join(str(item).strip() for item in evidence_found if str(item).strip()))
            if parts:
                return "; ".join(parts)
            return ""
        return str(value).strip()

    def _append_item(value: Any, *, label: str) -> None:
        token = _diagnostic_text(value)
        dedupe_key = token.casefold()
        if not token or dedupe_key in excluded:
            return
        rendered = f"{label}: {token}" if label else token
        items.append((dedupe_key, rendered))

    def _append_many(values: Any, *, label: str) -> None:
        if not isinstance(values, list):
            return
        for value in values:
            _append_item(value, label=label)

    _append_item(stop_result.get("contract_diagnostic"), label="Contract")
    _append_many(stop_result.get("challenge_diagnostics"), label="Challenge")
    _append_many(stop_result.get("requirement_audit_diagnostics"), label="Requirement audit")
    _append_many(stop_result.get("truth_claims_diagnostics"), label="Truth claims")
    if include_warnings:
        _append_many(stop_result.get("warnings"), label="Warning")

    unique: list[str] = []
    seen: set[str] = set()
    for dedupe_key, rendered in items:
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)
        unique.append(rendered if len(rendered) <= 320 else rendered[:317] + "...")
        if len(unique) >= limit:
            break
    return unique


def _kernel_repair_target_messages(stop_result: dict[str, Any]) -> list[str]:
    raw_targets = stop_result.get("repair_targets")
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
    return messages


def _compose_assisted_correction_prompt(*, stop_result: dict[str, Any]) -> str:
    stop_stage = str(stop_result.get("stop_stage") or "repair").strip() or "repair"
    objective_gap_reason = str(stop_result.get("objective_gap_reason") or "").strip()
    generic_reorient_reason = "The unresolved completion gap did not materially move."
    lines = [
        "Cortex assisted runtime correction pass.",
        "This is the one bounded corrective attempt for this run.",
        f"Cortex stop stage: {stop_stage}.",
    ]
    if stop_stage == "reorient":
        lines.append(
            "The prior attempt did not materially change the completion gap; change mechanism before claiming completion again."
        )
    if objective_gap_reason and objective_gap_reason != generic_reorient_reason:
        lines.extend(["", "Unresolved gap:", objective_gap_reason])
    repair_targets = _kernel_repair_target_messages(stop_result)
    if repair_targets:
        lines.append("")
        lines.append("Primary repair targets:")
        lines.extend(f"- {item}" for item in repair_targets)
        lines.append("")
        lines.append("Use the primary repair targets first. Residual findings below are supporting stop evidence, not new scope.")
    feedback_items = _assisted_feedback_items(
        stop_result,
        exclude=[objective_gap_reason, *repair_targets],
        include_warnings=not bool(repair_targets),
        limit=4 if repair_targets else 6,
    )
    if feedback_items:
        lines.append("")
        lines.append("Residual stop findings:" if repair_targets else "Kernel stop findings:")
        lines.extend(f"- {item}" for item in feedback_items)
    lines.extend(
        [
            "",
            "Use this one pass to either:",
            "- resolve the gap and finish with valid STOP_FIELDS_JSON",
            "- or end truthfully with STOP_FIELDS_JSON carrying the remaining failure or a truthful stuck_declaration",
        ]
    )
    return "\n".join(lines).strip()


def _is_completed_stop_result(stop_result: dict[str, Any]) -> bool:
    return str(stop_result.get("session_status") or "").strip() == "completed"


def _should_attempt_assisted_correction(stop_result: dict[str, Any]) -> bool:
    if _is_completed_stop_result(stop_result):
        return False
    if bool(stop_result.get("stuck_declared")):
        return False
    if bool(stop_result.get("terminate_session")):
        return False
    return str(stop_result.get("stop_stage") or "").strip() in _ASSISTED_CORRECTION_STOP_STAGES


def _assisted_terminal_state(stop_result: dict[str, Any]) -> str:
    if _is_completed_stop_result(stop_result):
        return ASSISTED_TERMINAL_STATE_COMPLETED
    if bool(stop_result.get("stuck_declared")) or str(stop_result.get("feedback_mode") or "") == "stuck":
        return ASSISTED_TERMINAL_STATE_STUCK
    stop_stage = str(stop_result.get("stop_stage") or "").strip()
    if stop_stage == "halt":
        return ASSISTED_TERMINAL_STATE_BOUNDED_HALT
    objective_gap_state = str(stop_result.get("objective_gap_state") or "").strip()
    if bool(stop_result.get("terminate_session")) or objective_gap_state in {
        "stagnant",
        "terminal_identical_gap",
    }:
        return ASSISTED_TERMINAL_STATE_BOUNDED_HALT
    return ASSISTED_TERMINAL_STATE_BOUNDED_INCOMPLETE


def _run_mode(args: argparse.Namespace) -> int:
    cwd = Path(args.cwd).resolve()
    kernel = CortexKernel(root=args.root, config_path=args.config_path, db_path=args.db_path)
    coverage_gaps: list[str] = []
    session_id_holder: dict[str, str] = {"value": ""}
    approval_handler = _approval_handler_for_kernel(
        kernel=kernel,
        coverage_gaps=coverage_gaps,
        session_id_holder=session_id_holder,
    )

    result = _execute_turn(
        codex_bin=args.codex_bin,
        cwd=cwd,
        prompt=args.prompt,
        model=args.model,
        timeout_seconds=float(args.timeout_seconds),
        approval_policy_candidates=_approval_policy_candidates_from_args(args),
        approval_handler=approval_handler,
    )
    session_id = session_id_holder["value"] or str(result.get("thread_id") or "")
    turn_summary = _collect_turn_summary(
        kernel=kernel,
        cwd=cwd,
        session_id=session_id,
        turn_result=result,
        coverage_gaps=coverage_gaps,
    )
    response = _bridge_response(
        turn_summary=turn_summary,
        session_id=session_id,
        runtime_mode=RUNTIME_MODE_NATIVE,
        elapsed_seconds=turn_summary.get("elapsed_seconds"),
    )
    print(json.dumps(response, sort_keys=True))
    return 0


def _run_assisted_mode(args: argparse.Namespace) -> int:
    cwd = Path(args.cwd).resolve()
    root = Path(args.root).resolve()
    kernel = CortexKernel(root=args.root, config_path=args.config_path, db_path=args.db_path)
    coverage_gaps: list[str] = []
    session_id_holder: dict[str, str] = {"value": ""}
    approval_policy_candidates = _approval_policy_candidates_from_args(args)
    approval_handler = _approval_handler_for_kernel(
        kernel=kernel,
        coverage_gaps=coverage_gaps,
        session_id_holder=session_id_holder,
    )
    started_at = time.time()
    client: AppServerClient | None = None
    try:
        client, thread_id, approval_policy_used = _open_bridge_session(
            codex_bin=args.codex_bin,
            cwd=cwd,
            model=args.model,
            timeout_seconds=float(args.timeout_seconds),
            approval_policy_candidates=approval_policy_candidates,
        )
        session_id_holder["value"] = thread_id
        session_start_payload: dict[str, Any] = {
            "session_id": thread_id,
            "task": args.prompt,
            "objective": args.prompt,
            "runtime_mode": RUNTIME_MODE_ASSISTED,
            "stop_trailer_marker": "STOP_FIELDS_JSON",
        }
        required_requirement_ids = _assisted_required_requirement_ids(
            root=root,
            cwd=cwd,
            cli_ids=list(getattr(args, "required_requirement_ids", []) or []),
        )
        if required_requirement_ids:
            session_start_payload["required_requirement_ids"] = required_requirement_ids
        session_start_result = kernel.dispatch(
            "session_start",
            session_start_payload,
        )
        initial_prompt = _compose_assisted_initial_prompt(
            prompt=args.prompt,
            session_start_result=session_start_result,
        )
        first_turn_result = _execute_thread_turn(
            client=client,
            thread_id=thread_id,
            cwd=cwd,
            prompt=initial_prompt,
            approval_policy_used=approval_policy_used,
            approval_policy_candidates=approval_policy_candidates,
            approval_handler=approval_handler,
        )
        first_turn_summary = _collect_turn_summary(
            kernel=kernel,
            cwd=cwd,
            session_id=thread_id,
            turn_result=first_turn_result,
            coverage_gaps=coverage_gaps,
        )
        final_turn_summary = first_turn_summary
        correction_triggered = False
        if _should_attempt_assisted_correction(first_turn_summary["stop_result"]):
            correction_triggered = True
            correction_prompt = _compose_assisted_correction_prompt(
                stop_result=first_turn_summary["stop_result"]
            )
            second_turn_result = _execute_thread_turn(
                client=client,
                thread_id=thread_id,
                cwd=cwd,
                prompt=correction_prompt,
                approval_policy_used=approval_policy_used,
                approval_policy_candidates=approval_policy_candidates,
                approval_handler=approval_handler,
            )
            final_turn_summary = _collect_turn_summary(
                kernel=kernel,
                cwd=cwd,
                session_id=thread_id,
                turn_result=second_turn_result,
                coverage_gaps=first_turn_summary["coverage_gaps"],
            )
            final_turn_summary = {
                **final_turn_summary,
                "command_items_with_approval_count": (
                    int(first_turn_summary.get("command_items_with_approval_count") or 0)
                    + int(final_turn_summary.get("command_items_with_approval_count") or 0)
                ),
                "command_items_without_approval_count": (
                    int(first_turn_summary.get("command_items_without_approval_count") or 0)
                    + int(final_turn_summary.get("command_items_without_approval_count") or 0)
                ),
                "nonblocking_decline_count": (
                    int(first_turn_summary.get("nonblocking_decline_count") or 0)
                    + int(final_turn_summary.get("nonblocking_decline_count") or 0)
                ),
                "duplicate_turn_completed_count": (
                    int(first_turn_summary.get("duplicate_turn_completed_count") or 0)
                    + int(final_turn_summary.get("duplicate_turn_completed_count") or 0)
                ),
                "approval_request_count": (
                    int(first_turn_summary.get("approval_request_count") or 0)
                    + int(final_turn_summary.get("approval_request_count") or 0)
                ),
                "approval_request_methods": sorted(
                    {
                        *list(first_turn_summary.get("approval_request_methods") or []),
                        *list(final_turn_summary.get("approval_request_methods") or []),
                    }
                ),
                "command_completion_count": (
                    int(first_turn_summary.get("command_completion_count") or 0)
                    + int(final_turn_summary.get("command_completion_count") or 0)
                ),
                "file_change_completion_count": (
                    int(first_turn_summary.get("file_change_completion_count") or 0)
                    + int(final_turn_summary.get("file_change_completion_count") or 0)
                ),
                "task_complete_fallback_used": bool(
                    first_turn_summary.get("task_complete_fallback_used")
                    or final_turn_summary.get("task_complete_fallback_used")
                ),
                "task_complete_fallback_count": (
                    int(first_turn_summary.get("task_complete_fallback_count") or 0)
                    + int(final_turn_summary.get("task_complete_fallback_count") or 0)
                ),
            }
        elapsed_seconds = round(time.time() - started_at, 6)
        response = _bridge_response(
            turn_summary=final_turn_summary,
            session_id=thread_id,
            runtime_mode=RUNTIME_MODE_ASSISTED,
            elapsed_seconds=elapsed_seconds,
            extra={
                "session_start_completion_preview_present": bool(
                    str(session_start_result.get("completion_preview") or "").strip()
                ),
                "session_start_evidence_expectation_present": bool(
                    str(session_start_result.get("evidence_expectation") or "").strip()
                ),
                "session_start_required_requirement_ids": list(
                    session_start_result.get("required_requirement_ids") or []
                ),
                "session_start_completion_preview_line_count": len(
                    [
                        line
                        for line in str(session_start_result.get("completion_preview") or "").splitlines()
                        if line.strip()
                    ]
                ),
                "turn_attempt_count": 2 if correction_triggered else 1,
                "correction_triggered": correction_triggered,
                "assisted_terminal_state": _assisted_terminal_state(final_turn_summary["stop_result"]),
                "session_start_context_block_count": len(
                    [
                        str(block).strip()
                        for block in session_start_result.get("context_blocks", [])
                        if str(block).strip()
                    ]
                ),
                "session_start_warning_count": len(
                    [str(item).strip() for item in session_start_result.get("warnings", []) if str(item).strip()]
                ),
                "initial_stop_stage": first_turn_summary["stop_result"].get("stop_stage"),
                "initial_objective_gap_reason": first_turn_summary["stop_result"].get("objective_gap_reason"),
                "initial_repair_targets": list(first_turn_summary["stop_result"].get("repair_targets") or []),
            },
        )
        print(json.dumps(response, sort_keys=True))
        return 0
    finally:
        if client is not None:
            client.close()


def _probe_approval_blocking(args: argparse.Namespace) -> int:
    return _probe_approval_blocking_impl(
        args=args,
        target_approval_method=(
            FILE_CHANGE_APPROVAL_METHOD
            if str(getattr(args, "approval_method", "command")) == "file_change"
            else COMMAND_APPROVAL_METHOD
        ),
        execute_turn=_execute_turn,
        approval_policy_candidates_from_args=_approval_policy_candidates_from_args,
    )


def _probe_model(args: argparse.Namespace) -> int:
    return _probe_model_impl(
        args=args,
        app_server_client_cls=AppServerClient,
        initialize_app_server=_initialize_app_server,
        bridge_error_cls=BridgeError,
        run_exec=subprocess.run,
    )


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run")
    run.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    run.add_argument("--codex-bin", default="codex")
    run.add_argument("--cwd", default=".")
    run.add_argument("--root", default=".")
    run.add_argument("--config-path")
    run.add_argument("--db-path")
    run.add_argument("--model")
    run.add_argument("--prompt", required=True)
    run.add_argument("--timeout-seconds", type=float, default=180.0)
    run.add_argument(
        "--approval-policy-candidates",
        default=",".join(DEFAULT_APPROVAL_POLICY_CANDIDATES),
        help="Comma-delimited thread/start approvalPolicy fallback order.",
    )

    run_assisted = sub.add_parser("run-assisted")
    run_assisted.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    run_assisted.add_argument("--codex-bin", default="codex")
    run_assisted.add_argument("--cwd", default=".")
    run_assisted.add_argument("--root", default=".")
    run_assisted.add_argument("--config-path")
    run_assisted.add_argument("--db-path")
    run_assisted.add_argument("--model")
    run_assisted.add_argument("--prompt", required=True)
    run_assisted.add_argument("--timeout-seconds", type=float, default=180.0)
    run_assisted.add_argument(
        "--required-requirement-id",
        dest="required_requirement_ids",
        action="append",
        default=[],
        help="Explicit requirement_audit ids to pass into assisted session start.",
    )
    run_assisted.add_argument(
        "--approval-policy-candidates",
        default=",".join(DEFAULT_APPROVAL_POLICY_CANDIDATES),
        help="Comma-delimited thread/start approvalPolicy fallback order.",
    )

    probe = sub.add_parser("probe-approval-blocking")
    probe.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    probe.add_argument("--codex-bin", default="codex")
    probe.add_argument("--cwd", default=".")
    probe.add_argument("--model")
    probe.add_argument("--timeout-seconds", type=float, default=180.0)
    probe.add_argument("--prompt", default="")
    probe.add_argument(
        "--approval-method",
        choices=["command", "file_change"],
        default="command",
        help="Approval family to probe. Use file_change for targeted file-write approval checks.",
    )
    probe.add_argument(
        "--approval-policy-candidates",
        default=",".join(DEFAULT_APPROVAL_POLICY_CANDIDATES),
        help="Comma-delimited thread/start approvalPolicy fallback order.",
    )

    probe_model = sub.add_parser("probe-model")
    probe_model.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    probe_model.add_argument("--codex-bin", default="codex")
    probe_model.add_argument("--cwd", default=".")
    probe_model.add_argument("--model", required=True)
    probe_model.add_argument("--timeout-seconds", type=float, default=180.0)

    return parser.parse_args(argv)


def _approval_policy_candidates_from_args(args: argparse.Namespace) -> tuple[str, ...]:
    raw = getattr(args, "approval_policy_candidates", None)
    if raw is None:
        return DEFAULT_APPROVAL_POLICY_CANDIDATES
    if isinstance(raw, str):
        parsed = tuple(token.strip() for token in raw.split(",") if token.strip())
        return parsed or DEFAULT_APPROVAL_POLICY_CANDIDATES
    if isinstance(raw, (list, tuple)):
        parsed = tuple(str(token).strip() for token in raw if str(token).strip())
        return parsed or DEFAULT_APPROVAL_POLICY_CANDIDATES
    return DEFAULT_APPROVAL_POLICY_CANDIDATES


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        if args.command == "run":
            return _run_mode(args)
        if args.command == "run-assisted":
            return _run_assisted_mode(args)
        if args.command == "probe-approval-blocking":
            return _probe_approval_blocking(args)
        if args.command == "probe-model":
            return _probe_model(args)
        raise BridgeError(f"Unsupported command: {args.command}")
    except BridgeError as exc:
        message = str(exc)
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": message,
                    "error_class": _bridge_error_class(message),
                }
            ),
            file=sys.stderr,
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
