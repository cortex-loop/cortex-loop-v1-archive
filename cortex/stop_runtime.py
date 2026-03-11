from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from .challenges import (
    ChallengeEnforcer,
    ChallengeReport,
    build_invalid_coverage_diagnostics,
    build_missing_coverage_diagnostics,
    serialize_challenge_diagnostics,
)
from .core_helpers import (
    session_changed_files_since_baseline,
    session_git_snapshot,
    session_metadata,
    session_required_requirement_ids,
    session_witness_context,
)
from .genome import CortexGenome
from .graveyard import Graveyard
from .invariants import (
    InvariantReport,
    InvariantRunner,
    _derived_invariant_had_errors,
    _derived_invariant_ok,
    _invariant_diagnostic,
)
from .objective_gap_entries import ObjectiveGapEntry, serialize_objective_gap_signature
from .requirements import (
    RequirementAuditEvaluation,
    TruthClaimsEvaluation,
    evaluate_requirement_audit_payload,
    evaluate_truth_claims_payload,
)
from .stop_contract import (
    StopContract,
    reconcile_required_requirement_ids,
    structured_stop_contract_diagnostic,
)
from .stop_policy import compute_stop_outcome
from .stop_signals import (
    build_objective_gap_signature,
    build_stop_attempt_signature,
    classify_objective_gap_state,
    normalize_objective_gap_signature,
    objective_gap_reason_for_state,
    stop_attempt_similarity,
)
from .store import SQLiteStore
from .utils import _as_bool, _as_string_list

LOOP_WARNING = (
    "Stop attempt is highly similar to the previous failed Stop; reconsider the approach "
    "instead of refining the same attempt."
)


@dataclass(slots=True)
class StopPathKernelState:
    objective_gap_signature: dict[str, list[ObjectiveGapEntry]]


@dataclass(slots=True)
class StopPathEvidence:
    challenge_report: ChallengeReport | None
    invariant_report: InvariantReport | None
    requirement_audit: RequirementAuditEvaluation
    truth_claims: TruthClaimsEvaluation


@dataclass(slots=True)
class StopPathOutcome:
    kernel_state: StopPathKernelState
    evidence: StopPathEvidence


@dataclass(slots=True)
class StopPathTransition:
    stop_attempt_signature: dict[str, Any]


