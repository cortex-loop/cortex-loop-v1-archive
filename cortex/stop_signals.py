from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any

from .utils import _as_string_list

_CHALLENGE_EXPECTED_RE = re.compile(r"^challenge_coverage\.(?P<category>.+)=true$")
_CHALLENGE_VERIFIABLE_RE = re.compile(r"^verifiable evidence for challenge '(?P<category>.+)'$")
_REQUIREMENT_EVIDENCE_RE = re.compile(r"^verified evidence for requirement '(?P<item_id>.+)'$")
_REQUIREMENT_GAP_RE = re.compile(r"^gap description for requirement '(?P<item_id>.+)'$")
_REQUIREMENT_ID_RE = re.compile(r"^requirement '(?P<item_id>.+)'")


def build_stop_attempt_signature(
    *,
    challenge_coverage: Mapping[str, Any] | None,
    witness: Mapping[str, list[str]] | None,
    truth_claims_payload: Mapping[str, Any] | None,
    failed_approach: Mapping[str, Any] | None,
    observed_modified_files: list[str] | None,
) -> dict[str, Any]:
    challenge_shape: list[str] = []
    if isinstance(challenge_coverage, Mapping):
        for category in sorted(str(key).strip() for key in challenge_coverage.keys()):
            raw = challenge_coverage.get(category)
            if isinstance(raw, Mapping):
                challenge_shape.append(f"{category}:covered={bool(raw.get('covered', False))}")
            else:
                challenge_shape.append(f"{category}:covered={bool(raw)}")

    witnessed_commands = sorted(
        {
            normalize_stop_command_signal(command)
            for command in _as_string_list((witness or {}).get("commands"))
            if normalize_stop_command_signal(command)
        }
    )
    file_signal = sorted(
        {
            path
            for path in (
                _as_string_list((truth_claims_payload or {}).get("modified_files"))
                + _as_string_list((failed_approach or {}).get("files"))
                + _as_string_list(observed_modified_files)
            )
            if path
        }
    )
    return {
        "challenge_shape": challenge_shape,
        "witnessed_commands": witnessed_commands,
        "file_signal": file_signal,
    }


def build_objective_gap_signature(
    *,
    stop_source: str,
    stop_fields_fallback_used: bool,
    structured_stop_violation: bool,
    strict_message_fallback_violation: bool,
    challenge_report: Any,
    challenge_diagnostics: list[dict[str, Any]],
    missing_challenge_coverage: bool,
    requirement_audit_payload: Mapping[str, Any] | None,
    requirement_audit: Any,
    required_requirement_ids: list[str],
    truth_claims_report: Mapping[str, Any] | None,
    truth_claims_gap: bool,
    invariant_report: Any,
) -> dict[str, list[str]]:
    signature = {
        "contract": _contract_gap_entries(
            stop_source=stop_source,
            stop_fields_fallback_used=stop_fields_fallback_used,
            structured_stop_violation=structured_stop_violation,
            strict_message_fallback_violation=strict_message_fallback_violation,
        ),
        "challenges": _challenge_gap_entries(
            challenge_report=challenge_report,
            challenge_diagnostics=challenge_diagnostics,
            missing_challenge_coverage=missing_challenge_coverage,
        ),
        "requirements": _requirement_gap_entries(
            requirement_audit_payload=requirement_audit_payload,
            requirement_audit=requirement_audit,
            required_requirement_ids=required_requirement_ids,
        ),
        "truth_claims": _truth_claims_gap_entries(
            truth_claims_report=truth_claims_report,
            truth_claims_gap=truth_claims_gap,
        ),
        "invariants": _invariant_gap_entries(invariant_report=invariant_report),
    }
    return normalize_objective_gap_signature(signature)


def normalize_objective_gap_signature(signature: Mapping[str, Any] | None) -> dict[str, list[str]]:
    if not isinstance(signature, Mapping):
        return {}
    normalized: dict[str, list[str]] = {}
    for key in ("contract", "challenges", "requirements", "truth_claims", "invariants"):
        values = sorted({str(value).strip() for value in _as_string_list(signature.get(key)) if str(value).strip()})
        if values:
            normalized[key] = values
    return normalized


def objective_gap_materially_changed(
    previous: Mapping[str, Any] | None,
    current: Mapping[str, Any] | None,
) -> bool:
    return normalize_objective_gap_signature(previous) != normalize_objective_gap_signature(current)


