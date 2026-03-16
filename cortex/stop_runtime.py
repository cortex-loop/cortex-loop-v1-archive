from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass
from enum import Enum
from pathlib import Path, PurePosixPath
from typing import Any

from .challenges import ChallengeEnforcer, ChallengeReport
from .core_helpers import (
    session_changed_files_since_baseline,
    session_git_snapshot,
    session_metadata,
    session_required_requirement_ids,
    session_witness_context,
)
from .genome import CortexGenome
from .graveyard import Graveyard
from .invariants import InvariantReport, InvariantRunner
from .requirements import (
    RequirementAuditEvaluation,
    TruthClaimsEvaluation,
    _normalize_command,
    evaluate_requirement_audit_payload,
    evaluate_truth_claims_payload,
)
from .stop_contract import (
    ContractDeficit,
    ContractDeficitKind,
    StopContract,
    make_contract_deficit,
    reconcile_required_requirement_ids,
    serialize_contract_deficit,
    structured_stop_contract_diagnostic,
)
from .stop_policy import compute_stop_outcome
from .stop_signals import (
    build_objective_gap_signature,
    build_stop_attempt_signature,
    classify_objective_gap_state,
    normalize_objective_gap_signature,
    stop_attempt_similarity,
)
from .store import SQLiteStore
from .utils import _as_bool, _as_string_list, _normalize_repo_relative_path, _unique_list

LOOP_WARNING = (
    "Stop attempt is highly similar to the previous failed Stop; reconsider the approach "
    "instead of refining the same attempt."
)


@dataclass(slots=True)
class StopPathOutcome:
    warnings: list[str]
    challenge_report: ChallengeReport | None
    challenge_diagnostics: list[dict[str, Any]]
    missing_challenge_coverage: bool
    invariant_report: InvariantReport | None
    requirement_audit: RequirementAuditEvaluation
    truth_claims: TruthClaimsEvaluation
    required_requirement_ids: list[str]
    required_requirement_ids_source: str
    contract_diagnostic: dict[str, Any] | None
    git_snapshot: dict[str, Any] | None
    stuck_declaration: dict[str, Any] | None
    structured_stop_violation: bool
    strict_message_fallback_violation: bool
    enforcement_pass: bool
    session_status: str
    recommend_revert: bool
    proceed: bool
    feedback_mode: str
    terminate_session: bool
    stop_stage: str | None
    stop_attempt_signature: dict[str, Any]
    loop_detected: bool
    loop_similarity: float | None
    objective_gap_state: str | None
    objective_gap_unchanged_attempts: int
    objective_gap_signature: dict[str, list[str]]
    objective_gap_reason: str
    repair_targets: list[dict[str, Any]]
    derived_evidence: dict[str, Any]
    pre_stop_review_card: dict[str, Any]
    scope_report: dict[str, Any]


class TruthClaimDeficitKind(str, Enum):
    INVALID_SHAPE = "invalid_shape"
    UNVERIFIED = "unverified"
    UNCHECKABLE = "uncheckable"


class ChallengeDeficitScopeKind(str, Enum):
    ALL = "all"
    CATEGORY = "category"


class ChallengeDeficitKind(str, Enum):
    MISSING = "missing"
    INVALID_SHAPE = "invalid_shape"
    UNCOVERED = "uncovered"
    UNVERIFIED = "unverified"
    UNCHECKABLE = "uncheckable"


class InvariantDeficitKind(str, Enum):
    MISSING_PATH = "missing_path"
    EXECUTION_FAILED = "execution_failed"
    FAILED = "failed"


class RequirementDeficitSubjectKind(str, Enum):
    AUDIT = "audit"
    ITEM = "item"
    REQUIREMENT = "requirement"


class RequirementDeficitKind(str, Enum):
    MISSING = "missing"
    INVALID_SHAPE = "invalid_shape"
    INCOMPLETE = "incomplete"
    EVIDENCE_MISSING = "evidence_missing"
    EVIDENCE_UNVERIFIED = "evidence_unverified"
    GAP_MISSING = "gap_missing"
    STATUS_INVALID = "status_invalid"
    DUPLICATE_ID = "duplicate_id"
    FAIL_DECLARED = "fail_declared"


@dataclass(frozen=True, slots=True)
class RequirementDeficit:
    subject_kind: RequirementDeficitSubjectKind
    gap_kind: RequirementDeficitKind
    requirement_id: str | None = None
    item_placeholder: str | None = None


@dataclass(frozen=True, slots=True)
class ChallengeDeficit:
    scope_kind: ChallengeDeficitScopeKind
    gap_kind: ChallengeDeficitKind
    category: str | None = None


@dataclass(frozen=True, slots=True)
class InvariantDeficit:
    test_path: str
    gap_kind: InvariantDeficitKind