class StopPathRunner:
    def __init__(
        self,
        *,
        root: Path,
        store: SQLiteStore,
        genome: CortexGenome,
        challenges: ChallengeEnforcer,
        invariants: InvariantRunner,
        graveyard: Graveyard,
        session_metadata_loader: Callable[[SQLiteStore, str], dict[str, Any]] = session_metadata,
        session_git_snapshotter: Callable[[Path], dict[str, Any]] = session_git_snapshot,
        session_changed_files_since_baseline_fn: Callable[
            ..., tuple[list[str] | None, str | None]
        ] = session_changed_files_since_baseline,
        session_required_requirement_ids_loader: Callable[
            [SQLiteStore, str], list[str]
        ] = session_required_requirement_ids,
        session_witness_context_loader: Callable[
            [SQLiteStore, str], Mapping[str, list[str]]
        ] = session_witness_context,
    ) -> None:
        self.root = root
        self.store = store
        self.genome = genome
        self.challenges = challenges
        self.invariants = invariants
        self.graveyard = graveyard
        self._session_metadata = session_metadata_loader
        self._session_git_snapshot = session_git_snapshotter
        self._session_changed_files_since_baseline = session_changed_files_since_baseline_fn
        self._session_required_requirement_ids = session_required_requirement_ids_loader
        self._session_witness_context = session_witness_context_loader

    def run(
        self,
        *,
        session_id: str,
        payload: Mapping[str, Any],
        stop_contract: StopContract,
    ) -> tuple[StopPathOutcome, StopPathTransition]:
        session_meta = self._session_metadata(self.store, session_id)
        baseline_git_snapshot = (
            dict(session_meta.get("git_snapshot"))
            if isinstance(session_meta.get("git_snapshot"), Mapping)
            else None
        )
        strict_message_fallback_violation = (
            self.genome.hooks.mode == "strict" and stop_contract.stop_source == "message_fallback"
        )
        contract_diagnostic = stop_contract.contract_diagnostic
        if strict_message_fallback_violation:
            if contract_diagnostic is None:
                contract_diagnostic = structured_stop_contract_diagnostic(
                    "strict_message_fallback_rejected"
                )

        coverage_payload = stop_contract.challenge_coverage
        challenge_report: ChallengeReport | None = None
        challenge_gap_entries: list[ObjectiveGapEntry] = []
        missing_challenge_coverage = False
        require_verifiable_challenge_coverage = (
            self.genome.hooks.mode == "strict"
            and self.genome.hooks.fail_on_missing_challenge_coverage
        )
        needs_witness = bool(
            (require_verifiable_challenge_coverage and isinstance(coverage_payload, Mapping))
            or stop_contract.requirement_audit is not None
            or stop_contract.truth_claims is not None
        )
        witness = (
            self._session_witness_context(self.store, session_id)
            if needs_witness
            else {"commands": [], "tools": []}
        )
        if isinstance(coverage_payload, Mapping):
            challenge_report = self.challenges.evaluate(
                session_id=session_id,
                coverage_payload=coverage_payload,
                require_verifiable_coverage=require_verifiable_challenge_coverage,
                root=self.root,
                witness=witness,
            )
        elif coverage_payload is not None:
            missing_challenge_coverage = self.genome.challenges.require_coverage
            challenge_gap_entries = self.challenges.invalid_coverage_gap_entries()
        elif self.genome.challenges.require_coverage:
            missing_challenge_coverage = True
            challenge_gap_entries = self.challenges.missing_coverage_gap_entries()

        required_requirement_ids, _required_requirement_ids_source, _ = (
            reconcile_required_requirement_ids(
                self._session_required_requirement_ids(self.store, session_id),
                list(stop_contract.required_requirement_ids),
            )
        )

        truth_claims_payload = (
            stop_contract.truth_claims if isinstance(stop_contract.truth_claims, Mapping) else None
        )
        has_modified_files_claim = bool(
            truth_claims_payload and _as_string_list(truth_claims_payload.get("modified_files"))
        )
        observed_modified_files: list[str] | None = None
        modified_files_error: str | None = None
        if has_modified_files_claim:
            current_git_snapshot = self._session_git_snapshot(self.root)
            observed_modified_files, modified_files_error = self._session_changed_files_since_baseline(
                baseline_snapshot=baseline_git_snapshot,
                current_snapshot=current_git_snapshot,
            )

        requirement_audit = evaluate_requirement_audit_payload(
            stop_contract.requirement_audit,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
            require_evidence_for_passed_requirement=self.genome.hooks.require_evidence_for_passed_requirement,
            required_requirement_ids=required_requirement_ids,
            root=self.root,
            witness=witness,
        )
        truth_claims = evaluate_truth_claims_payload(
            stop_contract.truth_claims,
            root=self.root,
            witness=witness,
            observed_modified_files=observed_modified_files,
            modified_files_error=modified_files_error,
        )

        invariant_report = None
        if self.genome.invariants.run_on_stop and _as_bool(payload.get("run_invariants"), True):
            invariant_report = self.invariants.run(
                session_id=session_id,
                extra_pytest_args=_as_string_list(payload.get("pytest_args")),
            )

        if stop_contract.failed_approach:
            self.graveyard.record_failure(
                session_id=session_id,
                summary=str(stop_contract.failed_approach["summary"]),
                reason=str(stop_contract.failed_approach["reason"]),
                files=_as_string_list(stop_contract.failed_approach.get("files")),
            )

        structured_stop_violation = (
            stop_contract.structured_stop_violation or strict_message_fallback_violation
        )
        challenge_ok = None if challenge_report is None else challenge_report.ok
        invariant_ok = None if invariant_report is None else invariant_report.ok
        requirements_gate_gap = requirement_audit.gap or truth_claims.gap
        stop_attempt_signature = build_stop_attempt_signature(
            challenge_coverage=coverage_payload if isinstance(coverage_payload, Mapping) else None,
            witness=witness,
            truth_claims_payload=truth_claims_payload,
            failed_approach=stop_contract.failed_approach,
            observed_modified_files=observed_modified_files,
        )
        objective_gap_signature = build_objective_gap_signature(
            stop_source=stop_contract.stop_source,
            stop_fields_fallback_used=stop_contract.stop_fields_fallback_used,
            structured_stop_violation=structured_stop_violation,
            strict_message_fallback_violation=strict_message_fallback_violation,
            challenge_report=challenge_report,
            challenge_gap_entries=challenge_gap_entries,
            requirement_audit=requirement_audit,
            truth_claims=truth_claims,
            invariant_report=invariant_report,
        )
        verdict = compute_stop_outcome(
            mode=self.genome.hooks.mode,
            fail_on_missing_challenge_coverage=self.genome.hooks.fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=self.genome.hooks.fail_on_requirement_audit_gap,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
            challenge_ok=challenge_ok,
            invariant_ok=invariant_ok,
            invariant_recommend_revert=bool(invariant_report and invariant_report.recommend_revert),
            missing_challenge_coverage=missing_challenge_coverage,
            requirements_gate_gap=requirements_gate_gap,
            requirement_audit_missing=requirement_audit.missing,
            structured_stop_violation=structured_stop_violation,
            reconsider_required=False,
            terminate_session=False,
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        if (
            verdict.session_status != "completed"
            and verdict.session_status != "stuck"
            and not any(objective_gap_signature.values())
        ):
            objective_gap_signature = normalize_objective_gap_signature(
                {
                    **objective_gap_signature,
                    "contract": [*objective_gap_signature.get("contract", []), "unknown_stop_failure"],
                }
            )
        previous_objective_gap_signature = session_meta.get("objective_gap_signature") if isinstance(session_meta.get("objective_gap_signature"), Mapping) else None
        previous_unchanged_attempts = _safe_int(
            session_meta.get("objective_gap_unchanged_attempts", session_meta.get("unchanged_objective_gap_attempts")), default=0
        )
        objective_gap_state, objective_gap_unchanged_attempts = _derived_objective_gap_transition(
            previous_objective_gap_signature=previous_objective_gap_signature, previous_objective_gap_unchanged_attempts=previous_unchanged_attempts,
            current_objective_gap_signature=objective_gap_signature, session_status=verdict.session_status,
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        reconsider_required = objective_gap_state in {"stagnant", "terminal_identical_gap"}
        terminate_session = objective_gap_state == "terminal_identical_gap"
        verdict = compute_stop_outcome(
            mode=self.genome.hooks.mode,
            fail_on_missing_challenge_coverage=self.genome.hooks.fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=self.genome.hooks.fail_on_requirement_audit_gap,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
            challenge_ok=challenge_ok,
            invariant_ok=invariant_ok,
            invariant_recommend_revert=bool(invariant_report and invariant_report.recommend_revert),
            missing_challenge_coverage=missing_challenge_coverage,
            requirements_gate_gap=requirements_gate_gap,
            requirement_audit_missing=requirement_audit.missing,
            structured_stop_violation=structured_stop_violation,
            reconsider_required=reconsider_required,
            terminate_session=terminate_session,
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        post_run_requirement_audit = RequirementAuditEvaluation(report=requirement_audit.report, details=None, gap=False, missing=False, diagnostics=[], warnings=requirement_audit.warnings)
        post_run_truth_claims = TruthClaimsEvaluation(report=truth_claims.report, gap=False, diagnostics=[], warnings=[], gap_entries=[])
        post_run_invariant_report = (
            None
            if invariant_report is None
            else replace(
                invariant_report,
                configured_paths=[],
                diagnostics=[] if invariant_report.results else invariant_report.diagnostics,
                ok=False,
                had_errors=False,
                recommend_revert=False,
            )
        )
        return (
            StopPathOutcome(
                kernel_state=StopPathKernelState(objective_gap_signature=objective_gap_signature),
                evidence=StopPathEvidence(challenge_report=challenge_report, invariant_report=post_run_invariant_report, requirement_audit=post_run_requirement_audit, truth_claims=post_run_truth_claims),
            ),
            StopPathTransition(stop_attempt_signature=stop_attempt_signature),
        )

    @staticmethod
    def response_warnings(
        *, outcome: StopPathOutcome, stop_contract: StopContract, transition: StopPathTransition,
        previous_stop_attempt_signature: Mapping[str, Any] | None, mode: str, fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False, require_requirement_audit: bool = False, allow_message_stop_fallback: bool,
        challenge_coverage_required: bool, required_requirement_ids: list[str], required_requirement_ids_source: str,
        previous_objective_gap_signature: Mapping[str, Any] | None = None, previous_objective_gap_unchanged_attempts: int = 0,
    ) -> list[str]:
        kernel_state = outcome.kernel_state
        evidence = outcome.evidence
        session_status = _derived_session_status(
            outcome=outcome, stop_contract=stop_contract, mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit, challenge_coverage_required=challenge_coverage_required,
        )
        objective_gap_state, _ = _derived_objective_gap_transition(
            previous_objective_gap_signature=previous_objective_gap_signature, previous_objective_gap_unchanged_attempts=previous_objective_gap_unchanged_attempts,
            current_objective_gap_signature=kernel_state.objective_gap_signature, session_status=session_status,
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        return _derived_stop_warnings(
            kernel_state=kernel_state,
            evidence=evidence,
            transition=transition,
            objective_gap_state=objective_gap_state,
            session_status=session_status,
            stop_contract=stop_contract,
            previous_stop_attempt_signature=previous_stop_attempt_signature,
            mode=mode,
            allow_message_stop_fallback=allow_message_stop_fallback,
            challenge_coverage_required=challenge_coverage_required,
            required_requirement_ids=required_requirement_ids,
            required_requirement_ids_source=required_requirement_ids_source,
        )

    @staticmethod
    def close_session_metadata(
        *, outcome: StopPathOutcome, stop_contract: StopContract, transition: StopPathTransition,
        previous_stop_attempt_signature: Mapping[str, Any] | None, mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False, require_requirement_audit: bool = False,
        challenge_coverage_required: bool, required_requirement_ids: list[str], required_requirement_ids_source: str, git_snapshot: dict[str, Any] | None,
        executive_signature: str | None, executive_record: dict[str, Any] | None, active_challenge_categories: list[str] | None = None,
        previous_objective_gap_signature: Mapping[str, Any] | None = None, previous_objective_gap_unchanged_attempts: int = 0,
    ) -> dict[str, Any]:
        kernel_state = outcome.kernel_state
        evidence = outcome.evidence
        challenge_report, invariant_report = evidence.challenge_report, evidence.invariant_report
        requirement_audit, truth_claims = evidence.requirement_audit, evidence.truth_claims
        session_status = _derived_session_status(
            outcome=outcome, stop_contract=stop_contract, mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit, challenge_coverage_required=challenge_coverage_required,
        )
        objective_gap_state, objective_gap_unchanged_attempts = _derived_objective_gap_transition(
            previous_objective_gap_signature=previous_objective_gap_signature, previous_objective_gap_unchanged_attempts=previous_objective_gap_unchanged_attempts,
            current_objective_gap_signature=kernel_state.objective_gap_signature, session_status=session_status,
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        requirement_audit_missing = _derived_requirement_audit_missing(
            requirement_audit,
            objective_gap_signature=kernel_state.objective_gap_signature,
        )
        contract_diagnostic = _derived_contract_diagnostic(kernel_state.objective_gap_signature)
        stuck_declaration = stop_contract.stuck_declaration
        stop_stage = _derived_stop_stage(session_status=session_status, objective_gap_state=objective_gap_state)
        requirement_audit_gap = _derived_requirement_audit_gap(requirement_audit)
        truth_claims_gap = _derived_truth_claims_gap(truth_claims)
        requirements_gate_gap = requirement_audit_gap or truth_claims_gap
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=previous_stop_attempt_signature,
            stop_attempt_signature=transition.stop_attempt_signature,
        )
        challenge_ok = None if challenge_report is None else challenge_report.ok
        invariant_ok = _derived_invariant_report_ok(invariant_report)
        effective_challenge_diagnostics = _derived_challenge_diagnostics(
            challenge_report=challenge_report,
            objective_gap_signature=kernel_state.objective_gap_signature,
            challenge_coverage=stop_contract.challenge_coverage,
            active_challenge_categories=active_challenge_categories,
        )
        repair_targets = _derived_repair_targets(
            outcome, session_status=session_status, objective_gap_state=objective_gap_state, challenge_diagnostics=effective_challenge_diagnostics
        )
        challenge_coverage_missing = _derived_challenge_coverage_missing(
            objective_gap_signature=kernel_state.objective_gap_signature,
            challenge_report=challenge_report,
            challenge_coverage_required=challenge_coverage_required,
        )
        return {
            "hook": "Stop",
            "enforcement_pass": _derived_enforcement_pass(session_status),
            "challenge_ok": challenge_ok,
            "challenge_diagnostics": serialize_challenge_diagnostics(effective_challenge_diagnostics),
            "challenge_coverage_missing": challenge_coverage_missing,
            "challenge_unverified_categories": (
                [] if challenge_report is None else challenge_report.unverified_categories
            ),
            "challenge_uncheckable_categories": (
                [] if challenge_report is None else challenge_report.uncheckable_categories
            ),
            "invariant_ok": invariant_ok,
            "requirement_audit_ok": _derived_requirement_audit_ok(
                requirement_audit,
                objective_gap_signature=kernel_state.objective_gap_signature,
            ),
            "requirement_audit_diagnostics": _derived_requirement_audit_diagnostics(requirement_audit), "requirement_audit_missing": requirement_audit_missing,
            "requirement_audit_gap": requirement_audit_gap,
            "truth_claims_ok": None if truth_claims.report is None else truth_claims.report["ok"],
            "truth_claims_diagnostics": _derived_truth_claims_diagnostics(truth_claims), "truth_claims_gap": truth_claims_gap,
            "requirements_gate_gap": requirements_gate_gap,
            "required_requirement_ids": required_requirement_ids,
            "required_requirement_ids_source": required_requirement_ids_source,
            "contract_diagnostic": contract_diagnostic, "git_snapshot": git_snapshot,
            "stuck_declared": stuck_declaration is not None, "stuck_declaration": stuck_declaration,
            "structured_stop_violation": _derived_structured_stop_violation(
                kernel_state.objective_gap_signature
            ),
            "stop_source": stop_contract.stop_source, "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "strict_message_fallback_violation": _derived_strict_message_fallback_violation(
                kernel_state.objective_gap_signature
            ),
            "feedback_mode": _derived_feedback_mode(session_status=session_status, stop_stage=stop_stage),
            "terminate_session": _derived_terminate_session(stop_stage), "stop_stage": stop_stage,
            "stop_attempt_signature": transition.stop_attempt_signature, "loop_detected": _derived_loop_detected(loop_similarity),
            "loop_similarity": loop_similarity,
            "objective_gap_state": objective_gap_state, "objective_gap_unchanged_attempts": objective_gap_unchanged_attempts,
            "objective_gap_signature": serialize_objective_gap_signature(kernel_state.objective_gap_signature),
            "objective_gap_reason": objective_gap_reason_for_state(objective_gap_state),
            "repair_targets": repair_targets,
            "executive_last_stop_signature": executive_signature, "executive_memory_recorded": bool(executive_record),
            "executive_memory_record_id": None if executive_record is None else executive_record["id"],
        }

    @staticmethod
    def response_payload(
        *, outcome: StopPathOutcome, transition: StopPathTransition, stop_contract: StopContract,
        previous_stop_attempt_signature: Mapping[str, Any] | None, challenge_coverage_required: bool, required_requirement_ids: list[str],
        mode: str = "advisory", fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False, recommend_revert_on_invariant_failure: bool = True,
        active_challenge_categories: list[str] | None = None, invariant_configured_paths: list[str] | None = None,
        previous_objective_gap_signature: Mapping[str, Any] | None = None, previous_objective_gap_unchanged_attempts: int = 0,
    ) -> dict[str, Any]:
        kernel_state = outcome.kernel_state
        evidence = outcome.evidence
        challenge_report = evidence.challenge_report
        requirement_audit, truth_claims = evidence.requirement_audit, evidence.truth_claims
        session_status = _derived_session_status(
            outcome=outcome, stop_contract=stop_contract, mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit, challenge_coverage_required=challenge_coverage_required,
        )
        objective_gap_state, objective_gap_unchanged_attempts = _derived_objective_gap_transition(
            previous_objective_gap_signature=previous_objective_gap_signature, previous_objective_gap_unchanged_attempts=previous_objective_gap_unchanged_attempts,
            current_objective_gap_signature=kernel_state.objective_gap_signature, session_status=session_status,
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        requirement_audit_missing = _derived_requirement_audit_missing(
            requirement_audit,
            objective_gap_signature=kernel_state.objective_gap_signature,
        )
        contract_diagnostic = _derived_contract_diagnostic(kernel_state.objective_gap_signature)
        stuck_declaration = stop_contract.stuck_declaration
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=previous_stop_attempt_signature,
            stop_attempt_signature=transition.stop_attempt_signature,
        )
        stop_stage = _derived_stop_stage(session_status=session_status, objective_gap_state=objective_gap_state)
        recommend_revert = _derived_recommend_revert(
            outcome=outcome,
            stop_contract=stop_contract,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
            recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
            challenge_coverage_required=challenge_coverage_required,
        )
        effective_challenge_diagnostics = _derived_challenge_diagnostics(
            challenge_report=challenge_report,
            objective_gap_signature=kernel_state.objective_gap_signature,
            challenge_coverage=stop_contract.challenge_coverage,
            active_challenge_categories=active_challenge_categories,
        )
        repair_targets = _derived_repair_targets(
            outcome, session_status=session_status, objective_gap_state=objective_gap_state, challenge_diagnostics=effective_challenge_diagnostics
        )
        challenge_coverage_missing = _derived_challenge_coverage_missing(
            objective_gap_signature=kernel_state.objective_gap_signature,
            challenge_report=challenge_report,
            challenge_coverage_required=challenge_coverage_required,
        )
        return {
            "session_status": session_status,
            "challenge_report": None if challenge_report is None else challenge_report.to_dict(),
            "challenge_diagnostics": serialize_challenge_diagnostics(effective_challenge_diagnostics),
            "challenge_coverage_missing": challenge_coverage_missing,
            "invariant_report": _serialize_invariant_report(
                invariant_report=evidence.invariant_report,
                recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
                invariant_configured_paths=invariant_configured_paths,
            ),
            "requirement_audit_report": requirement_audit.report, "requirement_audit_diagnostics": _derived_requirement_audit_diagnostics(requirement_audit),
            "truth_claims_report": truth_claims.report, "truth_claims_diagnostics": _derived_truth_claims_diagnostics(truth_claims),
            "required_requirement_ids": required_requirement_ids, "requirement_audit_missing": requirement_audit_missing,
            "requirement_audit_gap": _derived_requirement_audit_gap(requirement_audit), "truth_claims_gap": _derived_truth_claims_gap(truth_claims),
            "requirements_gate_gap": _derived_requirement_audit_gap(requirement_audit)
            or _derived_truth_claims_gap(truth_claims),
            "enforcement_pass": _derived_enforcement_pass(session_status), "contract_diagnostic": contract_diagnostic,
            "stuck_declared": stuck_declaration is not None, "stuck_declaration": stuck_declaration,
            "structured_stop_violation": _derived_structured_stop_violation(
                kernel_state.objective_gap_signature
            ),
            "stop_source": stop_contract.stop_source, "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "feedback_mode": _derived_feedback_mode(session_status=session_status, stop_stage=stop_stage),
            "terminate_session": _derived_terminate_session(stop_stage), "stop_stage": stop_stage,
            "stop_attempt_signature": transition.stop_attempt_signature, "loop_detected": _derived_loop_detected(loop_similarity),
            "loop_similarity": loop_similarity,
            "objective_gap_state": objective_gap_state, "objective_gap_unchanged_attempts": objective_gap_unchanged_attempts,
            "objective_gap_signature": serialize_objective_gap_signature(kernel_state.objective_gap_signature),
            "objective_gap_reason": objective_gap_reason_for_state(objective_gap_state),
            "repair_targets": repair_targets, "recommend_revert": recommend_revert,
            "proceed": _derived_stop_response_proceed(
                session_status=session_status,
                recommend_revert=recommend_revert,
                stop_stage=stop_stage,
            ),
        }


def _safe_int(value: Any, *, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _derived_stop_response_proceed(*, session_status: str, recommend_revert: bool, stop_stage: str | None) -> bool:
    return session_status != "stuck" and not (recommend_revert or _derived_terminate_session(stop_stage))


def _derived_enforcement_pass(session_status: str) -> bool:
    return session_status == "completed"


def _derived_objective_gap_transition(
    *, previous_objective_gap_signature: Mapping[str, Any] | None, previous_objective_gap_unchanged_attempts: int,
    current_objective_gap_signature: Mapping[str, Any] | None, session_status: str, stuck_declared: bool,
) -> tuple[str | None, int]:
    return classify_objective_gap_state(
        previous_signature=previous_objective_gap_signature,
        previous_attempts=previous_objective_gap_unchanged_attempts,
        current_signature=current_objective_gap_signature,
        session_status=session_status,
        stuck_declared=stuck_declared,
    )


def _derived_session_status(
    *,
    outcome: StopPathOutcome,
    stop_contract: StopContract,
    mode: str, fail_on_missing_challenge_coverage: bool, fail_on_requirement_audit_gap: bool,
    require_requirement_audit: bool, challenge_coverage_required: bool,
) -> str:
    kernel_state = outcome.kernel_state
    evidence = outcome.evidence
    challenge_report = evidence.challenge_report
    requirement_audit = evidence.requirement_audit
    truth_claims = evidence.truth_claims
    invariant_report = evidence.invariant_report
    return compute_stop_outcome(
        mode=mode, fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
        fail_on_requirement_audit_gap=fail_on_requirement_audit_gap, require_requirement_audit=require_requirement_audit,
        challenge_ok=None if challenge_report is None else challenge_report.ok,
        invariant_ok=_derived_invariant_report_ok(invariant_report),
        invariant_recommend_revert=False,
        missing_challenge_coverage=_derived_challenge_coverage_missing(
            objective_gap_signature=kernel_state.objective_gap_signature,
            challenge_report=challenge_report,
            challenge_coverage_required=challenge_coverage_required,
        ),
        requirements_gate_gap=_derived_requirement_audit_gap(requirement_audit)
        or _derived_truth_claims_gap(truth_claims),
        requirement_audit_missing=_derived_requirement_audit_missing(
            requirement_audit,
            objective_gap_signature=kernel_state.objective_gap_signature,
        ),
        structured_stop_violation=_derived_structured_stop_violation(
            kernel_state.objective_gap_signature
        ),
        reconsider_required=False,
        terminate_session=False,
        stuck_declared=stop_contract.stuck_declaration is not None,
    ).session_status


def _derived_contract_gap_kind(
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
) -> str | None:
    contract_namespaces = {
        entry.namespace
        for entry in objective_gap_signature.get("contract", [])
        if entry.gap_kind == "contract"
    }
    for kind in (
        "strict_message_fallback_rejected",
        "trailer_fallback_rejected",
        "missing_structured_stop_fields",
    ):
        if kind in contract_namespaces:
            return kind
    return None


def _derived_contract_diagnostic(
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
) -> dict[str, Any] | None:
    kind = _derived_contract_gap_kind(objective_gap_signature)
    if kind is None:
        return None
    return structured_stop_contract_diagnostic(kind)


def _derived_structured_stop_violation(
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
) -> bool:
    return _derived_contract_gap_kind(objective_gap_signature) is not None


def _derived_strict_message_fallback_violation(
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
) -> bool:
    return _derived_contract_gap_kind(objective_gap_signature) == "strict_message_fallback_rejected"


def _derived_stop_stage(*, session_status: str, objective_gap_state: str | None) -> str | None:
    return (
        None if session_status in {"completed", "stuck"}
        else "halt" if objective_gap_state == "terminal_identical_gap"
        else "reorient" if objective_gap_state == "stagnant"
        else "repair"
    )


def _derived_feedback_mode(*, session_status: str, stop_stage: str | None) -> str:
    return (
        "stuck" if session_status == "stuck"
        else "reconsider_approach" if stop_stage in {"reorient", "halt"}
        else "normal"
    )


def _derived_terminate_session(stop_stage: str | None) -> bool:
    return stop_stage == "halt"


def _derived_stop_warnings(
    *,
    kernel_state: StopPathKernelState,
    evidence: StopPathEvidence,
    transition: StopPathTransition,
    objective_gap_state: str | None,
    session_status: str,
    stop_contract: StopContract,
    previous_stop_attempt_signature: Mapping[str, Any] | None,
    mode: str,
    allow_message_stop_fallback: bool,
    challenge_coverage_required: bool,
    required_requirement_ids: list[str],
    required_requirement_ids_source: str,
) -> list[str]:
    warnings = list(stop_contract.warnings)
    challenge_report = evidence.challenge_report

    if mode == "strict" and stop_contract.stop_source == "message_fallback":
        warnings.append(
            "Strict mode rejects Stop message-fallback payloads; send stop fields natively or via payload.stop_fields."
        )

    if challenge_report is not None:
        if not challenge_report.ok:
            warnings.append(
                "Missing challenge coverage for categories: "
                + ", ".join(challenge_report.missing_categories)
            )
        warnings.extend(challenge_report.config_warnings)
    elif _has_challenge_gap(kernel_state.objective_gap_signature, gap_kind="invalid_shape"):
        warnings.append(
            "Invalid challenge_coverage format; expected an object mapping category names to values."
        )
    elif (
        challenge_coverage_required
        and stop_contract.challenge_coverage is None
        and _has_challenge_gap(kernel_state.objective_gap_signature, gap_kind="missing")
    ):
        message = (
            "No challenge_coverage provided in Stop payload; skipping challenge gate recording. "
            "Include challenge_coverage directly or via payload.stop_fields"
        )
        if allow_message_stop_fallback:
            message += ", or as a STOP_FIELDS_JSON trailer"
        warnings.append(message + ".")

    if required_ids_warning := _derived_required_requirement_ids_warning(
        required_requirement_ids=required_requirement_ids,
        required_requirement_ids_source=required_requirement_ids_source,
        stop_contract=stop_contract,
    ):
        warnings.append(required_ids_warning)

    warnings.extend(
        (*evidence.requirement_audit.warnings, *_derived_truth_claims_warnings(evidence.truth_claims))
    )

    if _derived_invariant_report_ok(evidence.invariant_report) is False:
        warnings.append("Invariant suite reported failures.")

    loop_similarity = _derived_loop_similarity(previous_stop_attempt_signature=previous_stop_attempt_signature, stop_attempt_signature=transition.stop_attempt_signature)
    loop_detected = _derived_loop_detected(loop_similarity)
    if session_status != "completed":
        if objective_gap_state in {"stagnant", "terminal_identical_gap"}:
            warnings.append(objective_gap_reason_for_state(objective_gap_state))
            if loop_detected:
                warnings.append(
                    "Local stop attempt still resembles the previous failed Stop while the unresolved objective gap remains unchanged."
                )
        elif loop_detected:
            warnings.append(LOOP_WARNING)
    return warnings


def _derived_required_requirement_ids_warning(
    *,
    required_requirement_ids: list[str],
    required_requirement_ids_source: str,
    stop_contract: StopContract,
) -> str | None:
    stop_required_ids = list(stop_contract.required_requirement_ids)
    if required_requirement_ids_source == "session":
        if stop_required_ids and set(stop_required_ids) != set(required_requirement_ids):
            return "Ignoring required_requirement_ids from Stop payload; using SessionStart contract."
        return None
    if required_requirement_ids_source == "stop_payload" and stop_required_ids:
        return "No SessionStart requirement contract found; using Stop-provided required_requirement_ids."
    return None


def _has_challenge_gap(
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    *,
    gap_kind: str,
) -> bool:
    return any(
        entry.namespace == "__all__" and entry.gap_kind == gap_kind
        for entry in objective_gap_signature.get("challenges", [])
    )


def _derived_challenge_diagnostics(
    *,
    challenge_report: ChallengeReport | None,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_coverage: Any,
    active_challenge_categories: list[str] | None,
) -> list[dict[str, Any]]:
    if challenge_report is not None:
        return list(challenge_report.diagnostics)
    if _has_challenge_gap(objective_gap_signature, gap_kind="invalid_shape"):
        return build_invalid_coverage_diagnostics(challenge_coverage)
    if _has_challenge_gap(objective_gap_signature, gap_kind="missing"):
        return build_missing_coverage_diagnostics(active_challenge_categories or [])
    return []


def _derived_challenge_coverage_missing(
    *,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_report: ChallengeReport | None,
    challenge_coverage_required: bool,
) -> bool:
    if challenge_report is not None:
        return False
    challenge_entries = objective_gap_signature.get("challenges", [])
    if any(entry.namespace == "__all__" and entry.gap_kind == "missing" for entry in challenge_entries):
        return True
    return bool(
        challenge_coverage_required
        and any(
            entry.namespace == "__all__" and entry.gap_kind == "invalid_shape"
            for entry in challenge_entries
        )
    )


def _derived_requirement_audit_missing(
    requirement_audit: RequirementAuditEvaluation,
    *,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]] | None = None,
) -> bool:
    if requirement_audit.report is not None:
        return False
    if objective_gap_signature is not None:
        requirement_entries = objective_gap_signature.get("requirements", [])
        return any(entry.gap_kind == "missing" for entry in requirement_entries)
    return requirement_audit.missing


def _derived_invariant_report_diagnostics(
    invariant_report: InvariantReport | None,
) -> list[dict[str, Any]]:
    if invariant_report is None:
        return []
    if not invariant_report.results:
        return [dict(item) for item in invariant_report.diagnostics if isinstance(item, Mapping)]
    return [_invariant_diagnostic(result) for result in invariant_report.results if result.status in {"fail", "error", "missing"}]


def _derived_invariant_report_configured_paths(invariant_report: InvariantReport | None, *, invariant_configured_paths: list[str] | None = None) -> list[str]:
    return list(invariant_configured_paths) if invariant_configured_paths is not None else ([] if invariant_report is None else list(invariant_report.configured_paths))


def _derived_invariant_report_ok(invariant_report: InvariantReport | None) -> bool | None:
    if invariant_report is None:
        return None
    return _derived_invariant_ok(invariant_report.results, diagnostics=_derived_invariant_report_diagnostics(invariant_report))


def _derived_invariant_report_recommend_revert(
    invariant_report: InvariantReport | None,
    *,
    recommend_revert_on_invariant_failure: bool,
) -> bool | None:
    return (
        None
        if invariant_report is None
        else bool(
            recommend_revert_on_invariant_failure
            and _derived_invariant_report_ok(invariant_report) is False
        )
    )


def _serialize_invariant_report(
    invariant_report: InvariantReport | None,
    *,
    recommend_revert_on_invariant_failure: bool,
    invariant_configured_paths: list[str] | None = None,
) -> dict[str, Any] | None:
    if invariant_report is None:
        return None
    diagnostics = _derived_invariant_report_diagnostics(invariant_report)
    return {
        "configured_paths": _derived_invariant_report_configured_paths(
            invariant_report,
            invariant_configured_paths=invariant_configured_paths,
        ),
        "results": [result.to_dict() for result in invariant_report.results],
        "diagnostics": diagnostics,
        "ok": _derived_invariant_ok(invariant_report.results, diagnostics=diagnostics),
        "had_errors": _derived_invariant_had_errors(invariant_report.results),
        "recommend_revert": bool(
            _derived_invariant_report_recommend_revert(
                invariant_report,
                recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
            )
        ),
    }


def _derived_requirement_audit_ok(
    requirement_audit: RequirementAuditEvaluation,
    *,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]] | None = None,
) -> bool | None:
    if requirement_audit.report is not None:
        return bool(requirement_audit.report.get("ok"))
    if _derived_requirement_audit_missing(
        requirement_audit,
        objective_gap_signature=objective_gap_signature,
    ):
        return False
    return None


