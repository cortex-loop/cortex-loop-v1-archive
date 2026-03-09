from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .objective_gap_entries import (
    ObjectiveGapEntry,
    ObjectiveGapSignature,
    normalize_objective_gap_signature,
    parse_objective_gap_entry,
)
from .utils import _as_string_list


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
    requirement_audit: Any,
    required_requirement_ids: list[str],
    truth_claims_report: Mapping[str, Any] | None,
    truth_claims_gap: bool,
    invariant_report: Any,
) -> ObjectiveGapSignature:
    return normalize_objective_gap_signature(
        {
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
                requirement_audit=requirement_audit,
                required_requirement_ids=required_requirement_ids,
            ),
            "truth_claims": _truth_claims_gap_entries(
                truth_claims_report=truth_claims_report,
                truth_claims_gap=truth_claims_gap,
            ),
            "invariants": _invariant_gap_entries(invariant_report=invariant_report),
        }
    )


def objective_gap_relation(
    previous: Mapping[str, Any] | None,
    current: Mapping[str, Any] | None,
) -> str | None:
    normalized_previous = normalize_objective_gap_signature(previous)
    normalized_current = normalize_objective_gap_signature(current)
    if not any(normalized_current.values()) or not any(normalized_previous.values()):
        return None
    if normalized_previous == normalized_current:
        return "identical"

    previous_sets = {key: set(values) for key, values in normalized_previous.items()}
    current_sets = {key: set(values) for key, values in normalized_current.items()}
    current_within_previous = all(current_sets[key] <= previous_sets[key] for key in normalized_previous)
    previous_within_current = all(previous_sets[key] <= current_sets[key] for key in normalized_previous)
    if current_within_previous and any(current_sets[key] < previous_sets[key] for key in normalized_previous):
        return "reduced"
    if previous_within_current and any(previous_sets[key] < current_sets[key] for key in normalized_previous):
        return "expanded"
    return "substituted"


def classify_objective_gap_state(
    *,
    previous_signature: Mapping[str, Any] | None,
    previous_attempts: int,
    current_signature: Mapping[str, Any] | None,
    session_status: str,
    stuck_declared: bool,
) -> tuple[str | None, int]:
    normalized_current = normalize_objective_gap_signature(current_signature)
    if session_status == "completed":
        return None, 0
    if stuck_declared or session_status == "stuck":
        return None, 0
    if not any(normalized_current.values()):
        return None, 0

    normalized_previous = normalize_objective_gap_signature(previous_signature)
    if previous_attempts <= 0 or not any(normalized_previous.values()):
        return "observed", 1

    relation = objective_gap_relation(normalized_previous, normalized_current)
    if relation == "identical":
        attempts = previous_attempts + 1
        if attempts >= 3:
            return "terminal_identical_gap", attempts
        return "stagnant", attempts
    if relation == "reduced":
        return "reduced", 1
    if relation == "expanded":
        return "expanded", 1
    if relation == "substituted":
        return "substituted", 1
    return "observed", 1