@dataclass(frozen=True, slots=True)
class TruthClaimDeficit:
    field: str
    gap_kind: TruthClaimDeficitKind
    claim_identity: str | None = None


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
    ) -> StopPathOutcome:
        session_meta = self._session_metadata(self.store, session_id)
        warnings = list(stop_contract.warnings)
        baseline_git_snapshot = (
            dict(session_meta.get("git_snapshot"))
            if isinstance(session_meta.get("git_snapshot"), Mapping)
            else None
        )
        strict_message_fallback_violation = (
            self.genome.hooks.mode == "strict" and stop_contract.stop_source == "message_fallback"
        )
        contract_diagnostic = stop_contract.contract_diagnostic
        contract_deficit = stop_contract.contract_deficit
        if stop_contract.structured_stop_violation and contract_deficit is None:
            if stop_contract.stop_fields_fallback_used or stop_contract.stop_source == "message_fallback":
                contract_deficit = make_contract_deficit(ContractDeficitKind.TRAILER_FALLBACK_REJECTED)
            else:
                contract_deficit = make_contract_deficit(ContractDeficitKind.MISSING_STRUCTURED_STOP_FIELDS)
        if strict_message_fallback_violation:
            warnings.append(
                "Strict mode rejects Stop message-fallback payloads; send stop fields natively or via payload.stop_fields."
            )
            contract_deficit = make_contract_deficit(ContractDeficitKind.STRICT_MESSAGE_FALLBACK_REJECTED)
            if contract_diagnostic is None:
                contract_diagnostic = structured_stop_contract_diagnostic(
                    ContractDeficitKind.STRICT_MESSAGE_FALLBACK_REJECTED
                )

        coverage_payload = stop_contract.challenge_coverage
        challenge_report: ChallengeReport | None = None
        challenge_diagnostics: list[dict[str, Any]] = []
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
        observed_witness = (
            self._session_witness_context(self.store, session_id)
            if needs_witness
            else {"commands": [], "tools": []}
        )
        witness = observed_witness
        if isinstance(coverage_payload, Mapping):
            challenge_report = self.challenges.evaluate(
                session_id=session_id,
                coverage_payload=coverage_payload,
                require_verifiable_coverage=require_verifiable_challenge_coverage,
                root=self.root,
                witness=witness,
            )
            if not challenge_report.ok:
                warnings.append(
                    "Missing challenge coverage for categories: "
                    + ", ".join(challenge_report.missing_categories)
                )
            warnings.extend(challenge_report.config_warnings)
            challenge_diagnostics = list(challenge_report.diagnostics)
        elif coverage_payload is not None:
            missing_challenge_coverage = self.genome.challenges.require_coverage
            warnings.append(
                "Invalid challenge_coverage format; expected an object mapping category names to values."
            )
            challenge_diagnostics = self.challenges.invalid_coverage_diagnostics(coverage_payload)
        elif self.genome.challenges.require_coverage:
            missing_challenge_coverage = True
            message = (
                "No challenge_coverage provided in Stop payload; skipping challenge gate recording. "
                "Include challenge_coverage directly or via payload.stop_fields"
            )
            if self.genome.hooks.allow_message_stop_fallback:
                message += ", or as a STOP_FIELDS_JSON trailer"
            warnings.append(message + ".")
            challenge_diagnostics = self.challenges.missing_coverage_diagnostics()

        required_requirement_ids, requirement_ids_source, required_ids_warning = (
            reconcile_required_requirement_ids(
                self._session_required_requirement_ids(self.store, session_id),
                list(stop_contract.required_requirement_ids),
            )
        )
        if required_ids_warning:
            warnings.append(required_ids_warning)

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
        else:
            modified_files_error = "truth_claims.modified_files not present in stop payload"

        requirement_audit = evaluate_requirement_audit_payload(
            stop_contract.requirement_audit,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
            require_evidence_for_passed_requirement=self.genome.hooks.require_evidence_for_passed_requirement,
            required_requirement_ids=required_requirement_ids,
            root=self.root,
            witness=witness,
        )
        warnings.extend(requirement_audit.warnings)
        truth_claims = evaluate_truth_claims_payload(
            stop_contract.truth_claims,
            root=self.root,
            witness=witness,
            observed_modified_files=observed_modified_files,
            modified_files_error=modified_files_error,
        )
        warnings.extend(truth_claims.warnings)

        invariant_report = None
        if self.genome.invariants.run_on_stop and _as_bool(payload.get("run_invariants"), True):
            invariant_report = self.invariants.run(
                session_id=session_id,
                extra_pytest_args=_as_string_list(payload.get("pytest_args")),
            )
            if not invariant_report.ok:
                warnings.append("Invariant suite reported failures.")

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
        previous_signature = session_meta.get("stop_attempt_signature")
        loop_similarity = stop_attempt_similarity(
            previous_signature if isinstance(previous_signature, Mapping) else None,
            stop_attempt_signature,
        )
        loop_detected = bool(loop_similarity is not None and loop_similarity >= 0.85)
        objective_gap_signature = build_objective_gap_signature(
            stop_source=stop_contract.stop_source,
            stop_fields_fallback_used=stop_contract.stop_fields_fallback_used,
            structured_stop_violation=structured_stop_violation,
            strict_message_fallback_violation=strict_message_fallback_violation,
            challenge_report=challenge_report,
            challenge_diagnostics=challenge_diagnostics,
            missing_challenge_coverage=missing_challenge_coverage,
            requirement_audit=requirement_audit,
            required_requirement_ids=required_requirement_ids,
            truth_claims_report=truth_claims.report,
            truth_claims_gap=truth_claims.gap,
            invariant_report=invariant_report,
        )
        if contract_deficit is not None:
            objective_gap_signature = normalize_objective_gap_signature(
                {
                    **objective_gap_signature,
                    "contract": serialize_contract_deficit(contract_deficit),
                }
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
            contract_deficit = make_contract_deficit(ContractDeficitKind.UNKNOWN_STOP_FAILURE)
            objective_gap_signature = normalize_objective_gap_signature(
                {
                    **objective_gap_signature,
                    "contract": serialize_contract_deficit(contract_deficit),
                }
            )
        previous_objective_gap_signature = (
            session_meta.get("objective_gap_signature")
            if isinstance(session_meta.get("objective_gap_signature"), Mapping)
            else None
        )
        previous_unchanged_attempts = _safe_int(
            session_meta.get(
                "objective_gap_unchanged_attempts",
                session_meta.get("unchanged_objective_gap_attempts"),
            ),
            default=0,
        )
        objective_gap_state, objective_gap_unchanged_attempts, objective_gap_reason = classify_objective_gap_state(
            previous_signature=previous_objective_gap_signature,
            previous_attempts=previous_unchanged_attempts,
            current_signature=objective_gap_signature,
            session_status=verdict.session_status,
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        reconsider_required = objective_gap_state in {"stagnant", "misaligned"}
        terminate_session = objective_gap_state == "misaligned"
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
        if verdict.session_status != "completed":
            if objective_gap_state in {"stagnant", "misaligned"}:
                warnings.append(objective_gap_reason)
                if loop_detected:
                    warnings.append(
                        "Local stop attempt still resembles the previous failed Stop while the unresolved objective gap remains unchanged."
                    )
            elif loop_detected:
                warnings.append(LOOP_WARNING)
        enforcement_pass = verdict.session_status == "completed"
        repair_targets = _build_repair_targets(
            stop_stage=verdict.stop_stage,
            structured_stop_violation=structured_stop_violation,
            strict_message_fallback_violation=strict_message_fallback_violation,
            contract_deficit=contract_deficit,
            contract_diagnostic=contract_diagnostic,
            objective_gap_signature=objective_gap_signature,
            challenge_report=challenge_report,
            challenge_diagnostics=challenge_diagnostics,
            requirement_audit=requirement_audit,
            truth_claims=truth_claims,
            invariant_report=invariant_report,
        )
        derived_evidence = _build_derived_evidence(
            witness=observed_witness,
            observed_modified_files=observed_modified_files,
            observed_modified_files_reason=modified_files_error,
            required_requirement_ids=required_requirement_ids,
        )
        pre_stop_review_card = _build_pre_stop_review_card(
            root=self.root,
            session_metadata=session_meta,
            derived_evidence=derived_evidence,
            enforcement_pass=enforcement_pass,
            session_status=verdict.session_status,
            structured_stop_violation=structured_stop_violation,
            missing_challenge_coverage=missing_challenge_coverage,
            requirement_audit=requirement_audit,
            truth_claims=truth_claims,
            invariant_report=invariant_report,
            objective_gap_state=objective_gap_state,
            loop_detected=loop_detected,
        )
        scope_report = _build_scope_report(
            root=self.root,
            session_metadata=session_meta,
            derived_evidence=derived_evidence,
        )
        scope_warning = _scope_overreach_warning(scope_report)
        if scope_warning:
            warnings.append(scope_warning)

        return StopPathOutcome(
            warnings=warnings,
            challenge_report=challenge_report,
            challenge_diagnostics=challenge_diagnostics,
            missing_challenge_coverage=missing_challenge_coverage,
            invariant_report=invariant_report,
            requirement_audit=requirement_audit,
            truth_claims=truth_claims,
            required_requirement_ids=required_requirement_ids,
            required_requirement_ids_source=requirement_ids_source,
            contract_diagnostic=contract_diagnostic,
            git_snapshot=baseline_git_snapshot,
            stuck_declaration=stop_contract.stuck_declaration,
            structured_stop_violation=structured_stop_violation,
            strict_message_fallback_violation=strict_message_fallback_violation,
            enforcement_pass=enforcement_pass,
            session_status=verdict.session_status,
            recommend_revert=verdict.recommend_revert,
            proceed=verdict.proceed,
            feedback_mode=verdict.feedback_mode,
            terminate_session=verdict.terminate_session,
            stop_stage=verdict.stop_stage,
            stop_attempt_signature=stop_attempt_signature,
            loop_detected=loop_detected,
            loop_similarity=loop_similarity,
            objective_gap_state=objective_gap_state,
            objective_gap_unchanged_attempts=objective_gap_unchanged_attempts,
            objective_gap_signature=objective_gap_signature,
            objective_gap_reason=objective_gap_reason,
            repair_targets=repair_targets,
            derived_evidence=derived_evidence,
            pre_stop_review_card=pre_stop_review_card,
            scope_report=scope_report,
        )

    @staticmethod
    def close_session_metadata(
        *,
        outcome: StopPathOutcome,
        stop_contract: StopContract,
        executive_signature: str | None,
        executive_record: dict[str, Any] | None,
    ) -> dict[str, Any]:
        challenge_report = outcome.challenge_report
        invariant_report = outcome.invariant_report
        requirement_audit = outcome.requirement_audit
        truth_claims = outcome.truth_claims
        requirement_audit_gap = requirement_audit.gap
        truth_claims_gap = truth_claims.gap
        requirements_gate_gap = requirement_audit_gap or truth_claims_gap
        challenge_ok = None if challenge_report is None else challenge_report.ok
        invariant_ok = None if invariant_report is None else invariant_report.ok
        return {
            "hook": "Stop",
            "enforcement_pass": outcome.enforcement_pass,
            "challenge_ok": challenge_ok,
            "challenge_diagnostics": outcome.challenge_diagnostics,
            "challenge_coverage_missing": outcome.missing_challenge_coverage,
            "challenge_unverified_categories": (
                [] if challenge_report is None else challenge_report.unverified_categories
            ),
            "challenge_uncheckable_categories": (
                [] if challenge_report is None else challenge_report.uncheckable_categories
            ),
            "invariant_ok": invariant_ok,
            "requirement_audit_ok": (
                None
                if not isinstance(requirement_audit.details, Mapping)
                else requirement_audit.details.get("ok")
            ),
            "requirement_audit_diagnostics": requirement_audit.diagnostics,
            "requirement_audit_missing": requirement_audit.missing,
            "requirement_audit_gap": requirement_audit_gap,
            "truth_claims_ok": None if truth_claims.report is None else truth_claims.report["ok"],
            "truth_claims_diagnostics": truth_claims.diagnostics,
            "truth_claims_gap": truth_claims_gap,
            "requirements_gate_gap": requirements_gate_gap,
            "required_requirement_ids": outcome.required_requirement_ids,
            "required_requirement_ids_source": outcome.required_requirement_ids_source,
            "contract_diagnostic": outcome.contract_diagnostic,
            "git_snapshot": outcome.git_snapshot,
            "stuck_declared": outcome.stuck_declaration is not None,
            "stuck_declaration": outcome.stuck_declaration,
            "structured_stop_violation": outcome.structured_stop_violation,
            "stop_source": stop_contract.stop_source,
            "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "strict_message_fallback_violation": outcome.strict_message_fallback_violation,
            "feedback_mode": outcome.feedback_mode,
            "terminate_session": outcome.terminate_session,
            "stop_stage": outcome.stop_stage,
            "stop_attempt_signature": outcome.stop_attempt_signature,
            "loop_detected": outcome.loop_detected,
            "loop_similarity": outcome.loop_similarity,
            "objective_gap_state": outcome.objective_gap_state,
            "objective_gap_unchanged_attempts": outcome.objective_gap_unchanged_attempts,
            "objective_gap_signature": outcome.objective_gap_signature,
            "objective_gap_reason": outcome.objective_gap_reason,
            "repair_targets": outcome.repair_targets,
            "warnings": outcome.warnings,
            "derived_evidence": outcome.derived_evidence,
            "pre_stop_review_card": outcome.pre_stop_review_card,
            "scope_report": outcome.scope_report,
            "executive_last_stop_signature": executive_signature,
            "executive_memory_recorded": bool(executive_record),
            "executive_memory_record_id": None if executive_record is None else executive_record["id"],
        }

    @staticmethod
    def response_payload(
        *,
        outcome: StopPathOutcome,
        stop_contract: StopContract,
    ) -> dict[str, Any]:
        challenge_report = outcome.challenge_report
        requirement_audit = outcome.requirement_audit
        truth_claims = outcome.truth_claims
        return {
            "session_status": outcome.session_status,
            "challenge_report": None if challenge_report is None else challenge_report.to_dict(),
            "challenge_diagnostics": outcome.challenge_diagnostics,
            "challenge_coverage_missing": outcome.missing_challenge_coverage,
            "invariant_report": None if outcome.invariant_report is None else outcome.invariant_report.to_dict(),
            "requirement_audit_report": requirement_audit.report,
            "requirement_audit_diagnostics": requirement_audit.diagnostics,
            "truth_claims_report": truth_claims.report,
            "truth_claims_diagnostics": truth_claims.diagnostics,
            "required_requirement_ids": outcome.required_requirement_ids,
            "requirement_audit_missing": requirement_audit.missing,
            "requirement_audit_gap": requirement_audit.gap,
            "truth_claims_gap": truth_claims.gap,
            "requirements_gate_gap": requirement_audit.gap or truth_claims.gap,
            "enforcement_pass": outcome.enforcement_pass,
            "contract_diagnostic": outcome.contract_diagnostic,
            "stuck_declared": outcome.stuck_declaration is not None,
            "stuck_declaration": outcome.stuck_declaration,
            "structured_stop_violation": outcome.structured_stop_violation,
            "stop_source": stop_contract.stop_source,
            "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "feedback_mode": outcome.feedback_mode,
            "terminate_session": outcome.terminate_session,
            "stop_stage": outcome.stop_stage,
            "stop_attempt_signature": outcome.stop_attempt_signature,
            "loop_detected": outcome.loop_detected,
            "loop_similarity": outcome.loop_similarity,
            "objective_gap_state": outcome.objective_gap_state,
            "objective_gap_unchanged_attempts": outcome.objective_gap_unchanged_attempts,
            "objective_gap_signature": outcome.objective_gap_signature,
            "objective_gap_reason": outcome.objective_gap_reason,
            "repair_targets": outcome.repair_targets,
            "derived_evidence": outcome.derived_evidence,
            "pre_stop_review_card": outcome.pre_stop_review_card,
            "scope_report": outcome.scope_report,
            "recommend_revert": outcome.recommend_revert,
            "proceed": outcome.proceed,
        }


def _build_derived_evidence(
    *,
    witness: Mapping[str, Any] | None,
    observed_modified_files: list[str] | None,
    observed_modified_files_reason: str | None,
    required_requirement_ids: list[str],
) -> dict[str, Any]:
    observed_commands = _unique_list(
        [
            normalized
            for value in _as_string_list((witness or {}).get("commands"))
            if (normalized := _normalize_command(value))
        ]
    )
    observed_tools = _unique_list(_as_string_list((witness or {}).get("tools")))
    unavailable_reason = None
    if observed_modified_files is None:
        unavailable_reason = (
            str(observed_modified_files_reason or "").strip()
            or "session-scoped modified-files evidence unavailable"
        )
    return {
        "observed_commands": observed_commands,
        "observed_tools": observed_tools,
        "observed_modified_files": (
            None if observed_modified_files is None else _unique_list(_as_string_list(observed_modified_files))
        ),
        "observed_modified_files_reason": unavailable_reason,
        "required_requirement_ids": _unique_list(_as_string_list(required_requirement_ids)),
    }


def _build_pre_stop_review_card(
    *,
    root: Path,
    session_metadata: Mapping[str, Any],
    derived_evidence: Mapping[str, Any],
    enforcement_pass: bool,
    session_status: str,
    structured_stop_violation: bool,
    missing_challenge_coverage: bool,
    requirement_audit: RequirementAuditEvaluation,
    truth_claims: TruthClaimsEvaluation,
    invariant_report: InvariantReport | None,
    objective_gap_state: str | None,
    loop_detected: bool,
) -> dict[str, Any]:
    unexpected_changes = _pre_stop_unexpected_changes(
        root=root,
        session_metadata=session_metadata,
        derived_evidence=derived_evidence,
    )
    observed_modified_files = derived_evidence.get("observed_modified_files")
    scope_judgment = _pre_stop_scope_judgment(
        observed_modified_files_available=isinstance(observed_modified_files, list),
        declared_targets_present=bool(_declared_route_file_targets(root=root, session_metadata=session_metadata)),
        unexpected_changes=unexpected_changes,
    )
    return {
        "scope_judgment": scope_judgment,
        "completion_judgment": _pre_stop_completion_judgment(
            enforcement_pass=enforcement_pass,
            session_status=session_status,
        ),
        "unexpected_changes": unexpected_changes,
        "remaining_blocker": _pre_stop_remaining_blocker(
            enforcement_pass=enforcement_pass,
            structured_stop_violation=structured_stop_violation,
            missing_challenge_coverage=missing_challenge_coverage,
            requirement_audit=requirement_audit,
            truth_claims=truth_claims,
            invariant_report=invariant_report,
            objective_gap_state=objective_gap_state,
            loop_detected=loop_detected,
        ),
    }


def _declared_route_file_targets(*, root: Path, session_metadata: Mapping[str, Any]) -> list[str]:
    return [spec["path"] for spec in _declared_route_target_specs(root=root, session_metadata=session_metadata)]


def _declared_route_target_specs(*, root: Path, session_metadata: Mapping[str, Any]) -> list[dict[str, str]]:
    seen_paths: set[str] = set()
    specs: list[dict[str, str]] = []
    for raw_target in _as_string_list(session_metadata.get("route_observed_file_targets")):
        normalized = _normalize_repo_relative_path(raw_target, root=root)
        if normalized:
            target_path = normalized
        else:
            fallback = raw_target.strip().replace("\\", "/").removeprefix("./").rstrip("/")
            if not fallback or Path(fallback).is_absolute():
                continue
            target_path = fallback
        if target_path in seen_paths:
            continue
        seen_paths.add(target_path)
        raw_text = str(raw_target).strip().replace("\\", "/")
        candidate = root / target_path
        target_kind = "directory" if raw_text.endswith("/") or candidate.is_dir() else "file"
        specs.append({"path": target_path, "kind": target_kind})
    return specs


def _scope_report_route_value(
    session_metadata: Mapping[str, Any],
    *,
    field_name: str,
    allowed: frozenset[str],
) -> str | None:
    value = session_metadata.get(field_name)
    if isinstance(value, str) and value in allowed:
        return value
    return None


def _build_scope_report(
    *,
    root: Path,
    session_metadata: Mapping[str, Any],
    derived_evidence: Mapping[str, Any],
) -> dict[str, Any]:
    declared_target_specs = _declared_route_target_specs(root=root, session_metadata=session_metadata)
    declared_targets = [spec["path"] for spec in declared_target_specs]
    observed_modified_files = derived_evidence.get("observed_modified_files")
    adjacent_changes: list[str] = []
    out_of_scope_changes: list[str] = []
    if isinstance(observed_modified_files, list) and declared_targets:
        for path in _as_string_list(observed_modified_files):
            if path in declared_targets:
                continue
            if _is_scope_adjacent_change(path, declared_target_specs=declared_target_specs):
                adjacent_changes.append(path)
            else:
                out_of_scope_changes.append(path)
    classification = _scope_report_classification(
        observed_modified_files=observed_modified_files,
        declared_targets=declared_targets,
        adjacent_changes=adjacent_changes,
        out_of_scope_changes=out_of_scope_changes,
    )
    return {
        "classification": classification,
        "task_regime": _scope_report_route_value(
            session_metadata,
            field_name="task_regime",
            allowed=frozenset({"reflex", "localized_edit", "bounded_build", "open_ended"}),
        ),
        "assurance_class": _scope_report_route_value(
            session_metadata,
            field_name="assurance_class",
            allowed=frozenset({"light", "standard", "strict"}),
        ),
        "declared_targets": declared_targets,
        "adjacent_changes": adjacent_changes,
        "out_of_scope_changes": out_of_scope_changes,
        "basis": {
            "declared_targets_source": "route_observed_file_targets",
            "observed_modified_files_reason": (
                None
                if isinstance(observed_modified_files, list)
                else str(derived_evidence.get("observed_modified_files_reason") or "").strip() or None
            ),
            "adjacency_rule": (
                "exact declared target is in-scope; same-parent file is adjacent; "
                "file under declared directory target is adjacent"
            ),
        },
    }


def _scope_overreach_warning(scope_report: Mapping[str, Any]) -> str | None:
    if str(scope_report.get("classification") or "").strip() != "overbroad":
        return None
    out_of_scope_changes = _as_string_list(scope_report.get("out_of_scope_changes"))
    if not out_of_scope_changes:
        return "Observed changes extend beyond declared task targets."
    return (
        "Observed changes extend beyond declared task targets: "
        + ", ".join(out_of_scope_changes)
        + "."
    )


def _scope_report_classification(
    *,
    observed_modified_files: Any,
    declared_targets: list[str],
    adjacent_changes: list[str],
    out_of_scope_changes: list[str],
) -> str:
    if not isinstance(observed_modified_files, list) or not declared_targets:
        return "unassessable"
    if out_of_scope_changes:
        return "overbroad"
    if adjacent_changes:
        return "expanded_but_adjacent"
    return "within_expected_scope"


def _is_scope_adjacent_change(
    path: str,
    *,
    declared_target_specs: list[dict[str, str]],
) -> bool:
    change_path = PurePosixPath(path)
    for spec in declared_target_specs:
        target_path = PurePosixPath(spec["path"])
        if spec["kind"] == "directory":
            if target_path in change_path.parents:
                return True
            continue
        if change_path.parent == target_path.parent:
            return True
    return False


def _pre_stop_unexpected_changes(
    *,
    root: Path,
    session_metadata: Mapping[str, Any],
    derived_evidence: Mapping[str, Any],
) -> list[str] | None:
    observed_modified_files = derived_evidence.get("observed_modified_files")
    if not isinstance(observed_modified_files, list):
        return None
    declared_targets = set(_declared_route_file_targets(root=root, session_metadata=session_metadata))
    if not declared_targets:
        return None
    return [path for path in _as_string_list(observed_modified_files) if path not in declared_targets]


def _pre_stop_scope_judgment(
    *,
    observed_modified_files_available: bool,
    declared_targets_present: bool,
    unexpected_changes: list[str] | None,
) -> str:
    if not observed_modified_files_available or not declared_targets_present:
        return "unassessable"
    if unexpected_changes:
        return "unexpected_changes_present"
    return "consistent_with_declared_targets"


def _pre_stop_completion_judgment(
    *,
    enforcement_pass: bool,
    session_status: str,
) -> str:
    if enforcement_pass:
        return "completion_supported"
    if session_status == "stuck":
        return "truthful_stop_only"
    return "completion_blocked"


def _pre_stop_remaining_blocker(
    *,
    enforcement_pass: bool,
    structured_stop_violation: bool,
    missing_challenge_coverage: bool,
    requirement_audit: RequirementAuditEvaluation,
    truth_claims: TruthClaimsEvaluation,
    invariant_report: InvariantReport | None,
    objective_gap_state: str | None,
    loop_detected: bool,
) -> str | None:
    if enforcement_pass:
        return None
    if structured_stop_violation:
        return "structured_stop_violation"
    if missing_challenge_coverage:
        return "missing_challenge_coverage"
    if requirement_audit.missing:
        return "requirement_audit_missing"
    if requirement_audit.gap or truth_claims.gap:
        return "requirements_gate_gap"
    if invariant_report is not None and not invariant_report.ok:
        return "invariants_failed"
    if objective_gap_state == "misaligned":
        return "objective_gap_misaligned"
    if objective_gap_state == "stagnant":
        return "objective_gap_stagnant"
    if loop_detected:
        return "repeated_stop_attempt"
    return "unresolved_stop_gap"


def _safe_int(value: Any, *, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _build_repair_targets(
    *,
    stop_stage: str | None,
    structured_stop_violation: bool,
    strict_message_fallback_violation: bool,
    contract_deficit: ContractDeficit | None,
    contract_diagnostic: Mapping[str, Any] | None,
    objective_gap_signature: Mapping[str, list[str]],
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

    contract_entries = serialize_contract_deficit(contract_deficit)
    if structured_stop_violation or contract_deficit is not None:
        contract_kind = "invalid_message_fallback" if strict_message_fallback_violation else "structured_stop"
        _append(
            "contract",
            "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
            contract_kind=contract_kind,
            entries=contract_entries,
            gap_description=_gap_description(contract_diagnostic),
        )

    challenge_targets = _challenge_repair_targets(
        _challenge_deficits(objective_gap_signature.get("challenges", [])),
        challenge_report=challenge_report,
        challenge_diagnostics=challenge_diagnostics,
    )
    targets.extend(challenge_targets)

    requirement_targets = _requirement_repair_targets(
        _requirement_deficits(objective_gap_signature.get("requirements", [])),
        requirement_audit=requirement_audit,
    )
    targets.extend(requirement_targets)

    truth_targets = _truth_claim_repair_targets(
        _truth_claim_deficits(objective_gap_signature.get("truth_claims", [])),
        truth_claims=truth_claims,
    )
    targets.extend(truth_targets)

    invariant_targets = _invariant_repair_targets(
        _invariant_deficits(objective_gap_signature.get("invariants", [])),
        invariant_report=invariant_report,
    )
    targets.extend(invariant_targets)
    return targets


def _challenge_repair_targets(
    deficits: list[ChallengeDeficit],
    *,
    challenge_report: ChallengeReport | None,
    challenge_diagnostics: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    if not deficits:
        return []

    active_categories = [] if challenge_report is None else list(challenge_report.active_categories)
    targets: list[dict[str, Any]] = []
    if any(deficit.gap_kind is ChallengeDeficitKind.INVALID_SHAPE for deficit in deficits):
        targets.append(
            {
                "kind": "challenge_coverage",
                "gap_kind": "invalid_shape",
                "message": "Use a `challenge_coverage` object keyed by the active challenge categories, not a collapsed or invalid shape.",
                "categories": active_categories,
                "gap_description": _first_gap_description(challenge_diagnostics),
            }
        )
    for gap_kind in (
        ChallengeDeficitKind.MISSING,
        ChallengeDeficitKind.UNCOVERED,
        ChallengeDeficitKind.UNVERIFIED,
        ChallengeDeficitKind.UNCHECKABLE,
    ):
        raw_categories: list[str] = []
        named_categories: list[str] = []
        uses_all_categories = False
        for deficit in deficits:
            if deficit.gap_kind is not gap_kind:
                continue
            if deficit.scope_kind is ChallengeDeficitScopeKind.ALL:
                uses_all_categories = True
                token = "__all__"
            else:
                token = str(deficit.category or "").strip()
            if token and token not in raw_categories:
                raw_categories.append(token)
            if (
                deficit.scope_kind is ChallengeDeficitScopeKind.CATEGORY
                and token
                and token not in named_categories
            ):
                named_categories.append(token)
        if not raw_categories:
            continue
        display_categories = active_categories if uses_all_categories and active_categories else named_categories
        if gap_kind in {ChallengeDeficitKind.MISSING, ChallengeDeficitKind.UNCOVERED} and display_categories:
            message = (
                "Provide category-specific `challenge_coverage` objects with evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind is ChallengeDeficitKind.UNVERIFIED and display_categories:
            message = (
                "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind is ChallengeDeficitKind.UNCHECKABLE and display_categories:
            message = (
                "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind in {ChallengeDeficitKind.MISSING, ChallengeDeficitKind.UNCOVERED}:
            message = "Provide category-specific `challenge_coverage` objects for every active category."
            display_categories = raw_categories
        elif gap_kind is ChallengeDeficitKind.UNVERIFIED:
            message = "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for every affected category."
            display_categories = raw_categories
        else:
            message = "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for every affected category."
            display_categories = raw_categories
        targets.append(
            {
                "kind": "challenge_coverage",
                "gap_kind": gap_kind.value,
                "categories": display_categories,
                "message": message,
            }
        )
    return targets


def _challenge_deficits(entries: list[str]) -> list[ChallengeDeficit]:
    deficits: list[ChallengeDeficit] = []
    seen: set[tuple[ChallengeDeficitScopeKind, ChallengeDeficitKind, str | None]] = set()
    for raw_entry in entries:
        entry = str(raw_entry).strip()
        if not entry:
            continue
        subject_token, sep, gap_kind_text = entry.partition(":")
        if sep != ":":
            continue
        subject_token = subject_token.strip()
        gap_kind_text = gap_kind_text.strip()
        if not subject_token:
            continue
        try:
            gap_kind = ChallengeDeficitKind(gap_kind_text)
        except ValueError:
            continue
        if subject_token == "__all__":
            deficit = ChallengeDeficit(
                scope_kind=ChallengeDeficitScopeKind.ALL,
                gap_kind=gap_kind,
            )
        else:
            deficit = ChallengeDeficit(
                scope_kind=ChallengeDeficitScopeKind.CATEGORY,
                gap_kind=gap_kind,
                category=subject_token,
            )
        token = (deficit.scope_kind, deficit.gap_kind, deficit.category)
        if token in seen:
            continue
        seen.add(token)
        deficits.append(deficit)
    return deficits


def _requirement_repair_targets(
    deficits: list[RequirementDeficit],
    *,
    requirement_audit: RequirementAuditEvaluation,
) -> list[dict[str, Any]]:
    if not deficits:
        return []
    targets: list[dict[str, Any]] = []
    audit_gap_kinds = {
        deficit.gap_kind for deficit in deficits if deficit.subject_kind is RequirementDeficitSubjectKind.AUDIT
    }
    if RequirementDeficitKind.MISSING in audit_gap_kinds:
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "missing",
                "message": "Include `requirement_audit.items` with exact requirement ids, exact `status` values, and evidence for every passed item.",
            }
        )
    if RequirementDeficitKind.INVALID_SHAPE in audit_gap_kinds:
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "invalid_shape",
                "message": "Use a `requirement_audit` object with an `items` list of requirement entries, not an invalid payload shape.",
            }
        )
    if RequirementDeficitKind.INCOMPLETE in audit_gap_kinds:
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "incomplete",
                "message": "Set `requirement_audit.completeness_verdict` to `pass` or `fail` so it matches the reported items truthfully.",
            }
        )

    for gap_kind, message_template in (
        (RequirementDeficitKind.MISSING, "Add required `requirement_audit.items` for: {items}."),
        (RequirementDeficitKind.EVIDENCE_MISSING, "Add `evidence` arrays for passed `requirement_audit.items`: {items}."),
        (RequirementDeficitKind.EVIDENCE_UNVERIFIED, "Replace unverifiable evidence for `requirement_audit.items`: {items}."),
        (RequirementDeficitKind.GAP_MISSING, "If these requirements remain `fail`, add truthful `gap` descriptions: {items}."),
        (RequirementDeficitKind.STATUS_INVALID, "Use exact `status: \"pass\"` or `status: \"fail\"` for: {items}."),
        (RequirementDeficitKind.DUPLICATE_ID, "Use each requirement id only once in `requirement_audit.items`: {items}."),
        (RequirementDeficitKind.FAIL_DECLARED, "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: {items}."),
    ):
        item_ids: list[str] = []
        for deficit in deficits:
            if deficit.subject_kind is not RequirementDeficitSubjectKind.REQUIREMENT or deficit.gap_kind is not gap_kind:
                continue
            requirement_id = str(deficit.requirement_id or "").strip()
            if requirement_id and requirement_id not in item_ids:
                item_ids.append(requirement_id)
        if not item_ids:
            continue
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": gap_kind.value,
                "requirement_ids": item_ids,
                "message": message_template.format(items=", ".join(item_ids)),
            }
        )

    item_placeholders: list[str] = []
    for deficit in deficits:
        if deficit.subject_kind is not RequirementDeficitSubjectKind.ITEM:
            continue
        if deficit.gap_kind not in {RequirementDeficitKind.INVALID_SHAPE, RequirementDeficitKind.MISSING}:
            continue
        placeholder = str(deficit.item_placeholder or "").strip()
        if placeholder and placeholder not in item_placeholders:
            item_placeholders.append(placeholder)
    if item_placeholders:
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "item_shape",
                "message": "Repair malformed `requirement_audit.items` entries so each item has a non-empty `id`, valid `status`, and the required supporting fields.",
                "items": item_placeholders,
            }
        )

    if requirement_audit.diagnostics:
        gap_description = _first_gap_description(requirement_audit.diagnostics)
        if gap_description and targets:
            targets[0].setdefault("gap_description", gap_description)
    return targets