def _derived_requirement_audit_gap(requirement_audit: RequirementAuditEvaluation) -> bool:
    if requirement_audit.report is None:
        return False
    return not bool(requirement_audit.report.get("ok"))


def _derived_requirement_audit_diagnostics(requirement_audit: RequirementAuditEvaluation) -> list[dict[str, Any]]:
    if requirement_audit.report is None:
        return []
    return [dict(item) for item in requirement_audit.report.get("diagnostics", []) if isinstance(item, Mapping)]


def _derived_truth_claims_diagnostics(truth_claims: TruthClaimsEvaluation) -> list[dict[str, Any]]:
    if truth_claims.report is None:
        return []
    return [dict(item) for item in truth_claims.report.get("diagnostics", []) if isinstance(item, Mapping)]


def _derived_truth_claims_gap(truth_claims: TruthClaimsEvaluation) -> bool:
    if truth_claims.report is None:
        return False
    return not bool(truth_claims.report.get("ok"))


def _derived_truth_claims_warnings(
    truth_claims: TruthClaimsEvaluation,
) -> list[str]:
    if truth_claims.report is None:
        return []

    warnings: list[str] = []
    errors = [
        item
        for item in (str(value).strip() for value in _as_string_list(truth_claims.report.get("errors")))
        if item
    ]
    if errors:
        warnings.append("Truth claims reported gaps: " + "; ".join(errors))

    report_warnings = [
        item
        for item in (str(value).strip() for value in _as_string_list(truth_claims.report.get("warnings")))
        if item
    ]
    warnings.extend(f"Truth claims note: {warning}" for warning in report_warnings)
    return warnings


