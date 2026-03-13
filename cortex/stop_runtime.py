from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .challenges import (
    ChallengeCoverage,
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
    InvariantCaseResult,
    InvariantRunner,
    _derived_invariant_had_errors,
    _derived_invariant_ok,
    _invariant_diagnostic,
)
from .objective_gap_entries import ObjectiveGapEntry, serialize_gap_entries, serialize_objective_gap_signature
from .requirements import (
    _command_claim_matches,
    _looks_like_command,
    _normalize_command,
    evaluate_requirement_audit_payload,
    evaluate_truth_claims_payload,
    serialize_requirement_audit_report,
    serialize_truth_claims_report,
)
from .stop_contract import (
    StopContract,
    reconcile_required_requirement_ids,
    structured_stop_contract_diagnostic,
)
from .stop_policy import (
    ControlAction,
    StopBoundaryVerdict,
    StopPathHardFacts,
    StopVerdict,
    _boundary_hard_facts,
    compute_stop_boundary_verdict,
    compute_stop_control_posture,
)
from .stop_signals import (
    build_objective_gap_signature,
    build_stop_attempt_signature,
    classify_objective_gap_state,
    objective_gap_reason_for_state,
    stop_attempt_similarity,
)
from .store import SQLiteStore
from .templates import BUILTIN_CHALLENGE_TEMPLATES
from .utils import _as_bool, _as_string_list

LOOP_WARNING = (
    "Stop attempt is highly similar to the previous failed Stop; reconsider the approach "
    "instead of refining the same attempt."
)

@dataclass(slots=True)
class MemoryState:
    previous_stop_signature: dict[str, Any] | None; previous_objective_gap_signature: dict[str, Any] | None  # noqa: E702
    objective_gap_unchanged_attempts: int


@dataclass(slots=True)
class StopPathKernelState:
    hard_facts: StopPathHardFacts; objective_gap_signature: dict[str, list[ObjectiveGapEntry]]; memory: MemoryState  # noqa: E702


@dataclass(slots=True)
class WitnessBundle:
    challenge_report: StopPathChallengeEvidence | None; invariant_report: StopPathInvariantEvidence | None  # noqa: E702
    requirement_audit: StopPathRequirementAuditEvidence | None; truth_claims: StopPathTruthClaimsEvidence | None  # noqa: E702


@dataclass(slots=True)
class StopPathTransition:
    objective_gap_state: str | None; next_memory: MemoryState  # noqa: E702


@dataclass(slots=True)
class CanonicalClaims:
    session_status: str; contract_gap_kind: str | None; challenge_ok: bool | None  # noqa: E702
    challenge_coverage_missing: bool; invariant_ok: bool | None  # noqa: E702
    requirements_gate_gap: bool; requirement_audit_missing: bool; stuck_declared: bool  # noqa: E702
    objective_gap_signature: dict[str, list[ObjectiveGapEntry]]


@dataclass(slots=True)
class StopPathChallengeEvidence:
    results: list[ChallengeCoverage]; diagnostics: list[dict[str, Any]]  # noqa: E702


@dataclass(slots=True)
class StopPathRequirementAuditEvidence:
    report: dict[str, Any] | None
    gap_entries: list[ObjectiveGapEntry] = field(default_factory=list)


@dataclass(slots=True)
class StopPathTruthClaimsEvidence:
    report: dict[str, Any] | None
    gap_entries: list[ObjectiveGapEntry] = field(default_factory=list)


@dataclass(slots=True)
class StopPathInvariantEvidence:
    results: list[InvariantCaseResult]; diagnostics: list[dict[str, Any]]  # noqa: E702


@dataclass(slots=True)
class StopPathKernelBoundary:
    state: StopPathKernelState; transition: StopPathTransition; action: ControlAction; claims: CanonicalClaims  # noqa: E702