def classify_strategy_alignment(
    *,
    previous_signature: Mapping[str, Any] | None,
    previous_attempts: int,
    current_signature: Mapping[str, Any] | None,
    session_status: str,
    stuck_declared: bool,
) -> tuple[str, int, str]:
    normalized_current = normalize_objective_gap_signature(current_signature)
    if session_status == "completed":
        return "aligned", 0, "Objective gap resolved; session completed."
    if stuck_declared or session_status == "stuck":
        return "aligned", 0, "Truthful stuck outcome ended retry escalation for this unresolved gap."
    if not normalized_current:
        return "aligned", 0, "No unresolved objective gap remained after stop evaluation."

    if previous_attempts <= 0 or objective_gap_materially_changed(previous_signature, normalized_current):
        attempts = 1
    else:
        attempts = previous_attempts + 1

    if attempts >= 3:
        return (
            "misaligned",
            attempts,
            "Unresolved objective gap is unchanged across 3+ failed stops; reassess the goal, mechanism, and whether the current path is actually solving the task.",
        )
    if attempts == 2:
        return (
            "stagnant",
            attempts,
            "Unresolved objective gap is unchanged across 2 failed stops; local activity is not reducing the real gap.",
        )
    return "aligned", attempts, "Unresolved objective gap identified; first failed stop for this gap."


def stop_attempt_similarity(previous: Mapping[str, Any] | None, current: Mapping[str, Any]) -> float | None:
    if not isinstance(previous, Mapping):
        return None
    scores = [
        _signal_jaccard(previous.get("challenge_shape"), current.get("challenge_shape")),
        _signal_jaccard(previous.get("witnessed_commands"), current.get("witnessed_commands")),
        _signal_jaccard(previous.get("file_signal"), current.get("file_signal")),
    ]
    present_scores = [score for score in scores if score is not None]
    return round(sum(present_scores) / len(present_scores), 3) if present_scores else None


def normalize_stop_command_signal(command: str) -> str:
    return " ".join(str(command).strip().lower().split())


def _signal_jaccard(left: Any, right: Any) -> float | None:
    left_set = set(_as_string_list(left))
    right_set = set(_as_string_list(right))
    if not left_set and not right_set:
        return None
    union = left_set | right_set
    if not union:
        return None
    return len(left_set & right_set) / len(union)


def _contract_gap_entries(
    *,
    stop_source: str,
    stop_fields_fallback_used: bool,
    structured_stop_violation: bool,
    strict_message_fallback_violation: bool,
) -> list[str]:
    if not structured_stop_violation:
        return []
    if strict_message_fallback_violation:
        return ["strict_message_fallback_rejected"]
    if stop_fields_fallback_used or stop_source == "message_fallback":
        return ["trailer_fallback_rejected"]
    return ["missing_structured_stop_fields"]


def _challenge_gap_entries(
    *,
    challenge_report: Any,
    challenge_diagnostics: list[dict[str, Any]],
    missing_challenge_coverage: bool,
) -> list[str]:
    if _has_invalid_challenge_shape(challenge_diagnostics):
        return ["__all__:invalid_shape"]
    if challenge_report is None:
        return ["__all__:missing"] if missing_challenge_coverage else []

    diagnostics_by_category = {
        category: _challenge_failure_class(category=category, diagnostics=challenge_diagnostics)
        for category in getattr(challenge_report, "missing_categories", [])
    }
    entries: list[str] = []
    unverified = set(getattr(challenge_report, "unverified_categories", []))
    uncheckable = set(getattr(challenge_report, "uncheckable_categories", []))
    for category in sorted(set(getattr(challenge_report, "missing_categories", []))):
        if category in unverified or category in uncheckable:
            failure_class = "unverified"
        else:
            failure_class = diagnostics_by_category.get(category, "uncovered")
        entries.append(f"{category}:{failure_class}")
    return entries