def _requirement_deficits(entries: list[str]) -> list[RequirementDeficit]:
    deficits: list[RequirementDeficit] = []
    seen: set[tuple[RequirementDeficitSubjectKind, RequirementDeficitKind, str | None, str | None]] = set()
    for raw_entry in entries:
        entry = str(raw_entry).strip()
        if not entry:
            continue
        subject_token, sep, gap_kind_text = entry.partition(":")
        if sep != ":":
            continue
        subject_token = subject_token.strip()
        gap_kind_text = gap_kind_text.strip()
        if not subject_token:
            continue
        try:
            gap_kind = RequirementDeficitKind(gap_kind_text)
        except ValueError:
            continue
        if subject_token == "__audit__":
            deficit = RequirementDeficit(
                subject_kind=RequirementDeficitSubjectKind.AUDIT,
                gap_kind=gap_kind,
            )
        elif subject_token.startswith("__item_"):
            deficit = RequirementDeficit(
                subject_kind=RequirementDeficitSubjectKind.ITEM,
                gap_kind=gap_kind,
                item_placeholder=subject_token,
            )
        else:
            deficit = RequirementDeficit(
                subject_kind=RequirementDeficitSubjectKind.REQUIREMENT,
                gap_kind=gap_kind,
                requirement_id=subject_token,
            )
        token = (deficit.subject_kind, deficit.gap_kind, deficit.requirement_id, deficit.item_placeholder)
        if token in seen:
            continue
        seen.add(token)
        deficits.append(deficit)
    return deficits


