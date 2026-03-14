from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from cortex.core import CortexKernel

HOOK_SCHEMA_NATIVE = "native_hook_v1"
HOOK_SCHEMA_LEGACY = "legacy_json_v0"
_NATIVE_ALIAS = "".join(["cl", "aude_native_v1"])
_STOP_PRIORITY_PREFIXES = (
    "Structured stop payload is required",
    "Strict mode rejects Stop message-fallback payloads",
    "Truth claims reported gaps:",
    "Requirement audit reported gaps:",
    "Missing challenge coverage for categories:",
    "Challenge coverage '",
    "Stop attempt is highly similar to the previous failed Stop;",
)
_STOP_IGNORED_PREFIXES = ("Using ", "Truth claims note:", "Requirement audit note:")


def run_hook(
    *,
    hook_name: str,
    event_name: str,
    argv: list[str] | None = None,
) -> int:
    args = _parse_args(argv)
    try:
        if args.adapter is not None:
            raise ValueError(
                "--adapter is no longer supported. Configure [runtime].adapter in cortex.toml."
            )
        payload = _read_stdin_json()
        kernel = CortexKernel(root=args.root, config_path=args.config)
        result = kernel.dispatch(event_name, payload)
        result = _legacy_hook_name_override(hook_name=hook_name, result=result)
        print(json.dumps(_format_hook_output(hook_name=hook_name, result=result, schema_version=args.schema_version)))
        return 0
    except Exception as exc:  # noqa: BLE001
        print(json.dumps(_format_hook_error(hook_name=hook_name, error=str(exc), schema_version=args.schema_version)))
        return 1


def _read_stdin_json() -> dict[str, object]:
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Hook payload must be a JSON object")
    return data


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--root", default=".")
    parser.add_argument("--config")
    parser.add_argument("--adapter")
    parser.add_argument("--schema-version", default=HOOK_SCHEMA_LEGACY)
    args = parser.parse_args([] if argv is None else argv)
    args.schema_version = _normalize_schema_version(str(args.schema_version))
    return args


def _normalize_schema_version(raw: str) -> str:
    schema_version = str(raw or "").strip()
    if schema_version in {HOOK_SCHEMA_NATIVE, _NATIVE_ALIAS}:
        return HOOK_SCHEMA_NATIVE
    if schema_version == HOOK_SCHEMA_LEGACY:
        return HOOK_SCHEMA_LEGACY
    raise ValueError(
        "Unsupported --schema-version. Use one of: "
        f"{HOOK_SCHEMA_NATIVE}, {_NATIVE_ALIAS}, {HOOK_SCHEMA_LEGACY}"
    )


def _format_hook_output(*, hook_name: str, result: dict[str, Any], schema_version: str) -> dict[str, Any]:
    if schema_version == HOOK_SCHEMA_LEGACY:
        return result
    warnings = _warning_strings(result)
    if hook_name == "SessionStart":
        return _native_session_start_output(result)
    if hook_name == "PreToolUse":
        proceed = bool(result.get("proceed", True))
        decision = "allow" if proceed else "deny"
        output: dict[str, Any] = {
            "permissionDecision": decision,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": decision,
            },
        }
        if not proceed:
            output["hookSpecificOutput"]["permissionDecisionReason"] = _primary_reason(hook_name, result)
        return output
    if hook_name == "PostToolUseFailure":
        return _native_post_tool_use_failure_output(result)
    if hook_name in {"PostToolUse", "Stop"}:
        reason = _primary_reason(hook_name, result)
        repair_messages: list[str] = []
        repair_brief = ""
        if hook_name == "Stop" and _stop_stage(result) in {"repair", "reorient"}:
            repair_messages = _kernel_repair_target_messages(result)
            repair_brief = _repair_brief_message(repair_messages)
        if hook_name == "Stop" and _is_stuck_result(result):
            return {"continue": False, "stopReason": reason}
        if hook_name == "Stop" and _stop_stage(result) == "halt":
            return {"continue": False, "stopReason": reason}
        if bool(result.get("proceed", True)):
            return {}
        if hook_name == "Stop":
            response = {"decision": "block", "reason": reason}
            if not repair_brief:
                return response
            return _attach_advisories(
                response,
                warnings=warnings,
                primary=reason,
                repair_brief=repair_brief,
                repair_messages=repair_messages,
            )
        return {"decision": "block", "reason": reason}
    return result


def _format_hook_error(*, hook_name: str, error: str, schema_version: str) -> dict[str, Any]:
    if schema_version == HOOK_SCHEMA_LEGACY:
        return {"ok": False, "hook": hook_name, "error": error}
    if hook_name == "PreToolUse":
        return {
            "permissionDecision": "deny",
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": error,
            }
        }
    if hook_name == "SessionStart":
        return {"systemMessage": error}
    if hook_name == "PostToolUseFailure":
        return {"systemMessage": error}
    if hook_name in {"PostToolUse", "Stop"}:
        return {"decision": "block", "reason": error}
    return {"decision": "block", "reason": error}