def objective_gap_reason_for_state(objective_gap_state: str | None) -> str:
    if objective_gap_state == "observed":
        return (
            "Unresolved objective gap identified; this failed stop is the first recorded observation of this gap."
        )
    if objective_gap_state == "stagnant":
        return (
            "Unresolved objective gap is identical across failed stops; local activity is not reducing the real gap."
        )
    if objective_gap_state == "terminal_identical_gap":
        return (
            "Unresolved objective gap is identical across 3+ failed stops; bounded terminal control is triggered because the same gap remains unresolved."
        )
    if objective_gap_state == "reduced":
        return (
            "Unresolved objective gap strictly shrank; continue only if the remaining gap is now the real blocker."
        )
    if objective_gap_state == "expanded":
        return "Unresolved objective gap expanded; new unresolved obligations were introduced."
    if objective_gap_state == "substituted":
        return (
            "Unresolved objective gap changed by substitution rather than pure reduction; reassess whether the new gap is actually closer to completion."
        )
    return ""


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
) -> list[ObjectiveGapEntry]:
    if not structured_stop_violation:
        return []
    if strict_message_fallback_violation:
        return [ObjectiveGapEntry(namespace="strict_message_fallback_rejected", gap_kind="contract")]
    if stop_fields_fallback_used or stop_source == "message_fallback":
        return [ObjectiveGapEntry(namespace="trailer_fallback_rejected", gap_kind="contract")]
    return [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")]


def _challenge_gap_entries(
    *,
    challenge_report: Any,
    challenge_diagnostics: list[dict[str, Any]],
    missing_challenge_coverage: bool,
) -> list[ObjectiveGapEntry]:
    if challenge_report is None:
        entries = _diagnostic_gap_entries(challenge_diagnostics)
        if entries:
            return entries
        return [ObjectiveGapEntry(namespace="__all__", gap_kind="missing")] if missing_challenge_coverage else []

    entries = {
        item
        for item in (
            parse_objective_gap_entry(str(raw))
            for raw in _as_string_list(getattr(challenge_report, "gap_entries", []))
        )
        if item is not None
    }
    if entries:
        return sorted(entries, key=lambda entry: entry.encode())

    entries = set()
    unverified = set(getattr(challenge_report, "unverified_categories", []))
    uncheckable = set(getattr(challenge_report, "uncheckable_categories", []))
    for category in sorted(set(getattr(challenge_report, "missing_categories", []))):
        if category in unverified or category in uncheckable:
            failure_class = "uncheckable" if category in uncheckable else "unverified"
        else:
            failure_class = "uncovered"
        entries.add(ObjectiveGapEntry(namespace=category, gap_kind=failure_class))
    return sorted(entries, key=lambda entry: entry.encode())


def _requirement_gap_entries(
    *,
    requirement_audit: Any,
    required_requirement_ids: list[str],
) -> list[ObjectiveGapEntry]:
    if not getattr(requirement_audit, "gap", False) and not getattr(requirement_audit, "missing", False):
        return []

    details = getattr(requirement_audit, "details", None)
    entries = {
        item
        for item in (
            parse_objective_gap_entry(str(raw))
            for raw in _as_string_list((details or {}).get("gap_entries"))
        )
        if item is not None
    }
    if not entries and getattr(requirement_audit, "missing", False):
        if required_requirement_ids:
            entries.update(
                ObjectiveGapEntry(namespace=item_id, gap_kind="missing")
                for item_id in sorted(set(required_requirement_ids))
            )
        else:
            entries.add(ObjectiveGapEntry(namespace="__audit__", gap_kind="missing"))
    return sorted(entries, key=lambda entry: entry.encode())


def _truth_claims_gap_entries(
    *,
    truth_claims_report: Mapping[str, Any] | None,
    truth_claims_gap: bool,
) -> list[ObjectiveGapEntry]:
    if not truth_claims_gap or not isinstance(truth_claims_report, Mapping):
        return []
    entries = {
        item
        for item in (
            parse_objective_gap_entry(str(raw))
            for raw in _as_string_list(truth_claims_report.get("gap_entries"))
        )
        if item is not None
    }
    if not entries and truth_claims_report.get("errors"):
        entries.add(ObjectiveGapEntry(namespace="__truth_claims__", gap_kind="invalid_shape"))
    return sorted(entries, key=lambda entry: entry.encode())


def _invariant_gap_entries(*, invariant_report: Any) -> list[ObjectiveGapEntry]:
    if invariant_report is None:
        return []
    entries: list[ObjectiveGapEntry] = []
    for result in getattr(invariant_report, "results", []):
        status = str(getattr(result, "status", "") or "").strip().lower()
        test_path = str(getattr(result, "test_path", "") or "").strip() or "__invariant__"
        if status == "missing":
            entries.append(ObjectiveGapEntry(namespace=test_path, gap_kind="missing_path"))
        elif status == "error":
            entries.append(ObjectiveGapEntry(namespace=test_path, gap_kind="execution_failed"))
        elif status == "fail":
            entries.append(ObjectiveGapEntry(namespace=test_path, gap_kind="failed"))
    return sorted(set(entries), key=lambda entry: entry.encode())


def _diagnostic_gap_entries(diagnostics: list[dict[str, Any]]) -> list[ObjectiveGapEntry]:
    entries: set[ObjectiveGapEntry] = set()
    for diagnostic in diagnostics:
        for raw in _as_string_list(diagnostic.get("gap_entries")):
            parsed = parse_objective_gap_entry(str(raw))
            if parsed is not None:
                entries.add(parsed)
    return sorted(entries, key=lambda entry: entry.encode())