def _derived_recommend_revert(
    *,
    outcome: StopPathOutcome,
    stop_contract: StopContract,
    mode: str,
    fail_on_missing_challenge_coverage: bool,
    fail_on_requirement_audit_gap: bool,
    require_requirement_audit: bool,
    recommend_revert_on_invariant_failure: bool,
    challenge_coverage_required: bool,
) -> bool:
    kernel_state = outcome.kernel_state
    evidence = outcome.evidence
    challenge_report = evidence.challenge_report
    invariant_report = evidence.invariant_report
    return compute_stop_outcome(
        mode=mode,
        fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
        fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
        require_requirement_audit=require_requirement_audit,
        challenge_ok=None if challenge_report is None else challenge_report.ok,
        invariant_ok=_derived_invariant_report_ok(invariant_report),
        invariant_recommend_revert=bool(
            _derived_invariant_report_recommend_revert(
                invariant_report,
                recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
            )
        ),
        missing_challenge_coverage=_derived_challenge_coverage_missing(
            objective_gap_signature=kernel_state.objective_gap_signature,
            challenge_report=challenge_report,
            challenge_coverage_required=challenge_coverage_required,
        ),
        requirements_gate_gap=_derived_requirement_audit_gap(evidence.requirement_audit)
        or _derived_truth_claims_gap(evidence.truth_claims),
        requirement_audit_missing=_derived_requirement_audit_missing(
            evidence.requirement_audit,
            objective_gap_signature=kernel_state.objective_gap_signature,
        ),
        structured_stop_violation=_derived_structured_stop_violation(kernel_state.objective_gap_signature),
        reconsider_required=False,
        terminate_session=False,
        stuck_declared=stop_contract.stuck_declaration is not None,
    ).recommend_revert