@dataclass(slots=True)
class StopPathOutcome:
    kernel: StopPathKernelBoundary; witness: WitnessBundle | None  # noqa: E702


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
        witness_context = (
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
                witness=witness_context,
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
            witness=witness_context,
        )
        truth_claims = evaluate_truth_claims_payload(
            stop_contract.truth_claims,
            root=self.root,
            witness=witness_context,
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
            witness=witness_context,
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
        hard_facts = StopPathHardFacts(
            challenge_ok=challenge_ok,
            invariant_ok=invariant_ok,
            invariant_recommend_revert=bool(invariant_report and invariant_report.recommend_revert),
            missing_challenge_coverage=missing_challenge_coverage,
            requirements_gate_gap=requirements_gate_gap,
            requirement_audit_missing=requirement_audit.missing,
            contract_gap_kind=_contract_gap_kind(
                stop_contract=stop_contract,
                strict_message_fallback_violation=strict_message_fallback_violation,
            ),
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        hard_facts = _boundary_hard_facts(
            mode=self.genome.hooks.mode,
            hard_facts=hard_facts,
            fail_on_missing_challenge_coverage=self.genome.hooks.fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=self.genome.hooks.fail_on_requirement_audit_gap,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
        )
        boundary_verdict = compute_stop_boundary_verdict(
            hard_facts=hard_facts,
        )
        memory = _load_memory_state(session_meta)
        kernel_state = StopPathKernelState(
            hard_facts=hard_facts,
            objective_gap_signature=objective_gap_signature,
            memory=memory,
        )
        transition = _build_stop_path_transition(
            memory=memory,
            current_objective_gap_signature=objective_gap_signature,
            session_status=boundary_verdict.session_status,
            stuck_declared=hard_facts.stuck_declared,
            stop_attempt_signature=stop_attempt_signature,
        )
        verdict = StopPathRunner.final_verdict_from_boundary(
            boundary_verdict=boundary_verdict,
            hard_facts=hard_facts,
            transition=transition,
            mode=self.genome.hooks.mode,
            fail_on_missing_challenge_coverage=self.genome.hooks.fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=self.genome.hooks.fail_on_requirement_audit_gap,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
        )
        claims = _build_stop_path_claims(verdict=verdict, hard_facts=hard_facts, objective_gap_signature=objective_gap_signature)
        post_run_challenge_report = None if challenge_report is None else StopPathChallengeEvidence(
            results=list(challenge_report.results),
            diagnostics=[dict(item) for item in challenge_report.diagnostics],
        )
        post_run_requirement_audit = (
            None
            if requirement_audit.report is None and not requirement_audit.gap_entries
            else StopPathRequirementAuditEvidence(
                report=requirement_audit.report,
                gap_entries=list(requirement_audit.gap_entries),
            )
        )
        post_run_truth_claims = (
            None
            if truth_claims.report is None
            else StopPathTruthClaimsEvidence(
                report=truth_claims.report,
                gap_entries=list(truth_claims.gap_entries),
            )
        )
        post_run_invariant_report = None if invariant_report is None else StopPathInvariantEvidence(
            results=list(invariant_report.results),
            diagnostics=[] if invariant_report.results else [dict(item) for item in invariant_report.diagnostics],
        )
        return StopPathOutcome(
            kernel=StopPathKernelBoundary(
                state=kernel_state,
                transition=transition,
                action=verdict.control_action,
                claims=claims,
            ),
            witness=_build_witness_bundle(
                challenge_report=post_run_challenge_report,
                invariant_report=post_run_invariant_report,
                requirement_audit=post_run_requirement_audit,
                truth_claims=post_run_truth_claims,
            ),
        )

    @staticmethod
    def response_warnings(
        *, outcome: StopPathOutcome, stop_contract: StopContract, transition: StopPathTransition | None = None,
        mode: str, fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False, allow_message_stop_fallback: bool, challenge_coverage_required: bool,
        required_requirement_ids: list[str], required_requirement_ids_source: str,
        active_challenge_categories: list[str] | None = None,
        claims: CanonicalClaims | None = None,
    ) -> list[str]:
        kernel = outcome.kernel
        kernel_state = kernel.state
        witness = outcome.witness
        challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)
        use_stored_claims = transition is None and claims is None
        transition = transition or kernel.transition
        current_stop_attempt_signature = _current_stop_attempt_signature(transition)
        claims = claims or (
            kernel.claims
            if use_stored_claims
            else StopPathRunner.canonical_claims(
                outcome=outcome,
                transition=transition,
                mode=mode,
                fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
                fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
                require_requirement_audit=require_requirement_audit,
            )
        )
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=kernel_state.memory.previous_stop_signature,
            stop_attempt_signature=current_stop_attempt_signature,
        )
        return _derived_stop_warnings(
            witness=witness,
            transition=transition,
            objective_gap_state=transition.objective_gap_state,
            session_status=claims.session_status,
            objective_gap_signature=claims.objective_gap_signature,
            challenge_ok=claims.challenge_ok,
            requirement_audit_missing=claims.requirement_audit_missing,
            stop_attempt_signature=current_stop_attempt_signature,
            stop_contract=stop_contract,
            loop_similarity=loop_similarity,
            mode=mode,
            allow_message_stop_fallback=allow_message_stop_fallback,
            challenge_coverage_required=challenge_coverage_required,
            required_requirement_ids=required_requirement_ids,
            required_requirement_ids_source=required_requirement_ids_source,
            active_challenge_categories=active_challenge_categories,
        )

    @staticmethod
    def close_session_metadata(
        *, outcome: StopPathOutcome, stop_contract: StopContract, transition: StopPathTransition | None = None,
        mode: str = "advisory", fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False, challenge_coverage_required: bool, required_requirement_ids: list[str],
        required_requirement_ids_source: str, git_snapshot: dict[str, Any] | None, executive_signature: str | None,
        executive_record: dict[str, Any] | None, active_challenge_categories: list[str] | None = None,
        claims: CanonicalClaims | None = None,
        action: ControlAction | None = None,
    ) -> dict[str, Any]:
        kernel = outcome.kernel
        kernel_state = kernel.state
        witness = outcome.witness
        challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)
        use_stored_transition = transition is None
        use_stored_claim_surface = claims is None or claims is kernel.claims
        use_stored_control_surface = use_stored_transition and action is None and use_stored_claim_surface
        transition = kernel.transition if use_stored_transition else transition
        current_stop_attempt_signature = _current_stop_attempt_signature(transition)
        claims = (kernel.claims if claims is None else claims) if use_stored_control_surface else claims or StopPathRunner.canonical_claims(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        action = kernel.action if use_stored_control_surface else action or StopPathRunner.canonical_control_action(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        requirement_audit_missing = claims.requirement_audit_missing
        contract_diagnostic = _claims_contract_diagnostic(claims)
        stuck_declaration = stop_contract.stuck_declaration
        requirement_audit_gap = _derived_requirement_audit_gap(requirement_audit)
        truth_claims_gap = _derived_truth_claims_gap(truth_claims)
        requirements_gate_gap = claims.requirements_gate_gap
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=kernel_state.memory.previous_stop_signature,
            stop_attempt_signature=current_stop_attempt_signature,
        )
        challenge_ok = claims.challenge_ok
        invariant_ok = claims.invariant_ok
        effective_challenge_diagnostics = _derived_challenge_diagnostics(
            challenge_report=challenge_report,
            objective_gap_signature=claims.objective_gap_signature,
            challenge_coverage=stop_contract.challenge_coverage,
            active_challenge_categories=active_challenge_categories,
        )
        claim_projection = _project_stop_claim_surface(claims=claims, action=action, transition=transition)
        repair_targets = _derived_repair_targets(
            outcome,
            stop_stage=claim_projection["stop_stage"],
            challenge_diagnostics=effective_challenge_diagnostics,
            active_challenge_categories=active_challenge_categories,
        )
        challenge_coverage_missing = claims.challenge_coverage_missing
        return {
            "hook": "Stop",
            "enforcement_pass": claim_projection["enforcement_pass"],
            "challenge_ok": challenge_ok,
            "challenge_diagnostics": serialize_challenge_diagnostics(effective_challenge_diagnostics),
            "challenge_coverage_missing": challenge_coverage_missing,
            "challenge_unverified_categories": (
                _derived_challenge_unverified_categories(challenge_report)
            ),
            "challenge_uncheckable_categories": (
                _derived_challenge_uncheckable_categories(challenge_report)
            ),
            "invariant_ok": invariant_ok,
            "requirement_audit_ok": _derived_requirement_audit_ok(
                requirement_audit,
                requirement_audit_missing=requirement_audit_missing,
            ),
            "requirement_audit_diagnostics": _derived_requirement_audit_diagnostics(requirement_audit), "requirement_audit_missing": requirement_audit_missing,
            "requirement_audit_gap": requirement_audit_gap,
            "truth_claims_ok": None if truth_claims is None or truth_claims.report is None else truth_claims.report["ok"],
            "truth_claims_diagnostics": _derived_truth_claims_diagnostics(truth_claims), "truth_claims_gap": truth_claims_gap,
            "requirements_gate_gap": requirements_gate_gap,
            "required_requirement_ids": required_requirement_ids,
            "required_requirement_ids_source": required_requirement_ids_source,
            "contract_diagnostic": contract_diagnostic, "git_snapshot": git_snapshot,
            "stuck_declared": claims.stuck_declared, "stuck_declaration": stuck_declaration,
            "structured_stop_violation": _claims_structured_stop_violation(claims),
            "stop_source": stop_contract.stop_source, "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "strict_message_fallback_violation": _claims_strict_message_fallback_violation(claims),
            "feedback_mode": claim_projection["feedback_mode"],
            "terminate_session": claim_projection["terminate_session"],
            "stop_stage": claim_projection["stop_stage"],
            "memory": _serialize_memory_state(transition.next_memory),
            "stop_attempt_signature": current_stop_attempt_signature, "loop_detected": _derived_loop_detected(loop_similarity),
            "loop_similarity": loop_similarity,
            "objective_gap_state": claim_projection["objective_gap_state"],
            "objective_gap_unchanged_attempts": claim_projection["objective_gap_unchanged_attempts"],
            "objective_gap_signature": serialize_objective_gap_signature(claims.objective_gap_signature),
            "objective_gap_reason": claim_projection["objective_gap_reason"],
            "repair_targets": repair_targets,
            "executive_last_stop_signature": executive_signature, "executive_memory_recorded": bool(executive_record),
            "executive_memory_record_id": None if executive_record is None else executive_record["id"],
        }

    @staticmethod
    def response_payload(
        *, outcome: StopPathOutcome, transition: StopPathTransition | None = None, stop_contract: StopContract,
        challenge_coverage_required: bool, required_requirement_ids: list[str], mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False, recommend_revert_on_invariant_failure: bool = True,
        active_challenge_categories: list[str] | None = None, invariant_configured_paths: list[str] | None = None,
        custom_challenge_paths: list[str] | None = None,
        claims: CanonicalClaims | None = None,
        action: ControlAction | None = None,
    ) -> dict[str, Any]:
        kernel = outcome.kernel
        kernel_state = kernel.state
        witness = outcome.witness
        challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)
        use_stored_transition = transition is None
        use_stored_claim_surface = claims is None or claims is kernel.claims
        use_stored_control_surface = use_stored_transition and action is None and use_stored_claim_surface
        transition = kernel.transition if use_stored_transition else transition
        current_stop_attempt_signature = _current_stop_attempt_signature(transition)
        claims = (kernel.claims if claims is None else claims) if use_stored_control_surface else claims or StopPathRunner.canonical_claims(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        action = kernel.action if use_stored_control_surface else action or StopPathRunner.canonical_control_action(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        requirement_audit_missing = claims.requirement_audit_missing
        contract_diagnostic = _claims_contract_diagnostic(claims)
        stuck_declaration = stop_contract.stuck_declaration
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=kernel_state.memory.previous_stop_signature,
            stop_attempt_signature=current_stop_attempt_signature,
        )
        effective_challenge_diagnostics = _derived_challenge_diagnostics(
            challenge_report=challenge_report,
            objective_gap_signature=claims.objective_gap_signature,
            challenge_coverage=stop_contract.challenge_coverage,
            active_challenge_categories=active_challenge_categories,
        )
        claim_projection = _project_stop_claim_surface(claims=claims, action=action, transition=transition)
        repair_targets = _derived_repair_targets(
            outcome,
            stop_stage=claim_projection["stop_stage"],
            challenge_diagnostics=effective_challenge_diagnostics,
            active_challenge_categories=active_challenge_categories,
        )
        return {
            "session_status": claim_projection["session_status"],
            "challenge_report": _serialize_challenge_report(
                challenge_report,
                objective_gap_signature=claims.objective_gap_signature,
                challenge_ok=claims.challenge_ok,
                active_challenge_categories=active_challenge_categories,
                custom_challenge_paths=custom_challenge_paths,
            ),
            "challenge_diagnostics": serialize_challenge_diagnostics(effective_challenge_diagnostics),
            "challenge_coverage_missing": claims.challenge_coverage_missing,
            "invariant_report": _serialize_invariant_report(
                invariant_report=invariant_report,
                recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
                invariant_configured_paths=invariant_configured_paths,
            ),
            "requirement_audit_report": serialize_requirement_audit_report(
                None if requirement_audit is None else requirement_audit.report,
                gap_entries=[] if requirement_audit is None else requirement_audit.gap_entries,
            ),
            "requirement_audit_diagnostics": _derived_requirement_audit_diagnostics(requirement_audit),
            "truth_claims_report": serialize_truth_claims_report(
                None if truth_claims is None else truth_claims.report,
                gap_entries=[] if truth_claims is None else truth_claims.gap_entries,
            ),
            "truth_claims_diagnostics": _derived_truth_claims_diagnostics(truth_claims),
            "required_requirement_ids": required_requirement_ids, "requirement_audit_missing": requirement_audit_missing,
            "requirement_audit_gap": _derived_requirement_audit_gap(requirement_audit), "truth_claims_gap": _derived_truth_claims_gap(truth_claims),
            "requirements_gate_gap": claims.requirements_gate_gap,
            "enforcement_pass": claim_projection["enforcement_pass"], "contract_diagnostic": contract_diagnostic,
            "stuck_declared": claims.stuck_declared, "stuck_declaration": stuck_declaration,
            "structured_stop_violation": _claims_structured_stop_violation(claims),
            "stop_source": stop_contract.stop_source, "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "feedback_mode": claim_projection["feedback_mode"],
            "terminate_session": claim_projection["terminate_session"],
            "stop_stage": claim_projection["stop_stage"],
            "stop_attempt_signature": current_stop_attempt_signature, "loop_detected": _derived_loop_detected(loop_similarity),
            "loop_similarity": loop_similarity,
            "objective_gap_state": claim_projection["objective_gap_state"],
            "objective_gap_unchanged_attempts": claim_projection["objective_gap_unchanged_attempts"],
            "objective_gap_signature": serialize_objective_gap_signature(claims.objective_gap_signature),
            "objective_gap_reason": claim_projection["objective_gap_reason"],
            "repair_targets": repair_targets,
            "recommend_revert": claim_projection["recommend_revert"],
            "proceed": claim_projection["proceed"],
        }

    @staticmethod
    def canonical_claims(
        *,
        outcome: StopPathOutcome,
        transition: StopPathTransition | None = None,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> CanonicalClaims:
        kernel = outcome.kernel
        kernel_state = kernel.state
        transition = transition or kernel.transition
        verdict = StopPathRunner.final_verdict(
            hard_facts=kernel_state.hard_facts,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        return _build_stop_path_claims(verdict=verdict, hard_facts=kernel_state.hard_facts, objective_gap_signature=kernel_state.objective_gap_signature)

    @staticmethod
    def canonical_control_action(
        *,
        outcome: StopPathOutcome,
        transition: StopPathTransition | None = None,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> ControlAction:
        kernel = outcome.kernel
        transition = transition or kernel.transition
        verdict = StopPathRunner.final_verdict(
            hard_facts=kernel.state.hard_facts,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        return verdict.control_action

    @staticmethod
    def final_verdict(
        *,
        hard_facts: StopPathHardFacts,
        transition: StopPathTransition,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> StopVerdict:
        boundary_hard_facts = _boundary_hard_facts(
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
            hard_facts=hard_facts,
        )
        boundary_verdict = compute_stop_boundary_verdict(
            hard_facts=boundary_hard_facts,
        )
        return StopPathRunner.final_verdict_from_boundary(
            boundary_verdict=boundary_verdict,
            hard_facts=hard_facts,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )

    @staticmethod
    def final_verdict_from_boundary(
        *,
        boundary_verdict: StopBoundaryVerdict,
        hard_facts: StopPathHardFacts,
        transition: StopPathTransition,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> StopVerdict:
        control_action = compute_stop_control_posture(
            boundary_verdict=boundary_verdict,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
            hard_facts=hard_facts,
            reconsider_required=transition.objective_gap_state in {"stagnant", "terminal_identical_gap"},
            terminate_session=transition.objective_gap_state == "terminal_identical_gap",
        )
        return StopVerdict(
            session_status=boundary_verdict.session_status,
            control_action=control_action,
        )

def _safe_int(value: Any, *, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _derived_stop_response_proceed(*, session_status: str, recommend_revert: bool, stop_stage: str | None) -> bool:
    return session_status != "stuck" and not (recommend_revert or _derived_terminate_session(stop_stage))


def _derived_enforcement_pass(session_status: str) -> bool:
    return session_status == "completed"


def _project_stop_claim_surface(
    *,
    claims: CanonicalClaims,
    action: ControlAction,
    transition: StopPathTransition,
) -> dict[str, Any]:
    stop_stage = action.stop_stage
    terminate_session = _derived_terminate_session(stop_stage)
    return {
        "session_status": claims.session_status,
        "enforcement_pass": _derived_enforcement_pass(claims.session_status),
        "feedback_mode": _derived_feedback_mode(
            session_status=claims.session_status,
            stop_stage=stop_stage,
        ),
        "terminate_session": terminate_session,
        "stop_stage": stop_stage,
        "objective_gap_state": transition.objective_gap_state,
        "objective_gap_unchanged_attempts": transition.next_memory.objective_gap_unchanged_attempts,
        "objective_gap_reason": objective_gap_reason_for_state(transition.objective_gap_state),
        "recommend_revert": action.recommend_revert,
        "proceed": _derived_stop_response_proceed(
            session_status=claims.session_status,
            recommend_revert=action.recommend_revert,
            stop_stage=stop_stage,
        ),
    }


def _build_stop_path_transition(
    *, memory: MemoryState, current_objective_gap_signature: dict[str, list[ObjectiveGapEntry]], session_status: str,
    stuck_declared: bool, stop_attempt_signature: Mapping[str, Any],
) -> StopPathTransition:
    objective_gap_state, objective_gap_unchanged_attempts = classify_objective_gap_state(
        previous_signature=memory.previous_objective_gap_signature,
        previous_attempts=memory.objective_gap_unchanged_attempts,
        current_signature=current_objective_gap_signature,
        session_status=session_status,
        stuck_declared=stuck_declared,
    )
    return StopPathTransition(
        objective_gap_state=objective_gap_state,
        next_memory=MemoryState(
            previous_stop_signature=dict(stop_attempt_signature),
            previous_objective_gap_signature=serialize_objective_gap_signature(current_objective_gap_signature),
            objective_gap_unchanged_attempts=objective_gap_unchanged_attempts,
        ),
    )


def _build_stop_path_claims(
    *,
    verdict: StopVerdict,
    hard_facts: StopPathHardFacts,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
) -> CanonicalClaims:
    return CanonicalClaims(
        session_status=verdict.session_status,
        contract_gap_kind=hard_facts.contract_gap_kind,
        challenge_ok=hard_facts.challenge_ok,
        challenge_coverage_missing=hard_facts.missing_challenge_coverage,
        invariant_ok=hard_facts.invariant_ok,
        requirements_gate_gap=hard_facts.requirements_gate_gap,
        requirement_audit_missing=hard_facts.requirement_audit_missing,
        stuck_declared=hard_facts.stuck_declared,
        objective_gap_signature=_copy_objective_gap_signature(objective_gap_signature),
    )


def _build_witness_bundle(
    *,
    challenge_report: StopPathChallengeEvidence | None,
    invariant_report: StopPathInvariantEvidence | None,
    requirement_audit: StopPathRequirementAuditEvidence | None,
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> WitnessBundle | None:
    if (
        challenge_report is None
        and invariant_report is None
        and requirement_audit is None
        and truth_claims is None
    ):
        return None
    return WitnessBundle(
        challenge_report=challenge_report,
        invariant_report=invariant_report,
        requirement_audit=requirement_audit,
        truth_claims=truth_claims,
    )


def _copy_objective_gap_signature(objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]]) -> dict[str, list[ObjectiveGapEntry]]:
    return {namespace: list(entries) for namespace, entries in objective_gap_signature.items()}


def _witness_carriers(
    witness: WitnessBundle | None,
) -> tuple[
    StopPathChallengeEvidence | None,
    StopPathInvariantEvidence | None,
    StopPathRequirementAuditEvidence | None,
    StopPathTruthClaimsEvidence | None,
]:
    if witness is None:
        return None, None, None, None
    return (
        witness.challenge_report,
        witness.invariant_report,
        witness.requirement_audit,
        witness.truth_claims,
    )


def _contract_gap_kind(
    *,
    stop_contract: StopContract,
    strict_message_fallback_violation: bool,
) -> str | None:
    if strict_message_fallback_violation:
        return "strict_message_fallback_rejected"
    if not stop_contract.structured_stop_violation:
        return None
    if stop_contract.stop_fields_fallback_used:
        return "trailer_fallback_rejected"
    return "missing_structured_stop_fields"


def _derived_contract_diagnostic(
    hard_facts: StopPathHardFacts,
) -> dict[str, Any] | None:
    kind = hard_facts.contract_gap_kind
    if kind is None:
        return None
    return structured_stop_contract_diagnostic(kind)


def _claims_contract_diagnostic(claims: CanonicalClaims) -> dict[str, Any] | None:
    kind = claims.contract_gap_kind
    return None if kind is None else structured_stop_contract_diagnostic(kind)


def _derived_structured_stop_violation(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.structured_stop_violation


def _claims_structured_stop_violation(claims: CanonicalClaims) -> bool:
    return claims.contract_gap_kind is not None


def _derived_strict_message_fallback_violation(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.strict_message_fallback_violation


def _claims_strict_message_fallback_violation(claims: CanonicalClaims) -> bool:
    return claims.contract_gap_kind == "strict_message_fallback_rejected"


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
    witness: WitnessBundle | None,
    transition: StopPathTransition,
    objective_gap_state: str | None,
    session_status: str,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_ok: bool | None,
    requirement_audit_missing: bool,
    stop_attempt_signature: Mapping[str, Any],
    stop_contract: StopContract,
    loop_similarity: float | None,
    mode: str,
    allow_message_stop_fallback: bool,
    challenge_coverage_required: bool,
    required_requirement_ids: list[str],
    required_requirement_ids_source: str,
    active_challenge_categories: list[str] | None,
) -> list[str]:
    warnings = list(stop_contract.warnings)
    challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)

    if mode == "strict" and stop_contract.stop_source == "message_fallback":
        warnings.append(
            "Strict mode rejects Stop message-fallback payloads; send stop fields natively or via payload.stop_fields."
        )

    if challenge_report is not None:
        if _derived_challenge_ok(challenge_report, challenge_ok=challenge_ok) is False:
            warnings.append(
                "Missing challenge coverage for categories: "
                + ", ".join(_derived_challenge_missing_categories(challenge_report))
            )
        warnings.extend(
            _derived_challenge_config_warnings(
                challenge_report,
                active_challenge_categories=active_challenge_categories,
            )
        )
    elif _has_challenge_gap(objective_gap_signature, gap_kind="invalid_shape"):
        warnings.append(
            "Invalid challenge_coverage format; expected an object mapping category names to values."
        )
    elif (
        challenge_coverage_required
        and stop_contract.challenge_coverage is None
        and _has_challenge_gap(objective_gap_signature, gap_kind="missing")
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
        (
            *_derived_requirement_audit_warnings(
                requirement_audit,
                requirement_audit_missing=requirement_audit_missing,
                stop_contract=stop_contract,
                stop_attempt_signature=stop_attempt_signature,
            ),
            *_derived_truth_claims_warnings(truth_claims),
        )
    )

    if _derived_invariant_report_ok(invariant_report) is False:
        warnings.append("Invariant suite reported failures.")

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
    challenge_report: StopPathChallengeEvidence | None,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_coverage: Any,
    active_challenge_categories: list[str] | None,
) -> list[dict[str, Any]]:
    if challenge_report is not None: return list(challenge_report.diagnostics)  # noqa: E701
    if _has_challenge_gap(objective_gap_signature, gap_kind="invalid_shape"): return build_invalid_coverage_diagnostics(challenge_coverage)  # noqa: E701
    if _has_challenge_gap(objective_gap_signature, gap_kind="missing"): return build_missing_coverage_diagnostics(active_challenge_categories or [])  # noqa: E701
    return []


def _derived_challenge_result_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    categories: list[str] = []
    for result in challenge_report.results:
        category = str(result.category).strip()
        if category and category not in categories:
            categories.append(category)
    return categories


def _derived_challenge_config_warnings(
    challenge_report: StopPathChallengeEvidence | None,
    *,
    active_challenge_categories: list[str] | None,
) -> list[str]:
    warnings: list[str] = []
    if active_challenge_categories is not None:
        missing_builtin = [
            name for name in BUILTIN_CHALLENGE_TEMPLATES if name not in active_challenge_categories
        ]
        if missing_builtin:
            warnings.append(
                "Built-in challenge categories missing from active set: "
                + ", ".join(missing_builtin)
            )
    if challenge_report is None:
        return warnings
    for result in challenge_report.results:
        verification = (
            result.evidence.get("verification")
            if isinstance(result.evidence, Mapping)
            else None
        )
        if not isinstance(verification, Mapping):
            continue
        verification_status = str(verification.get("status") or "").strip()
        if verification_status not in {"unverified", "uncheckable"}:
            continue
        reason = str(verification.get("reason") or "missing verifiable evidence").strip()
        warnings.append(
            f"Challenge coverage '{result.category}' marked covered but evidence is "
            f"{verification_status}: {reason}"
        )
    return warnings


def _derived_challenge_coverage_missing(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.missing_challenge_coverage


def _derived_requirement_audit_missing(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.requirement_audit_missing


def _derived_invariant_report_diagnostics(
    invariant_report: StopPathInvariantEvidence | None,
) -> list[dict[str, Any]]:
    if invariant_report is None: return []  # noqa: E701
    if not invariant_report.results: return [dict(item) for item in invariant_report.diagnostics if isinstance(item, Mapping)]  # noqa: E701
    return [_invariant_diagnostic(result) for result in invariant_report.results if result.status in {"fail", "error", "missing"}]


def _derived_invariant_report_configured_paths(
    invariant_report: StopPathInvariantEvidence | None,
    *,
    invariant_configured_paths: list[str] | None = None,
) -> list[str]:
    return list(invariant_configured_paths) if invariant_configured_paths is not None else []


def _derived_invariant_report_ok(invariant_report: StopPathInvariantEvidence | None) -> bool | None:
    if invariant_report is None:
        return None
    return _derived_invariant_ok(invariant_report.results, diagnostics=_derived_invariant_report_diagnostics(invariant_report))


def _derived_invariant_report_recommend_revert(
    invariant_report: StopPathInvariantEvidence | None,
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
    invariant_report: StopPathInvariantEvidence | None,
    *,
    recommend_revert_on_invariant_failure: bool,
    invariant_configured_paths: list[str] | None = None,
) -> dict[str, Any] | None:
    if invariant_report is None:
        return None
    diagnostics = _derived_invariant_report_diagnostics(invariant_report)
    return {
        "configured_paths": _derived_invariant_report_configured_paths(invariant_report, invariant_configured_paths=invariant_configured_paths),
        "results": [result.to_dict() for result in invariant_report.results], "diagnostics": diagnostics,
        "ok": _derived_invariant_ok(invariant_report.results, diagnostics=diagnostics), "had_errors": _derived_invariant_had_errors(invariant_report.results),
        "recommend_revert": bool(
            _derived_invariant_report_recommend_revert(
                invariant_report,
                recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
            )
        ),
    }


def _serialize_challenge_report(
    challenge_report: StopPathChallengeEvidence | None,
    *,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_ok: bool | None,
    active_challenge_categories: list[str] | None = None,
    custom_challenge_paths: list[str] | None = None,
) -> dict[str, Any] | None:
    if challenge_report is None:
        return None
    return {
        "active_categories": (
            list(active_challenge_categories)
            if active_challenge_categories is not None
            else _derived_challenge_result_categories(challenge_report)
        ),
        "custom_paths": list(custom_challenge_paths or []),
        "results": [result.to_dict() for result in challenge_report.results],
        "missing_categories": _derived_challenge_missing_categories(challenge_report),
        "unverified_categories": _derived_challenge_unverified_categories(challenge_report),
        "uncheckable_categories": _derived_challenge_uncheckable_categories(challenge_report),
        "diagnostics": serialize_challenge_diagnostics(challenge_report.diagnostics),
        "config_warnings": _derived_challenge_config_warnings(
            challenge_report,
            active_challenge_categories=active_challenge_categories,
        ),
        "ok": bool(_derived_challenge_ok(challenge_report, challenge_ok=challenge_ok)),
        "gap_entries": serialize_gap_entries(objective_gap_signature.get("challenges", [])),
    }


def _challenge_verification_status(result: ChallengeCoverage) -> str:
    verification = result.evidence.get("verification")
    return (
        str(verification.get("status") or "")
        if isinstance(verification, Mapping)
        else ""
    )


def _derived_challenge_missing_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    return [result.category for result in challenge_report.results if not result.covered]


def _derived_challenge_unverified_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    return sorted(
        {
            result.category
            for result in challenge_report.results
            if _challenge_verification_status(result) == "unverified"
        }
    )


def _derived_challenge_uncheckable_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    return sorted(
        {
            result.category
            for result in challenge_report.results
            if _challenge_verification_status(result) == "uncheckable"
        }
    )


def _derived_challenge_ok(
    challenge_report: StopPathChallengeEvidence | None,
    *,
    challenge_ok: bool | None,
) -> bool | None:
    if challenge_report is None:
        return None
    return challenge_ok


def _derived_requirement_audit_ok(
    requirement_audit: StopPathRequirementAuditEvidence | None,
    *,
    requirement_audit_missing: bool,
) -> bool | None:
    if requirement_audit is None:
        return False if requirement_audit_missing else None
    if requirement_audit.report is not None:
        return bool(requirement_audit.report.get("ok"))
    if requirement_audit_missing:
        return False
    return None


def _derived_requirement_audit_gap(
    requirement_audit: StopPathRequirementAuditEvidence | None,
) -> bool:
    if requirement_audit is None or requirement_audit.report is None:
        return False
    return not bool(requirement_audit.report.get("ok"))


def _derived_requirement_audit_diagnostics(
    requirement_audit: StopPathRequirementAuditEvidence | None,
) -> list[dict[str, Any]]:
    if requirement_audit is None or requirement_audit.report is None:
        return []
    return [dict(item) for item in requirement_audit.report.get("diagnostics", []) if isinstance(item, Mapping)]


def _derived_requirement_audit_warnings(
    requirement_audit: StopPathRequirementAuditEvidence | None,
    *,
    requirement_audit_missing: bool,
    stop_contract: StopContract,
    stop_attempt_signature: Mapping[str, Any],
) -> list[str]:
    warnings: list[str] = []
    if requirement_audit_missing and stop_contract.requirement_audit is None:
        warnings.append(
            "No requirement_audit provided in Stop payload. Include requirement_audit to prove "
            "prompt requirement coverage with evidence."
        )
    if requirement_audit is None:
        return warnings
    if requirement_audit.report is not None:
        errors = [
            item
            for item in (
                str(value).strip()
                for value in _as_string_list(requirement_audit.report.get("errors"))
            )
            if item
        ]
        if errors:
            warnings.append("Requirement audit reported gaps: " + "; ".join(errors))
    warnings.extend(
        _derived_requirement_audit_note_warnings(
            stop_contract=stop_contract,
            stop_attempt_signature=stop_attempt_signature,
        )
    )
    return warnings


def _derived_requirement_audit_note_warnings(
    *,
    stop_contract: StopContract,
    stop_attempt_signature: Mapping[str, Any],
) -> list[str]:
    payload = stop_contract.requirement_audit
    if not isinstance(payload, Mapping):
        return []

    observed_commands = [
        command
        for command in (
            _normalize_command(value)
            for value in _as_string_list(stop_attempt_signature.get("witnessed_commands"))
        )
        if command
    ]
    items = payload.get("items") if isinstance(payload.get("items"), list) else []
    warnings: list[str] = []
    for item in items:
        if not isinstance(item, Mapping):
            continue
        item_id = str(item.get("id") or "").strip()
        if not item_id or str(item.get("status") or "").strip().lower() != "pass":
            continue
        for evidence_ref in _as_string_list(item.get("evidence")):
            derived_warning = _derived_requirement_audit_note_warning(
                item_id=item_id,
                evidence_ref=evidence_ref,
                observed_commands=observed_commands,
            )
            if derived_warning and derived_warning not in warnings:
                warnings.append(derived_warning)
    return warnings


def _derived_requirement_audit_note_warning(
    *,
    item_id: str,
    evidence_ref: str,
    observed_commands: list[str],
) -> str | None:
    reference = str(evidence_ref).strip()
    lowered = reference.lower()
    if lowered.startswith("cmd:"):
        claim = _normalize_command(reference.split(":", 1)[1].strip())
    elif _looks_like_command(reference):
        claim = _normalize_command(reference)
    else:
        return None
    if not claim:
        return None
    if observed_commands and any(
        _command_claim_matches(claim, observed) for observed in observed_commands
    ):
        return None
    return (
        f"Requirement audit note: requirement '{item_id}' evidence is uncheckable: "
        "no observed command events in session"
    )


def _derived_truth_claims_diagnostics(
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> list[dict[str, Any]]:
    if truth_claims is None or truth_claims.report is None:
        return []
    return [dict(item) for item in truth_claims.report.get("diagnostics", []) if isinstance(item, Mapping)]


def _derived_truth_claims_gap(
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> bool:
    if truth_claims is None or truth_claims.report is None:
        return False
    return not bool(truth_claims.report.get("ok"))


def _derived_truth_claims_warnings(
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> list[str]:
    if truth_claims is None or truth_claims.report is None:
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


def _derived_loop_detected(loop_similarity: float | None) -> bool:
    return bool(loop_similarity is not None and loop_similarity >= 0.85)


def _derived_loop_similarity(
    *,
    previous_stop_attempt_signature: Mapping[str, Any] | None,
    stop_attempt_signature: Mapping[str, Any],
) -> float | None:
    return stop_attempt_similarity(previous_stop_attempt_signature, stop_attempt_signature)


def _current_stop_attempt_signature(transition: StopPathTransition) -> dict[str, Any]:
    return dict(transition.next_memory.previous_stop_signature or {})


def _load_memory_state(session_meta: Mapping[str, Any]) -> MemoryState:
    memory_meta = session_meta.get("memory") if isinstance(session_meta.get("memory"), Mapping) else None
    return MemoryState(
        previous_stop_signature=_mapping_dict_or_none(None if memory_meta is None else memory_meta.get("previous_stop_signature")) or _mapping_dict_or_none(session_meta.get("stop_attempt_signature")),
        previous_objective_gap_signature=_mapping_dict_or_none(None if memory_meta is None else memory_meta.get("previous_objective_gap_signature")) or _mapping_dict_or_none(session_meta.get("objective_gap_signature")),
        objective_gap_unchanged_attempts=_safe_int(
            session_meta.get("objective_gap_unchanged_attempts", session_meta.get("unchanged_objective_gap_attempts")) if memory_meta is None else memory_meta.get("objective_gap_unchanged_attempts"),
            default=0,
        ),
    )


def _mapping_dict_or_none(value: Any) -> dict[str, Any] | None:
    return dict(value) if isinstance(value, Mapping) else None


def _serialize_memory_state(memory: MemoryState) -> dict[str, Any]:
    return {"previous_stop_signature": memory.previous_stop_signature, "previous_objective_gap_signature": memory.previous_objective_gap_signature, "objective_gap_unchanged_attempts": memory.objective_gap_unchanged_attempts}


def _derived_repair_targets(
    outcome: StopPathOutcome,
    *,
    stop_stage: str | None,
    challenge_diagnostics: list[dict[str, Any]],
    active_challenge_categories: list[str] | None = None,
) -> list[dict[str, Any]]:
    kernel_state = outcome.kernel.state
    challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(
        outcome.witness
    )
    return _build_repair_targets(
        stop_stage=stop_stage,
        structured_stop_violation=_derived_structured_stop_violation(kernel_state.hard_facts),
        strict_message_fallback_violation=_derived_strict_message_fallback_violation(
            kernel_state.hard_facts
        ),
        contract_diagnostic=_derived_contract_diagnostic(kernel_state.hard_facts),
        objective_gap_signature=kernel_state.objective_gap_signature,
        challenge_report=challenge_report,
        challenge_diagnostics=challenge_diagnostics,
        active_challenge_categories=active_challenge_categories,
        requirement_audit=requirement_audit,
        truth_claims=truth_claims,
        invariant_report=invariant_report,
    )


def _build_repair_targets(
    *,
    stop_stage: str | None,
    structured_stop_violation: bool,
    strict_message_fallback_violation: bool,
    contract_diagnostic: Mapping[str, Any] | None,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_report: StopPathChallengeEvidence | None,
    challenge_diagnostics: list[dict[str, Any]],
    active_challenge_categories: list[str] | None = None,
    requirement_audit: StopPathRequirementAuditEvidence | None,
    truth_claims: StopPathTruthClaimsEvidence | None,
    invariant_report: StopPathInvariantEvidence | None,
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
            if strict_message_fallback_violation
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
        active_challenge_categories=active_challenge_categories,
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
    challenge_report: StopPathChallengeEvidence | None,
    challenge_diagnostics: list[dict[str, Any]],
    active_challenge_categories: list[str] | None = None,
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

    active_categories = (
        list(active_challenge_categories)
        if active_challenge_categories is not None
        else _derived_challenge_result_categories(challenge_report)
    )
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
    requirement_audit: StopPathRequirementAuditEvidence | None,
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
    truth_claims: StopPathTruthClaimsEvidence | None,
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
    invariant_report: StopPathInvariantEvidence | None,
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