def _requirement_gap_entries(
    *,
    requirement_audit_payload: Mapping[str, Any] | None,
    requirement_audit: Any,
    required_requirement_ids: list[str],
) -> list[str]:
    if not getattr(requirement_audit, "gap", False) and not getattr(requirement_audit, "missing", False):
        return []

    details = getattr(requirement_audit, "details", None)
    errors = [str(item).strip() for item in _as_string_list((details or {}).get("errors")) if str(item).strip()]
    entries: set[str] = set()

    if getattr(requirement_audit, "missing", False):
        if required_requirement_ids:
            entries.update(f"{item_id}:missing" for item_id in sorted(set(required_requirement_ids)))
        else:
            entries.add("__audit__:missing")
        return sorted(entries)

    if details and isinstance(details, Mapping):
        entries.update(
            f"{item_id}:missing"
            for item_id in sorted({str(item).strip() for item in _as_string_list(details.get("missing_required_ids")) if str(item).strip()})
        )

    items = []
    if isinstance(requirement_audit_payload, Mapping) and isinstance(requirement_audit_payload.get("items"), list):
        items = [item for item in requirement_audit_payload["items"] if isinstance(item, Mapping)]
    if not items and getattr(requirement_audit, "gap", False):
        entries.add("__audit__:incomplete")

    for index, item in enumerate(items):
        item_id = str(item.get("id") or "").strip() or f"__item_{index}__"
        status = str(item.get("status") or "").strip().lower()
        if status == "fail":
            entries.add(f"{item_id}:fail")
            if not str(item.get("gap") or "").strip():
                entries.add(f"{item_id}:incomplete")
            continue
        if status == "pass":
            if not _as_string_list(item.get("evidence")):
                entries.add(f"{item_id}:incomplete")
            elif _requirement_has_unverified_error(item_id=item_id, errors=errors):
                entries.add(f"{item_id}:unverified")
            continue
        entries.add(f"{item_id}:incomplete")

    if _has_requirement_audit_incomplete_error(errors):
        entries.add("__audit__:incomplete")
    return sorted(entries)


def _truth_claims_gap_entries(
    *,
    truth_claims_report: Mapping[str, Any] | None,
    truth_claims_gap: bool,
) -> list[str]:
    if not truth_claims_gap or not isinstance(truth_claims_report, Mapping):
        return []
    entries: set[str] = set()
    if truth_claims_report.get("errors"):
        modified_unverified = _as_string_list(truth_claims_report.get("modified_files_unverified"))
        tests_ran_unverified = _as_string_list(truth_claims_report.get("tests_ran_unverified"))
        if modified_unverified:
            entries.add("modified_files:unverified")
        if tests_ran_unverified:
            entries.add("tests_ran:unverified")
        if not entries:
            entries.add("__truth_claims__:invalid_shape")
    return sorted(entries)


def _invariant_gap_entries(*, invariant_report: Any) -> list[str]:
    if invariant_report is None:
        return []
    entries: list[str] = []
    for result in getattr(invariant_report, "results", []):
        status = str(getattr(result, "status", "") or "").strip().lower()
        test_path = str(getattr(result, "test_path", "") or "").strip() or "__invariant__"
        if status == "missing":
            entries.append(f"{test_path}:missing_path")
        elif status == "error":
            entries.append(f"{test_path}:execution_failed")
        elif status == "fail":
            entries.append(f"{test_path}:failed")
    return sorted(set(entries))


def _has_invalid_challenge_shape(diagnostics: list[dict[str, Any]]) -> bool:
    for diagnostic in diagnostics:
        expected = _as_string_list(diagnostic.get("evidence_expected"))
        if expected == ["challenge_coverage object keyed by active challenge categories"]:
            return True
    return False


def _challenge_failure_class(*, category: str, diagnostics: list[dict[str, Any]]) -> str:
    for diagnostic in diagnostics:
        expected = _as_string_list(diagnostic.get("evidence_expected"))
        found = _as_string_list(diagnostic.get("evidence_found"))
        if any(_CHALLENGE_VERIFIABLE_RE.match(item) and _CHALLENGE_VERIFIABLE_RE.match(item).group("category") == category for item in expected):
            return "unverified"
        if any(_CHALLENGE_EXPECTED_RE.match(item) and _CHALLENGE_EXPECTED_RE.match(item).group("category") == category for item in expected):
            return "missing" if not found else "uncovered"
    return "uncovered"


def _requirement_has_unverified_error(*, item_id: str, errors: list[str]) -> bool:
    needle = f"requirement '{item_id}' evidence is unverified:"
    return any(error.startswith(needle) for error in errors)


def _has_requirement_audit_incomplete_error(errors: list[str]) -> bool:
    for error in errors:
        if error == "requirement_audit.items must be a non-empty list.":
            return True
        if error.startswith("requirement_audit.completeness_verdict"):
            return True
        if error.startswith("requirement_audit.items["):
            return True
        match = _REQUIREMENT_ID_RE.match(error)
        if match and (
            "has invalid status" in error
            or "is pass but has no evidence" in error
            or "failed without describing the gap" in error
            or "reported more than once" in error
        ):
            return True
    return False