def _derived_loop_detected(loop_similarity: float | None) -> bool:
    return bool(loop_similarity is not None and loop_similarity >= 0.85)


def _derived_loop_similarity(
    *,
    previous_stop_attempt_signature: Mapping[str, Any] | None,
    stop_attempt_signature: Mapping[str, Any],
) -> float | None:
    return stop_attempt_similarity(previous_stop_attempt_signature, stop_attempt_signature)


def _derived_repair_targets(
    outcome: StopPathOutcome,
    *,
    session_status: str,
    objective_gap_state: str | None,
    challenge_diagnostics: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    kernel_state = outcome.kernel_state
    evidence = outcome.evidence
    return _build_repair_targets(
        stop_stage=_derived_stop_stage(
            session_status=session_status,
            objective_gap_state=objective_gap_state,
        ),
        structured_stop_violation=_derived_structured_stop_violation(kernel_state.objective_gap_signature),
        contract_diagnostic=_derived_contract_diagnostic(kernel_state.objective_gap_signature),
        objective_gap_signature=kernel_state.objective_gap_signature,
        challenge_report=evidence.challenge_report,
        challenge_diagnostics=challenge_diagnostics,
        requirement_audit=evidence.requirement_audit,
        truth_claims=evidence.truth_claims,
        invariant_report=evidence.invariant_report,
    )


def _build_repair_targets(
    *,
    stop_stage: str | None,
    structured_stop_violation: bool,
    contract_diagnostic: Mapping[str, Any] | None,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_report: ChallengeReport | None,
    challenge_diagnostics: list[dict[str, Any]],
    requirement_audit: RequirementAuditEvaluation,
    truth_claims: TruthClaimsEvaluation,
    invariant_report: InvariantReport | None,
) -> list[dict[str, Any]]:
    if stop_stage not in {"repair", "reorient"}:
        return []

    targets: list[dict[str, Any]] = []

    def _append(kind: str, message: str, **extra: Any) -> None:
        entry: dict[str, Any] = {"kind": kind, "message": message}
        for key, value in extra.items():
            if value not in (None, [], {}):
                entry[key] = value
        targets.append(entry)

    contract_entries = list(objective_gap_signature.get("contract", []))
    contract_entry_tokens = {entry.encode() for entry in contract_entries}
    if structured_stop_violation or contract_entries:
        contract_kind = (
            "invalid_message_fallback"
            if _derived_strict_message_fallback_violation(objective_gap_signature)
            else "structured_stop"
        )
        _append(
            "contract",
            "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
            contract_kind=contract_kind,
            entries=sorted(contract_entry_tokens),
            gap_description=_gap_description(contract_diagnostic),
        )

    challenge_targets = _challenge_repair_targets(
        objective_gap_signature.get("challenges", []),
        challenge_report=challenge_report,
        challenge_diagnostics=challenge_diagnostics,
    )
    targets.extend(challenge_targets)

    requirement_targets = _requirement_repair_targets(
        objective_gap_signature.get("requirements", []),
        requirement_audit=requirement_audit,
    )
    targets.extend(requirement_targets)

    truth_targets = _truth_claim_repair_targets(
        objective_gap_signature.get("truth_claims", []),
        truth_claims=truth_claims,
    )
    targets.extend(truth_targets)

    invariant_targets = _invariant_repair_targets(
        objective_gap_signature.get("invariants", []),
        invariant_report=invariant_report,
    )
    targets.extend(invariant_targets)
    return targets


def _challenge_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    challenge_report: ChallengeReport | None,
    challenge_diagnostics: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    if not entries:
        return []

    grouped: dict[str, list[str]] = {}
    invalid_shape = False
    for parsed in entries:
        category = parsed.namespace
        gap_kind = parsed.gap_kind
        if category == "__all__" and gap_kind == "invalid_shape":
            invalid_shape = True
            continue
        grouped.setdefault(gap_kind, [])
        if category and category not in grouped[gap_kind]:
            grouped[gap_kind].append(category)

    active_categories = [] if challenge_report is None else list(challenge_report.active_categories)
    targets: list[dict[str, Any]] = []
    if invalid_shape:
        targets.append(
            {
                "kind": "challenge_coverage",
                "gap_kind": "invalid_shape",
                "message": "Use a `challenge_coverage` object keyed by the active challenge categories, not a collapsed or invalid shape.",
                "categories": active_categories,
                "gap_description": _first_gap_description(challenge_diagnostics),
            }
        )
    for gap_kind in ("missing", "uncovered", "unverified", "uncheckable"):
        categories = grouped.get(gap_kind, [])
        if not categories:
            continue
        named_categories = [category for category in categories if category != "__all__"]
        uses_all_categories = "__all__" in categories and bool(active_categories)
        display_categories = active_categories if uses_all_categories else named_categories
        if gap_kind in {"missing", "uncovered"} and display_categories:
            message = (
                "Provide category-specific `challenge_coverage` objects with evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind == "unverified" and display_categories:
            message = (
                "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind == "uncheckable" and display_categories:
            message = (
                "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind in {"missing", "uncovered"}:
            message = "Provide category-specific `challenge_coverage` objects for every active category."
            display_categories = categories
        elif gap_kind == "unverified":
            message = "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for every affected category."
            display_categories = categories
        else:
            message = "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for every affected category."
            display_categories = categories
        targets.append(
            {
                "kind": "challenge_coverage",
                "gap_kind": gap_kind,
                "categories": display_categories,
                "message": message,
            }
        )
    return targets


def _requirement_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    requirement_audit: RequirementAuditEvaluation,
) -> list[dict[str, Any]]:
    if not entries:
        return []

    def _group() -> dict[str, list[str]]:
        grouped: dict[str, list[str]] = {}
        for parsed in entries:
            item_id = parsed.namespace
            gap_kind = parsed.gap_kind
            grouped.setdefault(gap_kind, [])
            if item_id and item_id not in grouped[gap_kind]:
                grouped[gap_kind].append(item_id)
        return grouped

    grouped = _group()
    targets: list[dict[str, Any]] = []

    if "__audit__" in grouped.get("missing", []):
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "missing",
                "message": "Include `requirement_audit.items` with exact requirement ids, exact `status` values, and evidence for every passed item.",
            }
        )
    if "__audit__" in grouped.get("invalid_shape", []):
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "invalid_shape",
                "message": "Use a `requirement_audit` object with an `items` list of requirement entries, not an invalid payload shape.",
            }
        )
    if "__audit__" in grouped.get("incomplete", []):
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "incomplete",
                "message": "Set `requirement_audit.completeness_verdict` to `pass` or `fail` so it matches the reported items truthfully.",
            }
        )

    for gap_kind, message_template in (
        ("missing", "Add required `requirement_audit.items` for: {items}."),
        ("evidence_missing", "Add `evidence` arrays for passed `requirement_audit.items`: {items}."),
        ("evidence_unverified", "Replace unverifiable evidence for `requirement_audit.items`: {items}."),
        ("gap_missing", "If these requirements remain `fail`, add truthful `gap` descriptions: {items}."),
        ("status_invalid", "Use exact `status: \"pass\"` or `status: \"fail\"` for: {items}."),
        ("duplicate_id", "Use each requirement id only once in `requirement_audit.items`: {items}."),
        ("fail_declared", "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: {items}."),
    ):
        item_ids = [item for item in grouped.get(gap_kind, []) if not item.startswith("__item_") and item != "__audit__"]
        if not item_ids:
            continue
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": gap_kind,
                "requirement_ids": item_ids,
                "message": message_template.format(items=", ".join(item_ids)),
            }
        )

    invalid_items = grouped.get("invalid_shape", []) + grouped.get("missing", [])
    item_placeholders = [item for item in invalid_items if item.startswith("__item_")]
    if item_placeholders:
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "item_shape",
                "message": "Repair malformed `requirement_audit.items` entries so each item has a non-empty `id`, valid `status`, and the required supporting fields.",
                "items": sorted(set(item_placeholders)),
            }
        )

    requirement_audit_diagnostics = _derived_requirement_audit_diagnostics(requirement_audit)
    if requirement_audit_diagnostics:
        gap_description = _first_gap_description(requirement_audit_diagnostics)
        if gap_description and targets:
            targets[0].setdefault("gap_description", gap_description)
    return targets