def _truth_claim_repair_targets(
    deficits: list[TruthClaimDeficit],
    *,
    truth_claims: TruthClaimsEvaluation,
) -> list[dict[str, Any]]:
    if not deficits:
        return []

    grouped: dict[TruthClaimDeficitKind, list[str]] = {}
    for deficit in deficits:
        grouped.setdefault(deficit.gap_kind, [])
        if deficit.field not in grouped[deficit.gap_kind]:
            grouped[deficit.gap_kind].append(deficit.field)

    targets: list[dict[str, Any]] = []
    invalid_shape_fields = grouped.get(TruthClaimDeficitKind.INVALID_SHAPE, [])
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
        (TruthClaimDeficitKind.UNVERIFIED, "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: {fields}."),
        (TruthClaimDeficitKind.UNCHECKABLE, "Replace uncheckable `truth_claims` with checkable file or command claims, especially: {fields}."),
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

    if truth_claims.diagnostics:
        gap_description = _first_gap_description(truth_claims.diagnostics)
        if gap_description and targets:
            targets[0].setdefault("gap_description", gap_description)
    return targets


def _truth_claim_deficits(entries: list[str]) -> list[TruthClaimDeficit]:
    deficits: list[TruthClaimDeficit] = []
    seen: set[tuple[str, TruthClaimDeficitKind, str | None]] = set()
    for raw_entry in entries:
        entry = str(raw_entry).strip()
        if not entry:
            continue
        deficit: TruthClaimDeficit | None = None
        if entry == "__truth_claims__:invalid_shape":
            deficit = TruthClaimDeficit(
                field="__truth_claims__",
                gap_kind=TruthClaimDeficitKind.INVALID_SHAPE,
            )
        else:
            parts = [part.strip() for part in entry.rsplit(":", 2)]
            if len(parts) != 3:
                continue
            field_name, claim_identity, gap_kind_text = parts
            if not field_name:
                continue
            try:
                gap_kind = TruthClaimDeficitKind(gap_kind_text)
            except ValueError:
                continue
            if gap_kind is TruthClaimDeficitKind.INVALID_SHAPE:
                continue
            deficit = TruthClaimDeficit(
                field=field_name,
                gap_kind=gap_kind,
                claim_identity=claim_identity or None,
            )
        token = (deficit.field, deficit.gap_kind, deficit.claim_identity)
        if token in seen:
            continue
        seen.add(token)
        deficits.append(deficit)
    return deficits