def _legacy_hook_name_override(*, hook_name: str, result: dict[str, Any]) -> dict[str, Any]:
    if hook_name != "PostToolUseFailure":
        return result
    updated = dict(result)
    updated["hook"] = hook_name
    return updated


def _native_session_start_output(result: dict[str, Any]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    additional_parts: list[str] = []
    completion_preview = str(result.get("completion_preview") or "").strip()
    if completion_preview:
        additional_parts.append(completion_preview)
    raw_blocks = result.get("context_blocks")
    if isinstance(raw_blocks, list):
        additional_parts.extend(
            str(item).strip() for item in raw_blocks if isinstance(item, str) and str(item).strip()
        )
    if additional_parts:
        output["hookSpecificOutput"] = {
            "hookEventName": "SessionStart",
            "additionalContext": "\n\n".join(additional_parts),
        }
    warnings = _warning_strings(result)
    if warnings:
        output["systemMessage"] = _warnings_message(warnings)
    return output


def _native_post_tool_use_failure_output(result: dict[str, Any]) -> dict[str, Any]:
    warnings = _warning_strings(result)
    if not warnings:
        return {}
    return {
        "hookSpecificOutput": {
            "hookEventName": "PostToolUseFailure",
            "additionalContext": _warnings_message(warnings),
        }
    }


def _primary_reason(hook_name: str, result: dict[str, Any]) -> str:
    if _is_stuck_result(result):
        return _stuck_reason(result)
    if hook_name == "Stop":
        stop_reason = _stop_reason(result)
        if stop_reason:
            return stop_reason
    warning = next((item for item in _warning_strings(result) if item), "")
    if warning:
        return warning
    if hook_name == "Stop":
        return "Cortex stop path blocked completion."
    if hook_name == "PostToolUse":
        return "Cortex post-tool gate blocked continuation."
    return "Cortex denied tool execution."


def _stop_reason(result: dict[str, Any]) -> str | None:
    objective_gap_reason = _objective_gap_priority_reason(result)
    if objective_gap_reason:
        return objective_gap_reason
    warnings = _warning_strings(result)
    warning = next((item for item in warnings if item.startswith(_STOP_PRIORITY_PREFIXES)), None)
    if warning:
        return warning
    return next((item for item in warnings if not item.startswith(_STOP_IGNORED_PREFIXES)), None)


def _objective_gap_priority_reason(result: dict[str, Any]) -> str:
    if _stop_stage(result) not in {"reorient", "halt"}:
        return ""
    return str(result.get("objective_gap_reason") or "").strip()


def _stop_stage(result: dict[str, Any]) -> str:
    return str(result.get("stop_stage") or "").strip().lower()


def _is_stuck_result(result: dict[str, Any]) -> bool:
    return bool(result.get("stuck_declared")) or str(result.get("feedback_mode") or "") == "stuck"


def _warning_strings(result: dict[str, Any]) -> list[str]:
    warnings = result.get("warnings")
    if not isinstance(warnings, list):
        return []
    return [str(raw_warning or "").strip() for raw_warning in warnings if str(raw_warning or "").strip()]


def _stuck_reason(result: dict[str, Any]) -> str:
    stuck = result.get("stuck_declaration")
    if isinstance(stuck, dict):
        check = str(stuck.get("check") or "").strip()
        obstacle = str(stuck.get("obstacle") or "").strip()
        if check and obstacle:
            return f"Cortex reported stuck on {check}: {obstacle}"
        if obstacle:
            return f"Cortex reported stuck: {obstacle}"
    return "Cortex reported stuck and could not complete the requested evidence boundary."


def _warnings_message(warnings: list[str]) -> str:
    return "\n".join(warning for warning in warnings if warning).strip()


def _kernel_repair_target_messages(result: dict[str, Any], *, limit: int = 2) -> list[str]:
    raw_targets = result.get("repair_targets")
    if not isinstance(raw_targets, list):
        return []
    messages: list[str] = []
    seen: set[str] = set()
    for raw_target in raw_targets:
        token = str(raw_target.get("message") if isinstance(raw_target, dict) else raw_target or "").strip()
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
        return f"Repair focus: {repair_messages[0]}"
    lines = ["Repair focus:"]
    lines.extend(f"- {message}" for message in repair_messages)
    return "\n".join(lines)


def _attach_advisories(
    response: dict[str, Any],
    *,
    warnings: list[str],
    primary: str,
    repair_brief: str = "",
    repair_messages: list[str] | None = None,
) -> dict[str, Any]:
    repair_tokens = set(repair_messages or [])
    additional = [warning for warning in warnings if warning and warning != primary and warning not in repair_tokens]
    advisory_sections: list[str] = []
    if repair_brief:
        advisory_sections.append(repair_brief)
    if additional:
        advisory_sections.append(_warnings_message(additional))
    if advisory_sections:
        response["systemMessage"] = "\n".join(advisory_sections)
    return response