def _truth_claim_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    truth_claims: TruthClaimsEvaluation,
) -> list[dict[str, Any]]:
    if not entries:
        return []

    grouped: dict[str, list[str]] = {}
    for parsed in entries:
        field_name = parsed.namespace
        if not field_name:
            continue
        grouped.setdefault(parsed.gap_kind, [])
        if field_name not in grouped[parsed.gap_kind]:
            grouped[parsed.gap_kind].append(field_name)

    targets: list[dict[str, Any]] = []
    invalid_shape_fields = grouped.get("invalid_shape", [])
    if invalid_shape_fields:
        targets.append(
            {
                "kind": "truth_claims",
                "gap_kind": "invalid_shape",
                "fields": invalid_shape_fields,
                "message": "Use a `truth_claims` object with supported fields such as `modified_files` and `tests_ran`.",
            }
        )

    for gap_kind, message_template in (
        ("unverified", "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: {fields}."),
        ("uncheckable", "Replace uncheckable `truth_claims` with checkable file or command claims, especially: {fields}."),
    ):
        fields = grouped.get(gap_kind, [])
        if not fields:
            continue
        targets.append(
            {
                "kind": "truth_claims",
                "gap_kind": gap_kind,
                "fields": fields,
                "message": message_template.format(fields=", ".join(fields)),
            }
        )

    truth_claims_diagnostics = _derived_truth_claims_diagnostics(truth_claims)
    if truth_claims_diagnostics:
        gap_description = _first_gap_description(truth_claims_diagnostics)
        if gap_description and targets:
            targets[0].setdefault("gap_description", gap_description)
    return targets


def _invariant_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    invariant_report: InvariantReport | None,
) -> list[dict[str, Any]]:
    if not entries and _derived_invariant_report_ok(invariant_report) is not False:
        return []

    failing_paths: list[str] = []
    if invariant_report is not None:
        failing_paths = [
            result.test_path
            for result in invariant_report.results
            if result.status in {"fail", "error", "missing"}
        ]
    return [
        {
            "kind": "invariants",
            "gap_kind": "failed",
            "paths": failing_paths,
            "message": (
                "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real."
                if failing_paths
                else "Resolve the invariant failure before claiming completion, or end truthfully if the invariant gap is still real."
            ),
        }
    ]


def _gap_description(value: Mapping[str, Any] | None) -> str | None:
    if not isinstance(value, Mapping):
        return None
    token = str(value.get("gap_description") or "").strip()
    return token or None


def _first_gap_description(values: list[dict[str, Any]]) -> str | None:
    for value in values:
        token = _gap_description(value)
        if token:
            return token
    return None