def _invariant_repair_targets(
    deficits: list[InvariantDeficit],
    *,
    invariant_report: InvariantReport | None,
) -> list[dict[str, Any]]:
    if not deficits and (invariant_report is None or invariant_report.ok):
        return []

    failing_paths: list[str] = []
    if invariant_report is not None:
        failing_paths = [
            result.test_path
            for result in invariant_report.results
            if result.status in {"fail", "error", "missing"}
        ]
    if not failing_paths:
        for deficit in deficits:
            if deficit.test_path and deficit.test_path not in failing_paths:
                failing_paths.append(deficit.test_path)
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


def _invariant_deficits(entries: list[str]) -> list[InvariantDeficit]:
    deficits: list[InvariantDeficit] = []
    seen: set[tuple[str, InvariantDeficitKind]] = set()
    for raw_entry in entries:
        entry = str(raw_entry).strip()
        if not entry:
            continue
        test_path, sep, gap_kind_text = entry.rpartition(":")
        if sep != ":":
            continue
        test_path = test_path.strip()
        gap_kind_text = gap_kind_text.strip()
        if not test_path:
            continue
        try:
            gap_kind = InvariantDeficitKind(gap_kind_text)
        except ValueError:
            continue
        token = (test_path, gap_kind)
        if token in seen:
            continue
        seen.add(token)
        deficits.append(InvariantDeficit(test_path=test_path, gap_kind=gap_kind))
    return deficits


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
