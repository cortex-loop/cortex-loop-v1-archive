from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast

from cortex.challenges import ChallengeCoverage
from cortex.invariants import InvariantCaseResult, InvariantReport
from cortex.objective_gap_entries import ObjectiveGapEntry
from cortex.stop_contract import StopContract
from cortex.stop_policy import ControlAction, StopBoundaryVerdict, compute_stop_boundary_verdict
from cortex.stop_runtime import (
    CanonicalClaims,
    MemoryState,
    StopPathChallengeEvidence,
    StopPathHardFacts,
    StopPathInvariantEvidence,
    StopPathKernelBoundary,
    StopPathKernelState,
    StopPathOutcome,
    StopPathRequirementAuditEvidence,
    StopPathRunner,
    StopPathTruthClaimsEvidence,
    StopPathTransition,
    WitnessBundle,
    _build_stop_path_transition,
    _build_repair_targets,
    _serialize_invariant_report,
)


def _sample_stop_contract() -> StopContract:
    return StopContract(
        warnings=[],
        stop_source="payload.stop_fields",
        stop_fields_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        stop_key_normalization_count=1,
        challenge_coverage={"null_inputs": True},
        requirement_audit={"items": []},
        truth_claims={"modified_files": ["src/app.py"]},
        required_requirement_ids=["REQ-1"],
        failed_approach={
            "summary": "Retried same delta",
            "reason": "tests still failed",
            "files": ["src/app.py"],
        },
        stuck_declaration={
            "check": "truth_claims",
            "approaches_tried": ["pytest -q"],
            "obstacle": "delta mismatch",
        },
        structured_stop_violation=False,
        contract_diagnostic=None,
    )


def _sample_stop_outcome() -> StopPathOutcome:
    stop_attempt_signature = _sample_stop_attempt_signature()
    memory = _sample_memory_state()
    transition = _sample_stop_transition(stop_attempt_signature=stop_attempt_signature)
    objective_gap_signature = _sample_objective_gap_signature()
    action = ControlAction(
        recommend_revert=False,
        stop_stage=None,
    )
    claims = _make_claims(
        session_status="stuck",
        challenge_ok=True,
        invariant_ok=True,
        requirements_gate_gap=True,
        stuck_declared=True,
        objective_gap_signature=objective_gap_signature,
    )
    challenge_report = StopPathChallengeEvidence(
        results=[ChallengeCoverage(category="null_inputs", covered=True, evidence={})],
        diagnostics=[],
    )
    invariant_report = StopPathInvariantEvidence(
        results=[
            InvariantCaseResult(
                test_path="tests/invariants/test_example.py",
                status="pass",
                duration_ms=10,
                stdout="",
                stderr="",
            )
        ],
        diagnostics=[],
    )
    return StopPathOutcome(
        kernel=StopPathKernelBoundary(
            state=StopPathKernelState(
                hard_facts=StopPathHardFacts(
                    challenge_ok=True,
                    invariant_ok=True,
                    invariant_recommend_revert=False,
                    missing_challenge_coverage=False,
                    requirements_gate_gap=True,
                    requirement_audit_missing=False,
                    contract_gap_kind=None,
                    stuck_declared=True,
                ),
                objective_gap_signature=objective_gap_signature,
                memory=memory,
            ),
            transition=transition,
            action=action,
            claims=claims,
        ),
        witness=WitnessBundle(
            challenge_report=challenge_report,
            invariant_report=invariant_report,
            requirement_audit=StopPathRequirementAuditEvidence(
                report={
                    "ok": False,
                    "item_count": 1,
                    "diagnostics": [{"gap_description": "requirement"}],
                    "errors": ["REQ-1 missing evidence"],
                },
            ),
            truth_claims=StopPathTruthClaimsEvidence(
                report={
                    "ok": False,
                    "diagnostics": [{"gap_description": "truth"}],
                    "errors": ["src/app.py was not observed."],
                    "warnings": [],
                },
            ),
        ),
    )


def _sample_stop_attempt_signature() -> dict[str, object]:
    return {
        "challenge_shape": ["null_inputs:covered=True"],
        "witnessed_commands": ["pytest -q"],
        "file_signal": ["src/app.py"],
    }


def _sample_objective_gap_signature() -> dict[str, list[ObjectiveGapEntry]]:
    return {
        "contract": [],
        "challenges": [],
        "requirements": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="fail_declared")],
        "truth_claims": [
            ObjectiveGapEntry(
                namespace="modified_files",
                detail="src/app.py",
                gap_kind="unverified",
            )
        ],
        "invariants": [],
    }


def _copy_objective_gap_signature(
    objective_gap_signature: dict[str, list[ObjectiveGapEntry]],
) -> dict[str, list[ObjectiveGapEntry]]:
    return {
        namespace: list(entries)
        for namespace, entries in objective_gap_signature.items()
    }


def _make_claims(
    *,
    session_status: str,
    contract_gap_kind: str | None = None,
    challenge_ok: bool | None = True,
    challenge_coverage_missing: bool = False,
    invariant_ok: bool | None = True,
    requirements_gate_gap: bool = True,
    requirement_audit_missing: bool = False,
    stuck_declared: bool = True,
    objective_gap_signature: dict[str, list[ObjectiveGapEntry]] | None = None,
) -> CanonicalClaims:
    return CanonicalClaims(
        session_status=session_status,
        contract_gap_kind=contract_gap_kind,
        challenge_ok=challenge_ok,
        challenge_coverage_missing=challenge_coverage_missing,
        invariant_ok=invariant_ok,
        requirements_gate_gap=requirements_gate_gap,
        requirement_audit_missing=requirement_audit_missing,
        stuck_declared=stuck_declared,
        objective_gap_signature=_copy_objective_gap_signature(
            _sample_objective_gap_signature()
            if objective_gap_signature is None
            else objective_gap_signature
        ),
    )


def _sample_memory_state() -> MemoryState:
    return MemoryState(
        previous_stop_signature=_sample_previous_stop_attempt_signature(),
        previous_objective_gap_signature={},
        objective_gap_unchanged_attempts=0,
    )


def _sample_stop_transition(
    *,
    stop_attempt_signature: dict[str, object] | None = None,
) -> StopPathTransition:
    return StopPathTransition(
        objective_gap_state=None,
        next_memory=MemoryState(
            previous_stop_signature=(
                _sample_stop_attempt_signature()
                if stop_attempt_signature is None
                else dict(stop_attempt_signature)
            ),
            previous_objective_gap_signature={},
            objective_gap_unchanged_attempts=0,
        ),
    )


def _kernel_state(outcome: StopPathOutcome) -> StopPathKernelState:
    return outcome.kernel.state


def _memory(outcome: StopPathOutcome) -> MemoryState:
    return outcome.kernel.state.memory


def _transition(outcome: StopPathOutcome) -> StopPathTransition:
    return outcome.kernel.transition


def _next_memory(transition: StopPathTransition) -> MemoryState:
    return transition.next_memory


def _current_stop_attempt_signature(outcome: StopPathOutcome) -> dict[str, object] | None:
    return outcome.kernel.transition.next_memory.previous_stop_signature


def _claims(outcome: StopPathOutcome) -> CanonicalClaims:
    return outcome.kernel.claims


def _action(outcome: StopPathOutcome) -> ControlAction:
    return outcome.kernel.action


def _evidence(outcome: StopPathOutcome) -> WitnessBundle | None:
    return outcome.witness


def _hard_facts(outcome: StopPathOutcome) -> StopPathHardFacts:
    return outcome.kernel.state.hard_facts


def _with_evidence(outcome: StopPathOutcome, **changes: Any) -> StopPathOutcome:
    witness = outcome.witness or WitnessBundle(
        challenge_report=None,
        invariant_report=None,
        requirement_audit=None,
        truth_claims=None,
    )
    return replace(outcome, witness=replace(witness, **changes))


def _with_kernel_state(outcome: StopPathOutcome, **changes: Any) -> StopPathOutcome:
    return replace(outcome, kernel=replace(outcome.kernel, state=replace(outcome.kernel.state, **changes)))


def _with_memory(outcome: StopPathOutcome, **changes: Any) -> StopPathOutcome:
    return _with_kernel_state(outcome, memory=replace(outcome.kernel.state.memory, **changes))


def _with_hard_facts(outcome: StopPathOutcome, **changes: Any) -> StopPathOutcome:
    return _with_kernel_state(outcome, hard_facts=replace(outcome.kernel.state.hard_facts, **changes))


def _boundary_verdict(outcome: StopPathOutcome) -> StopBoundaryVerdict:
    return compute_stop_boundary_verdict(hard_facts=_hard_facts(outcome))


def _with_claims(outcome: StopPathOutcome, **changes: Any) -> StopPathOutcome:
    return replace(outcome, kernel=replace(outcome.kernel, claims=replace(outcome.kernel.claims, **changes)))


def _with_action(outcome: StopPathOutcome, **changes: Any) -> StopPathOutcome:
    return replace(outcome, kernel=replace(outcome.kernel, action=replace(outcome.kernel.action, **changes)))


def _with_current_stop_attempt_signature(outcome: StopPathOutcome, *, stop_attempt_signature: dict[str, object] | None) -> StopPathOutcome:
    transition = outcome.kernel.transition
    next_memory = replace(transition.next_memory, previous_stop_signature=stop_attempt_signature)
    return replace(outcome, kernel=replace(outcome.kernel, transition=replace(transition, next_memory=next_memory)))


def _with_transition(transition: StopPathTransition, **changes: Any) -> StopPathTransition:
    if "objective_gap_unchanged_attempts" in changes:
        next_memory = replace(
            transition.next_memory,
            objective_gap_unchanged_attempts=changes.pop("objective_gap_unchanged_attempts"),
        )
        transition = replace(transition, next_memory=next_memory)
    return replace(transition, **changes)


def _response_claim_surface(response: dict[str, Any]) -> dict[str, Any]:
    return {
        "session_status": response["session_status"],
        "enforcement_pass": response["enforcement_pass"],
        "feedback_mode": response["feedback_mode"],
        "terminate_session": response["terminate_session"],
        "stop_stage": response["stop_stage"],
        "objective_gap_state": response["objective_gap_state"],
        "objective_gap_reason": response["objective_gap_reason"],
        "recommend_revert": response["recommend_revert"],
        "proceed": response["proceed"],
    }


def _metadata_claim_surface(metadata: dict[str, Any]) -> dict[str, Any]:
    return {
        "enforcement_pass": metadata["enforcement_pass"],
        "feedback_mode": metadata["feedback_mode"],
        "terminate_session": metadata["terminate_session"],
        "stop_stage": metadata["stop_stage"],
        "objective_gap_state": metadata["objective_gap_state"],
        "objective_gap_reason": metadata["objective_gap_reason"],
    }


def _response_public_claim_surface(response: dict[str, Any]) -> dict[str, Any]:
    return {
        "challenge_coverage_missing": response["challenge_coverage_missing"],
        "requirement_audit_missing": response["requirement_audit_missing"],
        "requirements_gate_gap": response["requirements_gate_gap"],
        "stuck_declared": response["stuck_declared"],
        "structured_stop_violation": response["structured_stop_violation"],
        "contract_diagnostic": response["contract_diagnostic"],
        "objective_gap_signature": response["objective_gap_signature"],
    }


def _metadata_public_claim_surface(metadata: dict[str, Any]) -> dict[str, Any]:
    return {
        "challenge_ok": metadata["challenge_ok"],
        "challenge_coverage_missing": metadata["challenge_coverage_missing"],
        "invariant_ok": metadata["invariant_ok"],
        "requirement_audit_missing": metadata["requirement_audit_missing"],
        "requirements_gate_gap": metadata["requirements_gate_gap"],
        "stuck_declared": metadata["stuck_declared"],
        "structured_stop_violation": metadata["structured_stop_violation"],
        "strict_message_fallback_violation": metadata["strict_message_fallback_violation"],
        "contract_diagnostic": metadata["contract_diagnostic"],
        "objective_gap_signature": metadata["objective_gap_signature"],
    }


def _projection_conservativity_outcomes() -> tuple[StopPathOutcome, StopPathOutcome]:
    base = _with_hard_facts(_sample_stop_outcome(), stuck_declared=False)
    base = _with_claims(base, session_status="failed_requirements", stuck_declared=False)
    base = _with_action(base, recommend_revert=True)
    base = replace(
        base,
        kernel=replace(
            base.kernel,
            transition=_with_transition(
                _transition(base),
                objective_gap_state="stagnant",
                objective_gap_unchanged_attempts=2,
            ),
        ),
    )
    shifted = _with_evidence(
        base,
        challenge_report=StopPathChallengeEvidence(
            results=[
                ChallengeCoverage(
                    category="null_inputs",
                    covered=True,
                    evidence={"files": ["tests/test_alt_null_inputs.py"]},
                )
            ],
            diagnostics=[
                {
                    "gap_description": "Challenge evidence was re-recorded from a different witness surface.",
                    "gap_entries": [],
                }
            ],
        ),
        requirement_audit=StopPathRequirementAuditEvidence(
            report={
                "ok": False,
                "item_count": 1,
                "diagnostics": [{"gap_description": "requirement witness shifted"}],
                "errors": ["requirement witness changed but the unresolved requirement stayed the same"],
                "gap_entries": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="fail_declared")],
                "missing_required_ids": [],
            },
        ),
        truth_claims=StopPathTruthClaimsEvidence(
            report={
                "ok": False,
                "modified_files_claimed": ["src/app.py"],
                "modified_files_verified": [],
                "modified_files_unverified": ["src/app.py"],
                "modified_files_uncheckable": [],
                "tests_ran_claimed": [],
                "tests_ran_verified": [],
                "tests_ran_unverified": [],
                "tests_ran_uncheckable": [],
                "gap_entries": [
                    ObjectiveGapEntry(
                        namespace="modified_files",
                        detail="src/app.py",
                        gap_kind="unverified",
                    )
                ],
                "diagnostics": [{"gap_description": "truth witness shifted"}],
                "errors": ["truth witness changed but the unresolved claim stayed the same"],
                "warnings": ["Truth witness was rebuilt from another report surface."],
            }
        ),
        invariant_report=StopPathInvariantEvidence(
            results=[
                InvariantCaseResult(
                    test_path="tests/invariants/test_projection_alt.py",
                    status="pass",
                    duration_ms=12,
                    stdout="alternate invariant witness",
                    stderr="",
                )
            ],
            diagnostics=[],
        ),
    )
    return base, shifted


def _optional_evidence_conservativity_outcomes() -> tuple[StopPathOutcome, StopPathOutcome]:
    present, _shifted = _projection_conservativity_outcomes()
    omitted = _with_evidence(
        present,
        requirement_audit=None,
        truth_claims=None,
    )
    return present, omitted


def _empty_witness_bundle_outcomes() -> tuple[StopPathOutcome, StopPathOutcome]:
    explicit_empty = _with_evidence(
        _sample_stop_outcome(),
        challenge_report=None,
        invariant_report=None,
        requirement_audit=None,
        truth_claims=None,
    )
    return explicit_empty, replace(explicit_empty, witness=None)


def _sample_stop_claims(
    *,
    outcome: StopPathOutcome | None = None,
    transition: StopPathTransition | None = None,
) -> CanonicalClaims:
    return StopPathRunner.canonical_claims(
        outcome=_sample_stop_outcome() if outcome is None else outcome,
        transition=_sample_stop_transition() if transition is None else transition,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
    )


def _sample_control_action(
    *,
    outcome: StopPathOutcome | None = None,
    transition: StopPathTransition | None = None,
) -> ControlAction:
    return StopPathRunner.canonical_control_action(
        outcome=_sample_stop_outcome() if outcome is None else outcome,
        transition=_sample_stop_transition() if transition is None else transition,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
    )


def _sample_previous_stop_attempt_signature() -> dict[str, object]:
    return {
        "challenge_shape": ["null_inputs:covered=True"],
        "witnessed_commands": ["pytest -q"],
        "file_signal": ["src/app.py"],
    }


def _alternate_previous_stop_attempt_signature() -> dict[str, object]:
    return {
        "challenge_shape": ["other:covered=False"],
        "witnessed_commands": ["python -m pytest"],
        "file_signal": ["src/other.py"],
    }


def _empty_objective_gap_signature() -> dict[str, list[ObjectiveGapEntry]]:
    return {
        "contract": [],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }


def _empty_serialized_objective_gap_signature() -> dict[str, list[str]]:
    return {
        "contract": [],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }


def _memory_theorem_cases() -> tuple[dict[str, Any], ...]:
    return (
        {
            "name": "reduced",
            "hard_fact_changes": {"requirements_gate_gap": True, "stuck_declared": False},
            "session_status": "failed_requirements",
            "previous_signature": {
                "contract": [],
                "challenges": [],
                "requirements": ["REQ-1:missing", "REQ-2:missing"],
                "truth_claims": [],
                "invariants": [],
            },
            "current_signature": {
                "contract": [],
                "challenges": [],
                "requirements": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
                "truth_claims": [],
                "invariants": [],
            },
            "previous_attempts": 2,
            "expected_state": "reduced",
            "expected_attempts": 1,
            "expected_recommend_revert": True,
            "expected_stop_stage": "repair",
            "expected_feedback_mode": "normal",
            "expected_terminate_session": False,
        },
        {
            "name": "expanded",
            "hard_fact_changes": {"requirements_gate_gap": True, "stuck_declared": False},
            "session_status": "failed_requirements",
            "previous_signature": {
                "contract": [],
                "challenges": [],
                "requirements": ["REQ-1:missing"],
                "truth_claims": [],
                "invariants": [],
            },
            "current_signature": {
                "contract": [],
                "challenges": [],
                "requirements": [
                    ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing"),
                    ObjectiveGapEntry(namespace="REQ-2", gap_kind="missing"),
                ],
                "truth_claims": [],
                "invariants": [],
            },
            "previous_attempts": 2,
            "expected_state": "expanded",
            "expected_attempts": 1,
            "expected_recommend_revert": True,
            "expected_stop_stage": "repair",
            "expected_feedback_mode": "normal",
            "expected_terminate_session": False,
        },
        {
            "name": "substituted",
            "hard_fact_changes": {"requirements_gate_gap": True, "stuck_declared": False},
            "session_status": "failed_requirements",
            "previous_signature": {
                "contract": [],
                "challenges": [],
                "requirements": ["REQ-1:missing"],
                "truth_claims": [],
                "invariants": [],
            },
            "current_signature": {
                "contract": [],
                "challenges": [],
                "requirements": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="fail_declared")],
                "truth_claims": [],
                "invariants": [],
            },
            "previous_attempts": 2,
            "expected_state": "substituted",
            "expected_attempts": 1,
            "expected_recommend_revert": True,
            "expected_stop_stage": "repair",
            "expected_feedback_mode": "normal",
            "expected_terminate_session": False,
        },
        {
            "name": "stagnant",
            "hard_fact_changes": {"requirements_gate_gap": True, "stuck_declared": False},
            "session_status": "failed_requirements",
            "previous_signature": {
                "contract": [],
                "challenges": [],
                "requirements": ["REQ-1:missing"],
                "truth_claims": [],
                "invariants": [],
            },
            "current_signature": {
                "contract": [],
                "challenges": [],
                "requirements": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
                "truth_claims": [],
                "invariants": [],
            },
            "previous_attempts": 1,
            "expected_state": "stagnant",
            "expected_attempts": 2,
            "expected_recommend_revert": True,
            "expected_stop_stage": "reorient",
            "expected_feedback_mode": "reconsider_approach",
            "expected_terminate_session": False,
        },
        {
            "name": "terminal_identical_gap",
            "hard_fact_changes": {"requirements_gate_gap": True, "stuck_declared": False},
            "session_status": "failed_requirements",
            "previous_signature": {
                "contract": [],
                "challenges": [],
                "requirements": ["REQ-1:missing"],
                "truth_claims": [],
                "invariants": [],
            },
            "current_signature": {
                "contract": [],
                "challenges": [],
                "requirements": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
                "truth_claims": [],
                "invariants": [],
            },
            "previous_attempts": 2,
            "expected_state": "terminal_identical_gap",
            "expected_attempts": 3,
            "expected_recommend_revert": True,
            "expected_stop_stage": "halt",
            "expected_feedback_mode": "reconsider_approach",
            "expected_terminate_session": True,
        },
        {
            "name": "completed_reset",
            "hard_fact_changes": {"requirements_gate_gap": False, "stuck_declared": False},
            "session_status": "completed",
            "previous_signature": {
                "contract": [],
                "challenges": [],
                "requirements": ["REQ-1:missing"],
                "truth_claims": [],
                "invariants": [],
            },
            "current_signature": _empty_objective_gap_signature(),
            "previous_attempts": 2,
            "expected_state": None,
            "expected_attempts": 0,
            "expected_recommend_revert": False,
            "expected_stop_stage": None,
            "expected_feedback_mode": "normal",
            "expected_terminate_session": False,
        },
        {
            "name": "stuck_reset",
            "hard_fact_changes": {"requirements_gate_gap": True, "stuck_declared": True},
            "session_status": "stuck",
            "previous_signature": {
                "contract": [],
                "challenges": [],
                "requirements": ["REQ-1:missing"],
                "truth_claims": [],
                "invariants": [],
            },
            "current_signature": {
                "contract": [],
                "challenges": [],
                "requirements": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
                "truth_claims": [],
                "invariants": [],
            },
            "previous_attempts": 2,
            "expected_state": None,
            "expected_attempts": 0,
            "expected_recommend_revert": False,
            "expected_stop_stage": None,
            "expected_feedback_mode": "stuck",
            "expected_terminate_session": False,
        },
    )


def _memory_theorem_outcome(
    *,
    hard_fact_changes: dict[str, Any],
    previous_signature: dict[str, list[str]],
    current_signature: dict[str, list[ObjectiveGapEntry]],
    previous_attempts: int,
    previous_stop_signature: dict[str, object] | None = None,
    stop_attempt_signature: dict[str, object] | None = None,
) -> StopPathOutcome:
    hard_facts = {
        "challenge_ok": True,
        "invariant_ok": True,
        "invariant_recommend_revert": False,
        "missing_challenge_coverage": False,
        "requirements_gate_gap": False,
        "requirement_audit_missing": False,
        "contract_gap_kind": None,
        "stuck_declared": False,
    }
    hard_facts.update(hard_fact_changes)
    outcome = _with_hard_facts(
        _sample_stop_outcome(),
        **hard_facts,
    )
    outcome = _with_kernel_state(
        outcome,
        objective_gap_signature=_copy_objective_gap_signature(current_signature),
        memory=MemoryState(
            previous_stop_signature=dict(
                _sample_previous_stop_attempt_signature()
                if previous_stop_signature is None
                else previous_stop_signature
            ),
            previous_objective_gap_signature={
                namespace: list(entries)
                for namespace, entries in previous_signature.items()
            },
            objective_gap_unchanged_attempts=previous_attempts,
        ),
    )
    return _with_current_stop_attempt_signature(
        outcome,
        stop_attempt_signature=dict(
            _sample_stop_attempt_signature()
            if stop_attempt_signature is None
            else stop_attempt_signature
        ),
    )


def _memory_theorem_transition(outcome: StopPathOutcome, *, session_status: str) -> StopPathTransition:
    return _build_stop_path_transition(
        memory=_memory(outcome),
        current_objective_gap_signature=_kernel_state(outcome).objective_gap_signature,
        session_status=session_status,
        stuck_declared=_hard_facts(outcome).stuck_declared,
        stop_attempt_signature=_current_stop_attempt_signature(outcome) or {},
    )


def _strict_claims_and_action(
    outcome: StopPathOutcome,
    transition: StopPathTransition,
) -> tuple[CanonicalClaims, ControlAction]:
    return (
        StopPathRunner.canonical_claims(
            outcome=outcome,
            transition=transition,
            mode="strict",
            fail_on_missing_challenge_coverage=True,
            fail_on_requirement_audit_gap=True,
            require_requirement_audit=True,
        ),
        StopPathRunner.canonical_control_action(
            outcome=outcome,
            transition=transition,
            mode="strict",
            fail_on_missing_challenge_coverage=True,
            fail_on_requirement_audit_gap=True,
            require_requirement_audit=True,
        ),
    )


def _with_unbounded_transition_control_noise(outcome: StopPathOutcome) -> StopPathOutcome:
    shifted = _with_evidence(
        outcome,
        challenge_report=StopPathChallengeEvidence(
            results=[ChallengeCoverage(category="alt_boundary", covered=False, evidence={"files": ["tests/test_alt.py"]})],
            diagnostics=[{"gap_description": "alternate challenge witness"}],
        ),
        requirement_audit=StopPathRequirementAuditEvidence(
            report={
                "ok": False,
                "errors": ["alternate requirement witness"],
                "missing_required_ids": ["REQ-9"],
                "item_count": 0,
                "pass_count": 0,
                "fail_count": 0,
                "diagnostics": [{"gap_description": "alternate requirement witness"}],
            },
        ),
        truth_claims=StopPathTruthClaimsEvidence(
            report={
                "ok": False,
                "modified_files_claimed": ["src/alt.py"],
                "modified_files_verified": [],
                "modified_files_unverified": ["src/alt.py"],
                "modified_files_uncheckable": [],
                "tests_ran_claimed": [],
                "tests_ran_verified": [],
                "tests_ran_unverified": [],
                "tests_ran_uncheckable": [],
                "diagnostics": [{"gap_description": "alternate truth witness"}],
                "errors": ["alternate truth witness"],
                "warnings": ["alternate truth warning"],
            },
        ),
        invariant_report=StopPathInvariantEvidence(
            results=[],
            diagnostics=[{"gap_description": "alternate invariant witness"}],
        ),
    )
    shifted = _with_claims(
        shifted,
        session_status="completed",
        challenge_ok=None,
        invariant_ok=None,
        requirements_gate_gap=False,
        requirement_audit_missing=False,
        stuck_declared=False,
        objective_gap_signature=_empty_objective_gap_signature(),
    )
    shifted = _with_action(
        shifted,
        recommend_revert=True,
        stop_stage="halt",
    )
    return replace(
        shifted,
        kernel=replace(
            shifted.kernel,
            transition=_with_transition(
                _transition(shifted),
                objective_gap_state="expanded",
                objective_gap_unchanged_attempts=7,
            ),
        ),
    )


def _assert_failed_run_keeps_canonical_deficits(
    outcome: StopPathOutcome,
    *,
    expected_status: str,
    expected_namespace: str,
    expected_entries: list[ObjectiveGapEntry],
) -> None:
    assert _claims(outcome).session_status == expected_status
    actual_entries = _kernel_state(outcome).objective_gap_signature[expected_namespace]
    for entry in expected_entries:
        assert entry in actual_entries
    assert any(_kernel_state(outcome).objective_gap_signature.values())
    assert all(entry.encode() != "unknown_stop_failure" for entry in _kernel_state(outcome).objective_gap_signature["contract"])


def test_canonical_claims_embody_explicit_stop_claim_surface() -> None:
    outcome = _with_hard_facts(_sample_stop_outcome(), stuck_declared=False)
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="stagnant",
        objective_gap_unchanged_attempts=2,
    )

    claims = _sample_stop_claims(outcome=outcome, transition=transition)
    action = _sample_control_action(outcome=outcome, transition=transition)

    assert not hasattr(outcome, "session_status")
    assert not hasattr(outcome, "stop_stage")
    assert not hasattr(claims, "objective_gap_state")
    assert not hasattr(claims, "objective_gap_unchanged_attempts")
    assert not hasattr(claims, "objective_gap_reason")
    assert not hasattr(claims, "feedback_mode")
    assert not hasattr(claims, "terminate_session")
    assert not hasattr(claims, "proceed")
    assert not hasattr(claims, "enforcement_pass")
    assert not hasattr(claims, "recommend_revert")
    assert not hasattr(claims, "stop_stage")
    assert claims == _make_claims(
        session_status="failed_requirements",
        challenge_ok=True,
        invariant_ok=True,
        requirements_gate_gap=True,
        stuck_declared=False,
        objective_gap_signature=_kernel_state(outcome).objective_gap_signature,
    )
    assert action == ControlAction(recommend_revert=True, stop_stage="reorient")


def test_canonical_claims_ignore_evidence_when_hard_facts_and_deficit_match() -> None:
    outcome = _with_hard_facts(
        _sample_stop_outcome(),
        challenge_ok=False,
        invariant_ok=True,
        invariant_recommend_revert=False,
        missing_challenge_coverage=False,
        requirements_gate_gap=False,
        requirement_audit_missing=False,
        contract_gap_kind=None,
        stuck_declared=False,
    )
    outcome = _with_kernel_state(
        outcome,
        objective_gap_signature={
            "contract": [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")],
            "challenges": [],
            "requirements": [],
            "truth_claims": [],
            "invariants": [],
        },
    )
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="stagnant",
        objective_gap_unchanged_attempts=2,
    )
    alternate_outcome = _with_evidence(
        outcome,
        challenge_report=StopPathChallengeEvidence(
            results=[ChallengeCoverage(category="null_inputs", covered=False, evidence={})],
            diagnostics=[{"gap_description": "different challenge evidence"}],
        ),
        requirement_audit=StopPathRequirementAuditEvidence(
            report={
                "ok": False,
                "errors": ["different requirement evidence"],
                "gap_entries": [ObjectiveGapEntry(namespace="REQ-9", gap_kind="missing")],
                "missing_required_ids": ["REQ-9"],
                "item_count": 0,
                "pass_count": 0,
                "fail_count": 0,
                "diagnostics": [{"gap_description": "different requirement evidence"}],
            },
        ),
        truth_claims=StopPathTruthClaimsEvidence(
            report={
                "ok": False,
                "modified_files_claimed": ["src/alt.py"],
                "modified_files_verified": [],
                "modified_files_unverified": ["src/alt.py"],
                "modified_files_uncheckable": [],
                "tests_ran_claimed": [],
                "tests_ran_verified": [],
                "tests_ran_unverified": [],
                "tests_ran_uncheckable": [],
                "gap_entries": [
                    ObjectiveGapEntry(
                        namespace="modified_files",
                        detail="src/alt.py",
                        gap_kind="unverified",
                    )
                ],
                "diagnostics": [{"gap_description": "different truth evidence"}],
                "errors": ["different truth evidence"],
                "warnings": [],
            },
        ),
        invariant_report=StopPathInvariantEvidence(
            results=[],
            diagnostics=[{"gap_description": "different invariant evidence"}],
        ),
    )

    claims = _sample_stop_claims(outcome=outcome, transition=transition)
    alternate_claims = _sample_stop_claims(outcome=alternate_outcome, transition=transition)

    assert claims == alternate_claims == _make_claims(
        session_status="failed_challenges",
        challenge_ok=False,
        invariant_ok=True,
        requirements_gate_gap=False,
        stuck_declared=False,
        objective_gap_signature=_kernel_state(outcome).objective_gap_signature,
    )


def test_canonical_claims_store_explicit_objective_gap_signature() -> None:
    outcome = _with_hard_facts(
        _sample_stop_outcome(),
        challenge_ok=False,
        invariant_ok=True,
        invariant_recommend_revert=False,
        missing_challenge_coverage=False,
        requirements_gate_gap=False,
        requirement_audit_missing=False,
        contract_gap_kind=None,
        stuck_declared=False,
    )
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="stagnant",
        objective_gap_unchanged_attempts=2,
    )
    alternate_outcome = _with_kernel_state(
        outcome,
        objective_gap_signature={
            "contract": [],
            "challenges": [ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered")],
            "requirements": [ObjectiveGapEntry(namespace="REQ-9", gap_kind="missing")],
            "truth_claims": [
                ObjectiveGapEntry(
                    namespace="modified_files",
                    detail="src/alt.py",
                    gap_kind="unverified",
                )
            ],
            "invariants": [ObjectiveGapEntry(namespace="tests/invariants/test_alt.py", gap_kind="failed")],
        },
    )

    claims = _sample_stop_claims(outcome=outcome, transition=transition)
    alternate_claims = _sample_stop_claims(outcome=alternate_outcome, transition=transition)

    assert claims.session_status == alternate_claims.session_status == "failed_challenges"
    assert claims.objective_gap_signature == _kernel_state(outcome).objective_gap_signature
    assert alternate_claims.objective_gap_signature == _kernel_state(alternate_outcome).objective_gap_signature
    assert claims != alternate_claims


def test_final_verdict_reads_only_hard_facts_and_transition() -> None:
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="terminal_identical_gap",
        objective_gap_unchanged_attempts=3,
    )

    verdict = StopPathRunner.final_verdict(
        hard_facts=StopPathHardFacts(
            challenge_ok=True,
            invariant_ok=True,
            invariant_recommend_revert=False,
            missing_challenge_coverage=False,
            requirements_gate_gap=False,
            requirement_audit_missing=False,
            contract_gap_kind="missing_structured_stop_fields",
            stuck_declared=False,
        ),
        transition=transition,
        mode="advisory",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
    )

    assert verdict.session_status == "failed_stop_contract"
    assert verdict.stop_stage == "halt"
    assert verdict.recommend_revert is False


def test_run_separates_boundary_verdict_from_control_projection(monkeypatch) -> None:
    call_order: list[str] = []
    boundary_verdict = StopBoundaryVerdict(session_status="completed")
    projected_action = ControlAction(
        recommend_revert=False,
        stop_stage=None,
    )

    def fake_boundary_verdict(**kwargs: Any) -> StopBoundaryVerdict:
        call_order.append("boundary")
        assert kwargs["hard_facts"].challenge_ok is None
        assert kwargs["hard_facts"].invariant_ok is None
        assert "mode" not in kwargs
        assert "fail_on_missing_challenge_coverage" not in kwargs
        return boundary_verdict

    def fake_control_posture(**kwargs: Any) -> ControlAction:
        call_order.append("control")
        assert kwargs["boundary_verdict"] is boundary_verdict
        assert kwargs["reconsider_required"] is False
        assert kwargs["terminate_session"] is False
        return projected_action

    monkeypatch.setattr("cortex.stop_runtime.compute_stop_boundary_verdict", fake_boundary_verdict)
    monkeypatch.setattr("cortex.stop_runtime.compute_stop_control_posture", fake_control_posture)

    runner = StopPathRunner(
        root=Path("."),
        store=cast(Any, object()),
        genome=cast(
            Any,
            SimpleNamespace(
                hooks=SimpleNamespace(
                    mode="strict",
                    fail_on_missing_challenge_coverage=False,
                    fail_on_requirement_audit_gap=False,
                    require_requirement_audit=False,
                    require_evidence_for_passed_requirement=True,
                ),
                challenges=SimpleNamespace(require_coverage=False),
                invariants=SimpleNamespace(run_on_stop=False),
            ),
        ),
        challenges=cast(Any, SimpleNamespace()),
        invariants=cast(Any, SimpleNamespace()),
        graveyard=cast(Any, SimpleNamespace(record_failure=lambda **_: None)),
        session_metadata_loader=lambda _store, _session_id: {},
        session_git_snapshotter=lambda _root: {"available": True},
        session_changed_files_since_baseline_fn=lambda **_: ([], None),
        session_required_requirement_ids_loader=lambda _store, _session_id: [],
        session_witness_context_loader=lambda _store, _session_id: {"commands": [], "tools": []},
    )

    outcome = runner.run(
        session_id="session-1",
        payload={},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims=None,
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert call_order == ["boundary", "control"]
    assert _claims(outcome) == _make_claims(
        session_status="completed",
        challenge_ok=None,
        invariant_ok=None,
        requirements_gate_gap=False,
        stuck_declared=False,
        objective_gap_signature={
            "contract": [],
            "challenges": [],
            "requirements": [],
            "truth_claims": [],
            "invariants": [],
        },
    )
    assert _action(outcome) == projected_action


def test_response_warnings_reads_explicit_canonical_claims_without_local_rederivation() -> None:
    outcome = _with_memory(_sample_stop_outcome(), previous_stop_signature=None)
    claims = _make_claims(
        session_status="failed_requirements",
    )
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="stagnant",
        objective_gap_unchanged_attempts=2,
    )

    warnings = StopPathRunner.response_warnings(
        outcome=outcome,
        transition=transition,
        stop_contract=_sample_stop_contract(),
        mode="advisory",
        allow_message_stop_fallback=False,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        claims=claims,
    )

    assert warnings == [
        "Requirement audit reported gaps: REQ-1 missing evidence",
        "Truth claims reported gaps: src/app.py was not observed.",
        "Unresolved objective gap is identical across failed stops; local activity is not reducing the real gap.",
    ]


def test_boundary_verdict_ignores_non_h_surfaces_on_stabilized_boundary() -> None:
    base = _with_hard_facts(
        _sample_stop_outcome(),
        challenge_ok=False,
        invariant_ok=True,
        invariant_recommend_revert=False,
        missing_challenge_coverage=False,
        requirements_gate_gap=False,
        requirement_audit_missing=False,
        contract_gap_kind=None,
        stuck_declared=False,
        requirements_boundary_failure=False,
        challenge_boundary_status="failed_challenges",
    )
    shifted = _with_evidence(
        base,
        challenge_report=StopPathChallengeEvidence(
            results=[ChallengeCoverage(category="boundary_values", covered=False, evidence={"files": ["tests/test_alt.py"]})],
            diagnostics=[{"gap_description": "alternate witness"}],
        ),
        requirement_audit=StopPathRequirementAuditEvidence(
            report={
                "ok": False,
                "errors": ["alternate requirement witness"],
                "gap_entries": [ObjectiveGapEntry(namespace="REQ-9", gap_kind="missing")],
                "missing_required_ids": ["REQ-9"],
                "item_count": 0,
                "pass_count": 0,
                "fail_count": 0,
                "diagnostics": [{"gap_description": "alternate requirement witness"}],
            },
        ),
        truth_claims=StopPathTruthClaimsEvidence(
            report={
                "ok": False,
                "modified_files_claimed": ["src/alt.py"],
                "modified_files_verified": [],
                "modified_files_unverified": ["src/alt.py"],
                "modified_files_uncheckable": [],
                "tests_ran_claimed": [],
                "tests_ran_verified": [],
                "tests_ran_unverified": [],
                "tests_ran_uncheckable": [],
                "gap_entries": [
                    ObjectiveGapEntry(
                        namespace="modified_files",
                        detail="src/alt.py",
                        gap_kind="unverified",
                    )
                ],
                "diagnostics": [{"gap_description": "alternate truth witness"}],
                "errors": ["alternate truth witness"],
                "warnings": [],
            },
        ),
        invariant_report=StopPathInvariantEvidence(
            results=[],
            diagnostics=[{"gap_description": "alternate invariant witness"}],
        ),
    )
    shifted = _with_kernel_state(
        shifted,
        objective_gap_signature={
            "contract": [],
            "challenges": [ObjectiveGapEntry(namespace="boundary_values", gap_kind="uncovered")],
            "requirements": [ObjectiveGapEntry(namespace="REQ-9", gap_kind="missing")],
            "truth_claims": [
                ObjectiveGapEntry(
                    namespace="modified_files",
                    detail="src/alt.py",
                    gap_kind="unverified",
                )
            ],
            "invariants": [ObjectiveGapEntry(namespace="tests/invariants/test_alt.py", gap_kind="failed")],
        },
    )
    shifted = _with_memory(
        shifted,
        previous_stop_signature={"challenge_shape": ["alt:covered=False"]},
        previous_objective_gap_signature={"requirements": ["REQ-9:missing"]},
        objective_gap_unchanged_attempts=3,
    )
    shifted = replace(
        shifted,
        kernel=replace(
            shifted.kernel,
            transition=_with_transition(
                _transition(shifted),
                objective_gap_state="terminal_identical_gap",
                objective_gap_unchanged_attempts=3,
            ),
            action=ControlAction(recommend_revert=True, stop_stage="halt"),
        ),
    )

    assert _hard_facts(base) == _hard_facts(shifted)
    assert _boundary_verdict(base) == _boundary_verdict(shifted) == StopBoundaryVerdict(
        session_status="failed_challenges"
    )


def test_run_stores_boundary_complete_hard_facts_for_advisory_requirement_gap(kernel) -> None:
    kernel.ctx.genome.hooks.mode = "advisory"
    kernel.ctx.genome.hooks.fail_on_requirement_audit_gap = True
    kernel.on_session_start(
        {"session_id": "sess-stop-boundary-h-facts", "objective": "Check advisory boundary hard facts"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-boundary-h-facts",
        payload={"run_invariants": False},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage={
                "null_inputs": True,
                "boundary_values": True,
                "error_handling": True,
                "graveyard_regression": True,
            },
            requirement_audit={
                "items": [{"id": "REQ-1", "status": "pass", "evidence": []}],
                "completeness_verdict": "pass",
            },
            truth_claims=None,
            stuck_declaration=None,
        ),
    )

    assert _hard_facts(outcome).requirements_gate_gap is True
    assert _hard_facts(outcome).requirements_boundary_failure is False
    assert _claims(outcome).session_status == "completed"
    assert _boundary_verdict(outcome) == StopBoundaryVerdict(session_status="completed")


def test_close_session_metadata_preserves_stop_runtime_context() -> None:
    outcome = _sample_stop_outcome()
    assert _evidence(outcome).challenge_report is not None
    _evidence(outcome).challenge_report.diagnostics = [
        {
            "gap_description": "challenge",
            "gap_entries": [ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered")],
        }
    ]
    stop_contract = _sample_stop_contract()
    metadata = StopPathRunner.close_session_metadata(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot={"available": True, "changed_files": ["src/baseline.py"], "error": None},
        executive_signature="sig-1",
        executive_record={"id": 7},
    )

    assert not hasattr(outcome, "enforcement_pass")
    assert not hasattr(outcome, "feedback_mode")
    assert not hasattr(outcome, "loop_detected")
    assert not hasattr(outcome, "terminate_session")
    assert not hasattr(outcome, "objective_gap_reason")
    assert not hasattr(outcome, "repair_targets")
    assert not hasattr(outcome, "git_snapshot")
    assert not hasattr(outcome, "required_requirement_ids")
    assert not hasattr(outcome, "required_requirement_ids_source")
    assert not hasattr(outcome, "stuck_declaration")
    assert not hasattr(outcome, "contract_diagnostic")
    assert not hasattr(outcome, "strict_message_fallback_violation")
    assert not hasattr(outcome, "structured_stop_violation")
    assert not hasattr(outcome, "stop_stage")
    assert not hasattr(outcome, "missing_challenge_coverage")
    assert not hasattr(outcome, "loop_similarity")
    assert not hasattr(outcome, "warnings")
    assert _evidence(outcome).challenge_report.diagnostics[0]["gap_entries"] == [
        ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered")
    ]
    assert metadata["hook"] == "Stop"
    assert metadata["enforcement_pass"] is False
    assert metadata["challenge_diagnostics"] == [
        {
            "gap_description": "challenge",
            "gap_entries": ["null_inputs:uncovered"],
        }
    ]
    assert metadata["requirement_audit_gap"] is True
    assert metadata["truth_claims_gap"] is True
    assert metadata["requirements_gate_gap"] is True
    assert metadata["requirement_audit_diagnostics"] == [{"gap_description": "requirement"}]
    assert metadata["truth_claims_diagnostics"] == [{"gap_description": "truth"}]
    assert metadata["required_requirement_ids"] == ["REQ-1"]
    assert metadata["required_requirement_ids_source"] == "session"
    assert metadata["git_snapshot"] == {
        "available": True,
        "changed_files": ["src/baseline.py"],
        "error": None,
    }
    assert metadata["stuck_declared"] is True
    assert metadata["stuck_declaration"] == stop_contract.stuck_declaration
    assert metadata["contract_diagnostic"] is None
    assert metadata["strict_message_fallback_violation"] is False
    assert metadata["structured_stop_violation"] is False
    assert metadata["feedback_mode"] == "stuck"
    assert metadata["terminate_session"] is False
    assert metadata["stop_stage"] is None
    assert metadata["loop_detected"] is True
    assert metadata["loop_similarity"] == 1.0
    assert metadata["objective_gap_state"] is None
    assert "objective_gap_unchanged_attempts" not in metadata
    assert "stop_attempt_signature" not in metadata
    assert metadata["memory"] == {
        "previous_stop_signature": _current_stop_attempt_signature(outcome),
        "previous_objective_gap_signature": {},
        "objective_gap_unchanged_attempts": 0,
    }
    assert metadata["objective_gap_signature"] == {
        "contract": [],
        "challenges": [],
        "requirements": ["REQ-1:fail_declared"],
        "truth_claims": ["modified_files:src/app.py:unverified"],
        "invariants": [],
    }
    assert metadata["repair_targets"] == []
    assert metadata["stop_fields_source"] == "payload.stop_fields"
    assert metadata["executive_last_stop_signature"] == "sig-1"
    assert metadata["executive_memory_recorded"] is True
    assert metadata["executive_memory_record_id"] == 7


def test_run_strips_post_run_invariant_had_errors_transport() -> None:
    runner = StopPathRunner(
        root=Path("."),
        store=cast(Any, object()),
        genome=cast(Any, object()),
        challenges=cast(Any, object()),
        invariants=cast(Any, object()),
        graveyard=cast(Any, object()),
    )
    invariant_report = InvariantReport(
        configured_paths=["tests/invariants/test_error.py"],
        results=[
            InvariantCaseResult(
                test_path="tests/invariants/test_error.py",
                status="error",
                duration_ms=11,
                stdout="",
                stderr="boom",
            )
        ],
        diagnostics=[{"gap_description": "Invariant error."}],
        ok=False,
        had_errors=True,
        recommend_revert=True,
    )
    monkeypatch_attrs = {
        "_session_metadata": lambda *_args, **_kwargs: {},
        "_session_git_snapshot": lambda *_args, **_kwargs: {},
        "_session_changed_files_since_baseline": lambda **_kwargs: (None, None),
        "_session_required_requirement_ids": lambda *_args, **_kwargs: [],
        "_session_witness_context": lambda *_args, **_kwargs: {"commands": [], "tools": []},
    }
    for name, value in monkeypatch_attrs.items():
        setattr(runner, name, value)
    runner.genome = cast(Any, type("Genome", (), {
        "hooks": type("Hooks", (), {
            "mode": "strict",
            "fail_on_missing_challenge_coverage": True,
            "fail_on_requirement_audit_gap": True,
            "require_requirement_audit": True,
            "require_evidence_for_passed_requirement": True,
            "allow_message_stop_fallback": False,
        })(),
        "challenges": type("Challenges", (), {"require_coverage": False})(),
        "invariants": type("Invariants", (), {"run_on_stop": True})(),
    })())
    runner.invariants = cast(Any, type("InvariantRunnerStub", (), {"run": lambda *_args, **_kwargs: invariant_report})())
    runner.challenges = cast(Any, type("ChallengeStub", (), {})())
    runner.graveyard = cast(Any, type("GraveyardStub", (), {"record_failure": lambda *_args, **_kwargs: None})())
    outcome = runner.run(
        session_id="sess-1",
        payload={},
        stop_contract=StopContract(
            warnings=[],
            stop_source="payload.stop_fields",
            stop_fields_source="payload.stop_fields",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit={"items": []},
            truth_claims={"modified_files": []},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert _evidence(outcome).invariant_report is not None
    assert not hasattr(_evidence(outcome).invariant_report, "configured_paths")
    assert _evidence(outcome).invariant_report.diagnostics == []
    assert not hasattr(_evidence(outcome).invariant_report, "had_errors")
    assert _serialize_invariant_report(
        invariant_report=_evidence(outcome).invariant_report,
        recommend_revert_on_invariant_failure=True,
        invariant_configured_paths=["tests/invariants/test_error.py"],
    )["had_errors"] is True


def test_run_strips_post_run_invariant_diagnostics_transport() -> None:
    runner = StopPathRunner(
        root=Path("."),
        store=cast(Any, object()),
        genome=cast(Any, object()),
        challenges=cast(Any, object()),
        invariants=cast(Any, object()),
        graveyard=cast(Any, object()),
    )
    invariant_report = InvariantReport(
        configured_paths=["tests/invariants/test_fail.py"],
        results=[
            InvariantCaseResult(
                test_path="tests/invariants/test_fail.py",
                status="fail",
                duration_ms=9,
                stdout="",
                stderr="boom",
            )
        ],
        diagnostics=[{"gap_description": "Invariant failed."}],
        ok=False,
        had_errors=False,
        recommend_revert=False,
    )
    monkeypatch_attrs = {
        "_session_metadata": lambda *_args, **_kwargs: {},
        "_session_git_snapshot": lambda *_args, **_kwargs: {},
        "_session_changed_files_since_baseline": lambda **_kwargs: (None, None),
        "_session_required_requirement_ids": lambda *_args, **_kwargs: [],
        "_session_witness_context": lambda *_args, **_kwargs: {"commands": [], "tools": []},
    }
    for name, value in monkeypatch_attrs.items():
        setattr(runner, name, value)
    runner.genome = cast(Any, type("Genome", (), {
        "hooks": type("Hooks", (), {
            "mode": "strict",
            "fail_on_missing_challenge_coverage": True,
            "fail_on_requirement_audit_gap": True,
            "require_requirement_audit": True,
            "require_evidence_for_passed_requirement": True,
            "allow_message_stop_fallback": False,
        })(),
        "challenges": type("Challenges", (), {"require_coverage": False})(),
        "invariants": type("Invariants", (), {"run_on_stop": True})(),
    })())
    runner.invariants = cast(Any, type("InvariantRunnerStub", (), {"run": lambda *_args, **_kwargs: invariant_report})())
    runner.challenges = cast(Any, type("ChallengeStub", (), {})())
    runner.graveyard = cast(Any, type("GraveyardStub", (), {"record_failure": lambda *_args, **_kwargs: None})())
    outcome = runner.run(
        session_id="sess-invariant-diagnostics",
        payload={},
        stop_contract=StopContract(
            warnings=[],
            stop_source="payload.stop_fields",
            stop_fields_source="payload.stop_fields",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit={"items": []},
            truth_claims={"modified_files": []},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert _evidence(outcome).invariant_report is not None
    assert _evidence(outcome).invariant_report.diagnostics == []
    assert _serialize_invariant_report(
        invariant_report=_evidence(outcome).invariant_report,
        recommend_revert_on_invariant_failure=False,
        invariant_configured_paths=["tests/invariants/test_fail.py"],
    )["diagnostics"] == [
        {
            "evidence_found": ["tests/invariants/test_fail.py"],
            "evidence_expected": ["invariant 'tests/invariants/test_fail.py' to pass"],
            "gap_description": "Invariant 'tests/invariants/test_fail.py' failed.",
            "gap_characterization": "execution_gap",
            "distance_signal": "close",
        }
    ]


def test_run_strips_post_run_invariant_ok_transport() -> None:
    runner = StopPathRunner(
        root=Path("."),
        store=cast(Any, object()),
        genome=cast(Any, object()),
        challenges=cast(Any, object()),
        invariants=cast(Any, object()),
        graveyard=cast(Any, object()),
    )
    invariant_report = InvariantReport(
        configured_paths=["tests/invariants/test_pass.py"],
        results=[
            InvariantCaseResult(
                test_path="tests/invariants/test_pass.py",
                status="pass",
                duration_ms=9,
                stdout="",
                stderr="",
            )
        ],
        diagnostics=[],
        ok=True,
        had_errors=False,
        recommend_revert=False,
    )
    monkeypatch_attrs = {
        "_session_metadata": lambda *_args, **_kwargs: {},
        "_session_git_snapshot": lambda *_args, **_kwargs: {},
        "_session_changed_files_since_baseline": lambda **_kwargs: (None, None),
        "_session_required_requirement_ids": lambda *_args, **_kwargs: [],
        "_session_witness_context": lambda *_args, **_kwargs: {"commands": [], "tools": []},
    }
    for name, value in monkeypatch_attrs.items():
        setattr(runner, name, value)
    runner.genome = cast(Any, type("Genome", (), {
        "hooks": type("Hooks", (), {
            "mode": "strict",
            "fail_on_missing_challenge_coverage": True,
            "fail_on_requirement_audit_gap": True,
            "require_requirement_audit": True,
            "require_evidence_for_passed_requirement": True,
            "allow_message_stop_fallback": False,
        })(),
        "challenges": type("Challenges", (), {"require_coverage": False})(),
        "invariants": type("Invariants", (), {"run_on_stop": True})(),
    })())
    runner.invariants = cast(Any, type("InvariantRunnerStub", (), {"run": lambda *_args, **_kwargs: invariant_report})())
    runner.challenges = cast(Any, type("ChallengeStub", (), {})())
    runner.graveyard = cast(Any, type("GraveyardStub", (), {"record_failure": lambda *_args, **_kwargs: None})())
    outcome = runner.run(
        session_id="sess-2",
        payload={},
        stop_contract=StopContract(
            warnings=[],
            stop_source="payload.stop_fields",
            stop_fields_source="payload.stop_fields",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit={"items": []},
            truth_claims={"modified_files": []},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert _evidence(outcome).invariant_report is not None
    assert _hard_facts(outcome).invariant_ok is True
    assert _hard_facts(outcome).invariant_recommend_revert is False
    assert not hasattr(_evidence(outcome).invariant_report, "ok")
    assert _serialize_invariant_report(
        invariant_report=_evidence(outcome).invariant_report,
        recommend_revert_on_invariant_failure=False,
        invariant_configured_paths=["tests/invariants/test_pass.py"],
    )["ok"] is True


def test_run_strips_post_run_invariant_recommend_revert_transport() -> None:
    runner = StopPathRunner(
        root=Path("."),
        store=cast(Any, object()),
        genome=cast(Any, object()),
        challenges=cast(Any, object()),
        invariants=cast(Any, object()),
        graveyard=cast(Any, object()),
    )
    invariant_report = InvariantReport(
        configured_paths=["tests/invariants/test_fail.py"],
        results=[
            InvariantCaseResult(
                test_path="tests/invariants/test_fail.py",
                status="fail",
                duration_ms=9,
                stdout="",
                stderr="boom",
            )
        ],
        diagnostics=[{"gap_description": "Invariant failed."}],
        ok=False,
        had_errors=False,
        recommend_revert=True,
    )
    monkeypatch_attrs = {
        "_session_metadata": lambda *_args, **_kwargs: {},
        "_session_git_snapshot": lambda *_args, **_kwargs: {},
        "_session_changed_files_since_baseline": lambda **_kwargs: (None, None),
        "_session_required_requirement_ids": lambda *_args, **_kwargs: [],
        "_session_witness_context": lambda *_args, **_kwargs: {"commands": [], "tools": []},
    }
    for name, value in monkeypatch_attrs.items():
        setattr(runner, name, value)
    runner.genome = cast(Any, type("Genome", (), {
        "hooks": type("Hooks", (), {
            "mode": "strict",
            "fail_on_missing_challenge_coverage": True,
            "fail_on_requirement_audit_gap": True,
            "require_requirement_audit": True,
            "require_evidence_for_passed_requirement": True,
            "allow_message_stop_fallback": False,
        })(),
        "challenges": type("Challenges", (), {"require_coverage": False})(),
        "invariants": type("Invariants", (), {"run_on_stop": True})(),
    })())
    runner.invariants = cast(Any, type("InvariantRunnerStub", (), {"run": lambda *_args, **_kwargs: invariant_report})())
    runner.challenges = cast(Any, type("ChallengeStub", (), {})())
    runner.graveyard = cast(Any, type("GraveyardStub", (), {"record_failure": lambda *_args, **_kwargs: None})())
    outcome = runner.run(
        session_id="sess-3",
        payload={},
        stop_contract=StopContract(
            warnings=[],
            stop_source="payload.stop_fields",
            stop_fields_source="payload.stop_fields",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit={"items": []},
            truth_claims={"modified_files": []},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert _evidence(outcome).invariant_report is not None
    assert _hard_facts(outcome).invariant_ok is False
    assert _hard_facts(outcome).invariant_recommend_revert is True
    assert not hasattr(_evidence(outcome).invariant_report, "recommend_revert")
    assert (
        _serialize_invariant_report(
            invariant_report=_evidence(outcome).invariant_report,
            recommend_revert_on_invariant_failure=True,
            invariant_configured_paths=["tests/invariants/test_fail.py"],
        )["recommend_revert"]
        is True
    )


def test_run_strips_post_run_invariant_configured_paths_transport() -> None:
    runner = StopPathRunner(
        root=Path("."),
        store=cast(Any, object()),
        genome=cast(Any, object()),
        challenges=cast(Any, object()),
        invariants=cast(Any, object()),
        graveyard=cast(Any, object()),
    )
    invariant_report = InvariantReport(
        configured_paths=["tests/invariants/test_fail.py"],
        results=[
            InvariantCaseResult(
                test_path="tests/invariants/test_fail.py",
                status="fail",
                duration_ms=9,
                stdout="",
                stderr="boom",
            )
        ],
        diagnostics=[],
        ok=False,
        had_errors=False,
        recommend_revert=False,
    )
    monkeypatch_attrs = {
        "_session_metadata": lambda *_args, **_kwargs: {},
        "_session_git_snapshot": lambda *_args, **_kwargs: {},
        "_session_changed_files_since_baseline": lambda **_kwargs: (None, None),
        "_session_required_requirement_ids": lambda *_args, **_kwargs: [],
        "_session_witness_context": lambda *_args, **_kwargs: {"commands": [], "tools": []},
    }
    for name, value in monkeypatch_attrs.items():
        setattr(runner, name, value)
    runner.genome = cast(Any, type("Genome", (), {
        "hooks": type("Hooks", (), {
            "mode": "strict",
            "fail_on_missing_challenge_coverage": True,
            "fail_on_requirement_audit_gap": True,
            "require_requirement_audit": True,
            "require_evidence_for_passed_requirement": True,
            "allow_message_stop_fallback": False,
        })(),
        "challenges": type("Challenges", (), {"require_coverage": False})(),
        "invariants": type("Invariants", (), {"run_on_stop": True})(),
    })())
    runner.invariants = cast(Any, type("InvariantRunnerStub", (), {"run": lambda *_args, **_kwargs: invariant_report})())
    runner.challenges = cast(Any, type("ChallengeStub", (), {})())
    runner.graveyard = cast(Any, type("GraveyardStub", (), {"record_failure": lambda *_args, **_kwargs: None})())
    outcome = runner.run(
        session_id="sess-invariant-configured-paths",
        payload={},
        stop_contract=StopContract(
            warnings=[],
            stop_source="payload.stop_fields",
            stop_fields_source="payload.stop_fields",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit={"items": []},
            truth_claims={"modified_files": []},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert _evidence(outcome).invariant_report is not None
    assert not hasattr(_evidence(outcome).invariant_report, "configured_paths")
    assert _serialize_invariant_report(
        invariant_report=_evidence(outcome).invariant_report,
        recommend_revert_on_invariant_failure=False,
        invariant_configured_paths=["tests/invariants/test_fail.py"],
    )["configured_paths"] == ["tests/invariants/test_fail.py"]


def test_response_payload_preserves_invariant_ok_without_internal_transport() -> None:
    outcome = _with_evidence(
        _sample_stop_outcome(),
        invariant_report=StopPathInvariantEvidence(
            results=[
                InvariantCaseResult(
                    test_path="tests/invariants/test_fail.py",
                    status="fail",
                    duration_ms=11,
                    stdout="",
                    stderr="boom",
                )
            ],
            diagnostics=[],
        ),
    )
    stop_contract = _sample_stop_contract()

    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert response["invariant_report"]["ok"] is False


def test_response_payload_preserves_invariant_diagnostics_without_internal_transport() -> None:
    outcome = _with_evidence(
        _sample_stop_outcome(),
        invariant_report=StopPathInvariantEvidence(
            results=[
                InvariantCaseResult(
                    test_path="tests/invariants/test_fail.py",
                    status="fail",
                    duration_ms=11,
                    stdout="",
                    stderr="boom",
                )
            ],
            diagnostics=[],
        ),
    )
    stop_contract = _sample_stop_contract()

    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert response["invariant_report"]["diagnostics"] == [
        {
            "evidence_found": ["tests/invariants/test_fail.py"],
            "evidence_expected": ["invariant 'tests/invariants/test_fail.py' to pass"],
            "gap_description": "Invariant 'tests/invariants/test_fail.py' failed.",
            "gap_characterization": "execution_gap",
            "distance_signal": "close",
        }
    ]


def test_response_payload_preserves_invariant_configured_paths_without_internal_transport() -> None:
    outcome = _with_evidence(
        _sample_stop_outcome(),
        invariant_report=StopPathInvariantEvidence(
            results=[
                InvariantCaseResult(
                    test_path="tests/invariants/test_fail.py",
                    status="fail",
                    duration_ms=11,
                    stdout="",
                    stderr="boom",
                )
            ],
            diagnostics=[],
        ),
    )
    stop_contract = _sample_stop_contract()

    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        invariant_configured_paths=["tests/invariants/test_fail.py"],
    )

    assert response["invariant_report"]["configured_paths"] == ["tests/invariants/test_fail.py"]


def test_response_payload_preserves_invariant_recommend_revert_without_internal_transport() -> None:
    outcome = _with_evidence(
        _sample_stop_outcome(),
        invariant_report=StopPathInvariantEvidence(
            results=[
                InvariantCaseResult(
                    test_path="tests/invariants/test_fail.py",
                    status="fail",
                    duration_ms=11,
                    stdout="",
                    stderr="boom",
                )
            ],
            diagnostics=[],
        ),
    )
    stop_contract = _sample_stop_contract()

    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        recommend_revert_on_invariant_failure=True,
    )

    assert response["invariant_report"]["recommend_revert"] is True


def test_response_payload_preserves_stop_result_surface() -> None:
    outcome = _sample_stop_outcome()
    stop_contract = _sample_stop_contract()
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "enforcement_pass")
    assert not hasattr(outcome, "feedback_mode")
    assert not hasattr(outcome, "loop_detected")
    assert not hasattr(outcome, "terminate_session")
    assert not hasattr(outcome, "objective_gap_reason")
    assert not hasattr(outcome, "repair_targets")
    assert not hasattr(outcome, "required_requirement_ids")
    assert not hasattr(outcome, "stuck_declaration")
    assert not hasattr(outcome, "contract_diagnostic")
    assert not hasattr(outcome, "structured_stop_violation")
    assert not hasattr(outcome, "stop_stage")
    assert not hasattr(outcome, "missing_challenge_coverage")
    assert not hasattr(outcome, "loop_similarity")
    assert not hasattr(outcome, "recommend_revert")
    assert not hasattr(outcome, "warnings")
    assert response["enforcement_pass"] is False
    assert response["challenge_report"]["ok"] is True
    assert response["requirement_audit_gap"] is True
    assert response["truth_claims_gap"] is True
    assert response["requirements_gate_gap"] is True
    assert response["requirement_audit_diagnostics"] == [{"gap_description": "requirement"}]
    assert response["truth_claims_diagnostics"] == [{"gap_description": "truth"}]
    assert response["required_requirement_ids"] == ["REQ-1"]
    assert response["contract_diagnostic"] is None
    assert response["stuck_declared"] is True
    assert response["stuck_declaration"] == stop_contract.stuck_declaration
    assert response["structured_stop_violation"] is False
    assert response["feedback_mode"] == "stuck"
    assert response["terminate_session"] is False
    assert response["stop_stage"] is None
    assert response["loop_detected"] is True
    assert response["loop_similarity"] == 1.0
    assert response["objective_gap_state"] is None
    assert "objective_gap_unchanged_attempts" not in response
    assert response["objective_gap_signature"] == {
        "contract": [],
        "challenges": [],
        "requirements": ["REQ-1:fail_declared"],
        "truth_claims": ["modified_files:src/app.py:unverified"],
        "invariants": [],
    }
    assert response["repair_targets"] == []
    assert response["recommend_revert"] is False
    assert response["proceed"] is False


def test_response_warnings_derives_stop_warnings_without_internal_field() -> None:
    outcome = _with_memory(_sample_stop_outcome(), previous_stop_signature=None)
    stop_contract = _sample_stop_contract()

    warnings = StopPathRunner.response_warnings(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="advisory",
        allow_message_stop_fallback=False,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
    )

    assert not hasattr(outcome, "warnings")
    assert warnings == [
        "Requirement audit reported gaps: REQ-1 missing evidence",
        "Truth claims reported gaps: src/app.py was not observed.",
    ]


def test_response_payload_derives_proceed_without_internal_field() -> None:
    outcome = _sample_stop_outcome()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [
            ObjectiveGapEntry(namespace="strict_message_fallback_rejected", gap_kind="contract")
        ],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).contract_gap_kind = "strict_message_fallback_rejected"
    _hard_facts(outcome).stuck_declared = False
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="advisory",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "proceed")
    assert not hasattr(outcome, "recommend_revert")
    assert not hasattr(outcome, "feedback_mode")
    assert not hasattr(outcome, "terminate_session")
    assert not hasattr(outcome, "stop_stage")
    assert response["feedback_mode"] == "normal"
    assert response["recommend_revert"] is False
    assert response["stop_stage"] == "repair"
    assert response["terminate_session"] is False
    assert response["proceed"] is True


def test_response_payload_derives_recommend_revert_without_internal_field() -> None:
    outcome = _with_hard_facts(_sample_stop_outcome(), stuck_declared=False)
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    strict_response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="strict",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )
    advisory_response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="advisory",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "recommend_revert")
    assert strict_response["recommend_revert"] is True
    assert strict_response["proceed"] is False
    assert advisory_response["recommend_revert"] is False
    assert advisory_response["proceed"] is True


def test_response_payload_derives_repair_targets_without_internal_field() -> None:
    outcome = _with_hard_facts(_sample_stop_outcome(), stuck_declared=False)
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "repair_targets")
    assert not hasattr(outcome, "stop_stage")
    assert response["stuck_declared"] is False
    assert response["stuck_declaration"] is None
    assert response["stop_stage"] == "repair"
    assert response["repair_targets"] == [
        {
            "kind": "requirement_audit",
            "gap_kind": "fail_declared",
            "requirement_ids": ["REQ-1"],
            "message": "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: REQ-1.",
            "gap_description": "requirement",
        },
        {
            "kind": "truth_claims",
            "gap_kind": "unverified",
            "fields": ["modified_files"],
            "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files.",
            "gap_description": "truth",
        }
    ]


def test_close_session_metadata_derives_repair_targets_without_internal_field() -> None:
    outcome = _with_hard_facts(_sample_stop_outcome(), stuck_declared=False)
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)
    metadata = StopPathRunner.close_session_metadata(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot={"available": True, "changed_files": ["src/baseline.py"], "error": None},
        executive_signature="sig-1",
        executive_record={"id": 7},
    )

    assert not hasattr(outcome, "repair_targets")
    assert not hasattr(outcome, "git_snapshot")
    assert not hasattr(outcome, "required_requirement_ids_source")
    assert not hasattr(outcome, "stop_stage")
    assert metadata["stuck_declared"] is False
    assert metadata["stuck_declaration"] is None
    assert metadata["stop_stage"] == "repair"
    assert metadata["repair_targets"] == [
        {
            "kind": "requirement_audit",
            "gap_kind": "fail_declared",
            "requirement_ids": ["REQ-1"],
            "message": "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: REQ-1.",
            "gap_description": "requirement",
        },
        {
            "kind": "truth_claims",
            "gap_kind": "unverified",
            "fields": ["modified_files"],
            "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files.",
            "gap_description": "truth",
        }
    ]


def test_response_payload_derives_enforcement_pass_without_internal_field() -> None:
    outcome = _sample_stop_outcome()
    _evidence(outcome).requirement_audit = StopPathRequirementAuditEvidence(
        report={"ok": True, "item_count": 0, "diagnostics": []},
    )
    _evidence(outcome).truth_claims = StopPathTruthClaimsEvidence(
        report={"ok": True, "diagnostics": [], "errors": [], "warnings": []},
    )
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).requirements_gate_gap = False
    _hard_facts(outcome).stuck_declared = False
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "enforcement_pass")
    assert not hasattr(outcome, "feedback_mode")
    assert not hasattr(outcome, "session_status")
    assert not hasattr(outcome, "objective_gap_state")
    assert not hasattr(outcome, "objective_gap_unchanged_attempts")
    assert not hasattr(outcome, "terminate_session")
    assert response["session_status"] == "completed"
    assert response["enforcement_pass"] is True
    assert response["feedback_mode"] == "normal"


def test_response_payload_derives_loop_detected_without_internal_field() -> None:
    outcome = _with_memory(_sample_stop_outcome(), previous_stop_signature=None)
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=_sample_stop_contract(),
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "feedback_mode")
    assert not hasattr(outcome, "loop_detected")
    assert not hasattr(outcome, "loop_similarity")
    assert not hasattr(outcome, "terminate_session")
    assert response["loop_similarity"] is None
    assert response["loop_detected"] is False
    assert response["feedback_mode"] == "stuck"


def test_response_payload_derives_objective_gap_reason_without_internal_field() -> None:
    outcome = _with_hard_facts(_sample_stop_outcome(), stuck_declared=False)
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_with_transition(
            _sample_stop_transition(),
            objective_gap_state="stagnant",
            objective_gap_unchanged_attempts=2,
        ),
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "objective_gap_reason")
    assert response["objective_gap_reason"] == (
        "Unresolved objective gap is identical across failed stops; local activity is not reducing the real gap."
    )


def test_response_payload_derives_structured_stop_violation_without_internal_field() -> None:
    outcome = _sample_stop_outcome()
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).contract_gap_kind = "missing_structured_stop_fields"
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=_sample_stop_contract(),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "structured_stop_violation")
    assert not hasattr(outcome, "contract_diagnostic")
    assert response["contract_diagnostic"] == {
        "evidence_found": ["no machine-readable stop fields"],
        "evidence_expected": ["native structured stop fields or payload.stop_fields"],
        "gap_description": "Completion was claimed without machine-readable stop evidence.",
        "gap_characterization": "comprehension_gap",
        "distance_signal": "far",
    }
    assert response["structured_stop_violation"] is True


def test_response_payload_derives_terminate_session_without_internal_field() -> None:
    outcome = _sample_stop_outcome()
    _evidence(outcome).challenge_report = StopPathChallengeEvidence(
        results=[ChallengeCoverage(category="null_inputs", covered=False, evidence={})],
        diagnostics=[
            {
                "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
                "gap_entries": [ObjectiveGapEntry(namespace="null_inputs", gap_kind="missing")],
            }
        ],
    )
    _evidence(outcome).requirement_audit = StopPathRequirementAuditEvidence(
        report={"ok": True, "item_count": 0, "diagnostics": []},
    )
    _evidence(outcome).truth_claims = StopPathTruthClaimsEvidence(
        report={"ok": True, "diagnostics": [], "errors": [], "warnings": []},
    )
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [],
        "challenges": [ObjectiveGapEntry(namespace="null_inputs", gap_kind="missing")],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).challenge_ok = False
    _hard_facts(outcome).requirements_gate_gap = False
    _hard_facts(outcome).stuck_declared = False
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_with_transition(
            _sample_stop_transition(),
            objective_gap_state="terminal_identical_gap",
            objective_gap_unchanged_attempts=3,
        ),
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "feedback_mode")
    assert not hasattr(outcome, "terminate_session")
    assert not hasattr(outcome, "stop_stage")
    assert response["stop_stage"] == "halt"
    assert response["terminate_session"] is True
    assert response["feedback_mode"] == "reconsider_approach"


def test_response_payload_reads_stored_claim_surface_even_when_runtime_flags_would_disagree() -> None:
    claims = _make_claims(
        session_status="completed",
        contract_gap_kind="strict_message_fallback_rejected",
        challenge_ok=False,
        challenge_coverage_missing=True,
        requirements_gate_gap=False,
        requirement_audit_missing=True,
        stuck_declared=False,
        objective_gap_signature={
            "contract": [ObjectiveGapEntry(namespace="strict_message_fallback_rejected", gap_kind="contract")],
            "challenges": [ObjectiveGapEntry(namespace="null_inputs", gap_kind="missing")],
            "requirements": [],
            "truth_claims": [],
            "invariants": [],
        },
    )
    action = ControlAction(recommend_revert=False, stop_stage=None)
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="reduced",
        objective_gap_unchanged_attempts=1,
    )

    response = StopPathRunner.response_payload(
        outcome=_sample_stop_outcome(),
        transition=transition,
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        mode="strict",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        claims=claims,
        action=action,
    )

    assert response["session_status"] == "completed"
    assert response["challenge_report"]["ok"] is False
    assert response["challenge_report"]["gap_entries"] == ["null_inputs:missing"]
    assert response["challenge_coverage_missing"] is True
    assert response["requirement_audit_missing"] is True
    assert response["requirements_gate_gap"] is False
    assert response["stuck_declared"] is False
    assert response["structured_stop_violation"] is True
    assert response["contract_diagnostic"] == {
        "evidence_found": ["stop_source=message_fallback"],
        "evidence_expected": ["stop_source=native or payload.stop_fields"],
        "gap_description": "Strict mode rejected message-fallback stop evidence.",
        "gap_characterization": "execution_gap",
        "distance_signal": "close",
    }
    assert response["objective_gap_signature"] == {
        "contract": ["strict_message_fallback_rejected:contract"],
        "challenges": ["null_inputs:missing"],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    assert response["enforcement_pass"] is True
    assert response["feedback_mode"] == "normal"
    assert response["terminate_session"] is False
    assert response["stop_stage"] is None
    assert response["objective_gap_state"] == "reduced"
    assert "objective_gap_unchanged_attempts" not in response
    assert response["objective_gap_reason"] == (
        "Unresolved objective gap strictly shrank; continue only if the remaining gap is now the real blocker."
    )
    assert response["recommend_revert"] is False
    assert response["proceed"] is True


def test_close_session_metadata_derives_reorient_feedback_mode_without_internal_field() -> None:
    outcome = _with_hard_facts(_sample_stop_outcome(), stuck_declared=False)

    metadata = StopPathRunner.close_session_metadata(
        outcome=outcome,
        transition=_with_transition(
            _sample_stop_transition(),
            objective_gap_state="stagnant",
            objective_gap_unchanged_attempts=2,
        ),
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="stop_payload",
        git_snapshot=None,
        executive_signature="sig-1",
        executive_record=None,
    )

    assert not hasattr(outcome, "feedback_mode")
    assert not hasattr(outcome, "stop_stage")
    assert metadata["stop_stage"] == "reorient"
    assert metadata["feedback_mode"] == "reconsider_approach"
    assert metadata["required_requirement_ids_source"] == "stop_payload"


def test_close_session_metadata_reads_explicit_canonical_claims_without_local_rederivation() -> None:
    claims = _make_claims(
        session_status="failed_requirements",
        contract_gap_kind="strict_message_fallback_rejected",
        challenge_ok=False,
        challenge_coverage_missing=True,
        invariant_ok=False,
        requirements_gate_gap=False,
        requirement_audit_missing=True,
        stuck_declared=False,
        objective_gap_signature={
            "contract": [ObjectiveGapEntry(namespace="strict_message_fallback_rejected", gap_kind="contract")],
            "challenges": [],
            "requirements": [],
            "truth_claims": [],
            "invariants": [ObjectiveGapEntry(namespace="tests/invariants/test_example.py", gap_kind="failed")],
        },
    )
    action = ControlAction(recommend_revert=True, stop_stage="halt")
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="terminal_identical_gap",
        objective_gap_unchanged_attempts=3,
    )

    metadata = StopPathRunner.close_session_metadata(
        outcome=_sample_stop_outcome(),
        transition=transition,
        stop_contract=_sample_stop_contract(),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
        claims=claims,
        action=action,
    )

    assert metadata["challenge_ok"] is False
    assert metadata["challenge_coverage_missing"] is True
    assert metadata["invariant_ok"] is False
    assert metadata["requirement_audit_missing"] is True
    assert metadata["requirements_gate_gap"] is False
    assert metadata["stuck_declared"] is False
    assert metadata["structured_stop_violation"] is True
    assert metadata["strict_message_fallback_violation"] is True
    assert metadata["contract_diagnostic"] == {
        "evidence_found": ["stop_source=message_fallback"],
        "evidence_expected": ["stop_source=native or payload.stop_fields"],
        "gap_description": "Strict mode rejected message-fallback stop evidence.",
        "gap_characterization": "execution_gap",
        "distance_signal": "close",
    }
    assert metadata["objective_gap_signature"] == {
        "contract": ["strict_message_fallback_rejected:contract"],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": ["tests/invariants/test_example.py:failed"],
    }
    assert metadata["enforcement_pass"] is False
    assert metadata["feedback_mode"] == "reconsider_approach"
    assert metadata["terminate_session"] is True
    assert metadata["stop_stage"] == "halt"
    assert metadata["objective_gap_state"] == "terminal_identical_gap"
    assert "objective_gap_unchanged_attempts" not in metadata
    assert metadata["objective_gap_reason"] == (
        "Unresolved objective gap is identical across 3+ failed stops; bounded terminal control is triggered because the same gap remains unresolved."
    )
    assert metadata["repair_targets"] == []


def test_close_session_metadata_keeps_control_surface_when_previous_stop_signature_changes() -> None:
    claims = _make_claims(
        session_status="missing_challenge_coverage",
    )
    action = ControlAction(recommend_revert=False, stop_stage="reorient")
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="stagnant",
        objective_gap_unchanged_attempts=2,
    )

    matching = StopPathRunner.close_session_metadata(
        outcome=_sample_stop_outcome(),
        transition=transition,
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
        claims=claims,
        action=action,
    )
    divergent_outcome = _with_memory(
        _sample_stop_outcome(),
        previous_stop_signature={
            "challenge_shape": ["other:covered=False"],
            "witnessed_commands": ["python -m pytest"],
            "file_signal": ["src/other.py"],
        },
    )
    divergent = StopPathRunner.close_session_metadata(
        outcome=divergent_outcome,
        transition=transition,
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
        claims=claims,
        action=action,
    )

    assert matching["loop_detected"] is True
    assert matching["loop_similarity"] == 1.0
    assert divergent["loop_detected"] is False
    assert divergent["loop_similarity"] == 0.0
    for key in (
        "enforcement_pass",
        "feedback_mode",
        "terminate_session",
        "stop_stage",
        "objective_gap_state",
        "objective_gap_reason",
    ):
        assert matching[key] == divergent[key]


def test_transition_and_control_are_deterministic_on_stabilized_kernel_inputs() -> None:
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    for case in _memory_theorem_cases():
        base = _memory_theorem_outcome(
            hard_fact_changes=case["hard_fact_changes"],
            previous_signature=case["previous_signature"],
            current_signature=case["current_signature"],
            previous_attempts=case["previous_attempts"],
        )
        shifted = _with_unbounded_transition_control_noise(base)

        left_transition = _memory_theorem_transition(
            base,
            session_status=case["session_status"],
        )
        right_transition = _memory_theorem_transition(
            shifted,
            session_status=case["session_status"],
        )

        assert left_transition == right_transition, case["name"]
        assert left_transition.objective_gap_state == case["expected_state"], case["name"]
        assert (
            _next_memory(left_transition).objective_gap_unchanged_attempts
            == case["expected_attempts"]
        ), case["name"]

        left_claims, left_action = _strict_claims_and_action(base, left_transition)
        right_claims, right_action = _strict_claims_and_action(shifted, right_transition)

        assert left_action == right_action == ControlAction(
            recommend_revert=case["expected_recommend_revert"],
            stop_stage=case["expected_stop_stage"],
        ), case["name"]
        assert left_claims == right_claims, case["name"]

        left_response = StopPathRunner.response_payload(
            outcome=base,
            transition=left_transition,
            stop_contract=stop_contract,
            challenge_coverage_required=True,
            required_requirement_ids=["REQ-1"],
            claims=left_claims,
            action=left_action,
        )
        right_response = StopPathRunner.response_payload(
            outcome=shifted,
            transition=right_transition,
            stop_contract=stop_contract,
            challenge_coverage_required=True,
            required_requirement_ids=["REQ-1"],
            claims=right_claims,
            action=right_action,
        )

        for key, expected in (
            ("objective_gap_state", case["expected_state"]),
            ("stop_stage", case["expected_stop_stage"]),
            ("feedback_mode", case["expected_feedback_mode"]),
            ("terminate_session", case["expected_terminate_session"]),
            ("recommend_revert", case["expected_recommend_revert"]),
        ):
            assert left_response[key] == right_response[key] == expected, (case["name"], key)
        assert "objective_gap_unchanged_attempts" not in left_response, case["name"]
        assert "objective_gap_unchanged_attempts" not in right_response, case["name"]


def test_previous_stop_signature_variation_changes_only_loop_diagnostics_across_branch_family() -> None:
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    for case in _memory_theorem_cases():
        matching = _memory_theorem_outcome(
            hard_fact_changes=case["hard_fact_changes"],
            previous_signature=case["previous_signature"],
            current_signature=case["current_signature"],
            previous_attempts=case["previous_attempts"],
            previous_stop_signature=_sample_previous_stop_attempt_signature(),
        )
        divergent = _memory_theorem_outcome(
            hard_fact_changes=case["hard_fact_changes"],
            previous_signature=case["previous_signature"],
            current_signature=case["current_signature"],
            previous_attempts=case["previous_attempts"],
            previous_stop_signature=_alternate_previous_stop_attempt_signature(),
        )

        matching_transition = _memory_theorem_transition(
            matching,
            session_status=case["session_status"],
        )
        divergent_transition = _memory_theorem_transition(
            divergent,
            session_status=case["session_status"],
        )

        assert matching_transition == divergent_transition, case["name"]

        matching_claims, matching_action = _strict_claims_and_action(matching, matching_transition)
        divergent_claims, divergent_action = _strict_claims_and_action(divergent, divergent_transition)

        assert matching_action == divergent_action == ControlAction(
            recommend_revert=case["expected_recommend_revert"],
            stop_stage=case["expected_stop_stage"],
        ), case["name"]
        assert matching_claims == divergent_claims, case["name"]

        matching_response = StopPathRunner.response_payload(
            outcome=matching,
            transition=matching_transition,
            stop_contract=stop_contract,
            challenge_coverage_required=True,
            required_requirement_ids=["REQ-1"],
            claims=matching_claims,
            action=matching_action,
        )
        divergent_response = StopPathRunner.response_payload(
            outcome=divergent,
            transition=divergent_transition,
            stop_contract=stop_contract,
            challenge_coverage_required=True,
            required_requirement_ids=["REQ-1"],
            claims=divergent_claims,
            action=divergent_action,
        )

        for key, expected in (
            ("objective_gap_state", case["expected_state"]),
            ("stop_stage", case["expected_stop_stage"]),
            ("feedback_mode", case["expected_feedback_mode"]),
            ("terminate_session", case["expected_terminate_session"]),
            ("recommend_revert", case["expected_recommend_revert"]),
        ):
            assert matching_response[key] == divergent_response[key] == expected, (case["name"], key)
        assert "objective_gap_unchanged_attempts" not in matching_response, case["name"]
        assert "objective_gap_unchanged_attempts" not in divergent_response, case["name"]

        matching_metadata = StopPathRunner.close_session_metadata(
            outcome=matching,
            transition=matching_transition,
            stop_contract=stop_contract,
            challenge_coverage_required=True,
            required_requirement_ids=["REQ-1"],
            required_requirement_ids_source="session",
            git_snapshot=None,
            executive_signature=None,
            executive_record=None,
            claims=matching_claims,
            action=matching_action,
        )
        divergent_metadata = StopPathRunner.close_session_metadata(
            outcome=divergent,
            transition=divergent_transition,
            stop_contract=stop_contract,
            challenge_coverage_required=True,
            required_requirement_ids=["REQ-1"],
            required_requirement_ids_source="session",
            git_snapshot=None,
            executive_signature=None,
            executive_record=None,
            claims=divergent_claims,
            action=divergent_action,
        )

        assert matching_metadata["loop_detected"] is True, case["name"]
        assert matching_metadata["loop_similarity"] == 1.0, case["name"]
        assert divergent_metadata["loop_detected"] is False, case["name"]
        assert divergent_metadata["loop_similarity"] == 0.0, case["name"]
        for key, expected in (
            ("objective_gap_state", case["expected_state"]),
            ("stop_stage", case["expected_stop_stage"]),
            ("feedback_mode", case["expected_feedback_mode"]),
            ("terminate_session", case["expected_terminate_session"]),
        ):
            assert matching_metadata[key] == divergent_metadata[key] == expected, (case["name"], key)
        assert "objective_gap_unchanged_attempts" not in matching_metadata, case["name"]
        assert "objective_gap_unchanged_attempts" not in divergent_metadata, case["name"]


def test_response_payload_and_close_session_metadata_share_claim_projection_surface() -> None:
    claims = _make_claims(
        session_status="failed_requirements",
    )
    action = ControlAction(recommend_revert=True, stop_stage="reorient")
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="stagnant",
        objective_gap_unchanged_attempts=2,
    )

    response = StopPathRunner.response_payload(
        outcome=_sample_stop_outcome(),
        transition=transition,
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        claims=claims,
        action=action,
    )
    metadata = StopPathRunner.close_session_metadata(
        outcome=_sample_stop_outcome(),
        transition=transition,
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
        claims=claims,
        action=action,
    )

    for field in (
        "enforcement_pass",
        "feedback_mode",
        "terminate_session",
        "stop_stage",
        "objective_gap_state",
        "objective_gap_reason",
    ):
        assert response[field] == metadata[field]
    assert "objective_gap_unchanged_attempts" not in response
    assert "objective_gap_unchanged_attempts" not in metadata


def test_response_payload_keeps_claim_surface_when_witness_evidence_changes() -> None:
    base, shifted = _projection_conservativity_outcomes()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    response = StopPathRunner.response_payload(
        outcome=base,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )
    shifted_response = StopPathRunner.response_payload(
        outcome=shifted,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert _response_claim_surface(response) == _response_claim_surface(shifted_response)
    assert _response_public_claim_surface(response) == _response_public_claim_surface(shifted_response)
    assert "stop_attempt_signature" not in response
    assert "stop_attempt_signature" not in shifted_response
    assert "objective_gap_unchanged_attempts" not in response
    assert "objective_gap_unchanged_attempts" not in shifted_response
    assert response["challenge_report"] != shifted_response["challenge_report"]
    assert response["requirement_audit_diagnostics"] != shifted_response["requirement_audit_diagnostics"]
    assert response["truth_claims_diagnostics"] != shifted_response["truth_claims_diagnostics"]
    assert response["invariant_report"] != shifted_response["invariant_report"]


def test_close_session_metadata_keeps_claim_surface_when_witness_evidence_changes() -> None:
    base, shifted = _projection_conservativity_outcomes()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    metadata = StopPathRunner.close_session_metadata(
        outcome=base,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
    )
    shifted_metadata = StopPathRunner.close_session_metadata(
        outcome=shifted,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
    )

    assert _metadata_claim_surface(metadata) == _metadata_claim_surface(shifted_metadata)
    assert _metadata_public_claim_surface(metadata) == _metadata_public_claim_surface(shifted_metadata)
    assert "stop_attempt_signature" not in metadata
    assert "stop_attempt_signature" not in shifted_metadata
    assert "objective_gap_unchanged_attempts" not in metadata
    assert "objective_gap_unchanged_attempts" not in shifted_metadata
    assert metadata["challenge_diagnostics"] != shifted_metadata["challenge_diagnostics"]
    assert metadata["requirement_audit_diagnostics"] != shifted_metadata["requirement_audit_diagnostics"]
    assert metadata["truth_claims_diagnostics"] != shifted_metadata["truth_claims_diagnostics"]


def test_response_payload_keeps_claim_surface_when_optional_evidence_is_omitted() -> None:
    present, omitted = _optional_evidence_conservativity_outcomes()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    present_response = StopPathRunner.response_payload(
        outcome=present,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )
    omitted_response = StopPathRunner.response_payload(
        outcome=omitted,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert _response_claim_surface(present_response) == _response_claim_surface(omitted_response)
    assert _response_public_claim_surface(present_response) == _response_public_claim_surface(omitted_response)
    assert "stop_attempt_signature" not in present_response
    assert "stop_attempt_signature" not in omitted_response
    assert "objective_gap_unchanged_attempts" not in present_response
    assert "objective_gap_unchanged_attempts" not in omitted_response
    assert present_response["requirement_audit_report"] is not None
    assert omitted_response["requirement_audit_report"] is None
    assert present_response["truth_claims_report"] is not None
    assert omitted_response["truth_claims_report"] is None
    assert present_response["requirement_audit_gap"] is True
    assert omitted_response["requirement_audit_gap"] is False
    assert present_response["truth_claims_gap"] is True
    assert omitted_response["truth_claims_gap"] is False


def test_close_session_metadata_keeps_claim_surface_when_optional_evidence_is_omitted() -> None:
    present, omitted = _optional_evidence_conservativity_outcomes()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    present_metadata = StopPathRunner.close_session_metadata(
        outcome=present,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
    )
    omitted_metadata = StopPathRunner.close_session_metadata(
        outcome=omitted,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
    )

    assert _metadata_claim_surface(present_metadata) == _metadata_claim_surface(omitted_metadata)
    assert _metadata_public_claim_surface(present_metadata) == _metadata_public_claim_surface(omitted_metadata)
    assert "stop_attempt_signature" not in present_metadata
    assert "stop_attempt_signature" not in omitted_metadata
    assert "objective_gap_unchanged_attempts" not in present_metadata
    assert "objective_gap_unchanged_attempts" not in omitted_metadata
    assert present_metadata["requirement_audit_gap"] is True
    assert omitted_metadata["requirement_audit_gap"] is False
    assert present_metadata["truth_claims_gap"] is True
    assert omitted_metadata["truth_claims_gap"] is False
    assert present_metadata["requirement_audit_diagnostics"] != omitted_metadata["requirement_audit_diagnostics"]
    assert present_metadata["truth_claims_diagnostics"] != omitted_metadata["truth_claims_diagnostics"]


def test_response_payload_matches_when_empty_witness_bundle_is_omitted() -> None:
    explicit_empty, omitted = _empty_witness_bundle_outcomes()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    explicit_response = StopPathRunner.response_payload(
        outcome=explicit_empty,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )
    omitted_response = StopPathRunner.response_payload(
        outcome=omitted,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert explicit_response == omitted_response
    assert "stop_attempt_signature" not in explicit_response
    assert "stop_attempt_signature" not in omitted_response
    assert "objective_gap_unchanged_attempts" not in explicit_response
    assert "objective_gap_unchanged_attempts" not in omitted_response


def test_close_session_metadata_matches_when_empty_witness_bundle_is_omitted() -> None:
    explicit_empty, omitted = _empty_witness_bundle_outcomes()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)

    explicit_metadata = StopPathRunner.close_session_metadata(
        outcome=explicit_empty,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
    )
    omitted_metadata = StopPathRunner.close_session_metadata(
        outcome=omitted,
        stop_contract=stop_contract,
        mode="strict",
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
    )

    assert explicit_metadata == omitted_metadata
    assert "stop_attempt_signature" not in explicit_metadata
    assert "stop_attempt_signature" not in omitted_metadata
    assert "objective_gap_unchanged_attempts" not in explicit_metadata
    assert "objective_gap_unchanged_attempts" not in omitted_metadata


def test_close_session_metadata_derives_structured_stop_violation_without_internal_field() -> None:
    outcome = _sample_stop_outcome()
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).contract_gap_kind = "missing_structured_stop_fields"

    metadata = StopPathRunner.close_session_metadata(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=_sample_stop_contract(),
        challenge_coverage_required=True,
        required_requirement_ids=[],
        required_requirement_ids_source="none",
        git_snapshot=None,
        executive_signature="sig-1",
        executive_record=None,
    )

    assert not hasattr(outcome, "structured_stop_violation")
    assert not hasattr(outcome, "contract_diagnostic")
    assert metadata["contract_diagnostic"] == {
        "evidence_found": ["no machine-readable stop fields"],
        "evidence_expected": ["native structured stop fields or payload.stop_fields"],
        "gap_description": "Completion was claimed without machine-readable stop evidence.",
        "gap_characterization": "comprehension_gap",
        "distance_signal": "far",
    }
    assert metadata["structured_stop_violation"] is True
    assert metadata["required_requirement_ids_source"] == "none"
    assert metadata["git_snapshot"] is None


def test_close_session_metadata_derives_strict_message_fallback_without_internal_field() -> None:
    outcome = _sample_stop_outcome()
    stop_contract = replace(_sample_stop_contract(), stuck_declaration=None)
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [
            ObjectiveGapEntry(namespace="strict_message_fallback_rejected", gap_kind="contract")
        ],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).contract_gap_kind = "strict_message_fallback_rejected"
    _hard_facts(outcome).stuck_declared = False

    metadata = StopPathRunner.close_session_metadata(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        challenge_coverage_required=True,
        required_requirement_ids=[],
        required_requirement_ids_source="none",
        git_snapshot=None,
        executive_signature="sig-1",
        executive_record=None,
    )

    assert not hasattr(outcome, "stuck_declaration")
    assert not hasattr(outcome, "contract_diagnostic")
    assert not hasattr(outcome, "strict_message_fallback_violation")
    assert not hasattr(outcome, "stop_stage")
    assert metadata["stuck_declared"] is False
    assert metadata["stuck_declaration"] is None
    assert metadata["stop_stage"] == "repair"
    assert metadata["contract_diagnostic"] == {
        "evidence_found": ["stop_source=message_fallback"],
        "evidence_expected": ["stop_source=native or payload.stop_fields"],
        "gap_description": "Strict mode rejected message-fallback stop evidence.",
        "gap_characterization": "execution_gap",
        "distance_signal": "close",
    }
    assert metadata["strict_message_fallback_violation"] is True
    assert metadata["repair_targets"] == [
        {
            "kind": "contract",
            "message": "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
            "contract_kind": "invalid_message_fallback",
            "entries": ["strict_message_fallback_rejected:contract"],
            "gap_description": "Strict mode rejected message-fallback stop evidence.",
        }
    ]


def test_response_payload_derives_missing_challenge_coverage_without_internal_field() -> None:
    outcome = _sample_stop_outcome()
    _evidence(outcome).challenge_report = None
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [],
        "challenges": [ObjectiveGapEntry(namespace="__all__", gap_kind="missing")],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).challenge_ok = None
    _hard_facts(outcome).missing_challenge_coverage = True
    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=replace(_sample_stop_contract(), challenge_coverage=None),
        challenge_coverage_required=True,
        active_challenge_categories=["null_inputs"],
        required_requirement_ids=["REQ-1"],
    )

    assert not hasattr(outcome, "missing_challenge_coverage")
    assert not hasattr(outcome, "challenge_diagnostics")
    assert response["challenge_coverage_missing"] is True
    assert response["challenge_diagnostics"] == [
        {
            "evidence_found": [],
            "evidence_expected": ["challenge_coverage for: null_inputs"],
            "gap_description": "No challenge_coverage was provided for the stop attempt.",
            "gap_characterization": "comprehension_gap",
            "distance_signal": "far",
            "gap_entries": ["__all__:missing"],
        }
    ]


def test_run_omits_parallel_challenge_diagnostics_when_report_exists(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-report-diagnostics", "objective": "Check challenge diagnostics"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-report-diagnostics",
        payload={},
        stop_contract=_sample_stop_contract(),
    )

    assert _evidence(outcome).challenge_report is not None
    assert _evidence(outcome).challenge_report.diagnostics
    assert not hasattr(_evidence(outcome).challenge_report, "gap_entries")
    assert not hasattr(outcome, "challenge_diagnostics")


def test_run_derives_missing_challenge_gap_entries_without_diagnostic_carrier(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-missing-gap-entries", "objective": "Check missing challenge gap entries"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-missing-gap-entries",
        payload={},
        stop_contract=replace(_sample_stop_contract(), challenge_coverage=None),
    )

    assert _evidence(outcome).challenge_report is None
    assert not hasattr(outcome, "challenge_diagnostics")
    assert _hard_facts(outcome).missing_challenge_coverage is True
    assert _kernel_state(outcome).objective_gap_signature["challenges"] == [
        ObjectiveGapEntry(namespace="__all__", gap_kind="missing")
    ]


def test_run_missing_challenge_coverage_keeps_canonical_challenge_deficit_without_synthetic_unknown_failure(
    kernel,
) -> None:
    kernel.ctx.genome.hooks.mode = "strict"
    kernel.ctx.genome.hooks.fail_on_missing_challenge_coverage = True
    kernel.ctx.genome.hooks.fail_on_requirement_audit_gap = False
    kernel.ctx.genome.hooks.require_requirement_audit = False
    kernel.on_session_start(
        {
            "session_id": "sess-stop-run-missing-challenge-coverage-complete",
            "objective": "Check strict missing challenge coverage completeness",
        }
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-missing-challenge-coverage-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims=None,
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="missing_challenge_coverage",
        expected_namespace="challenges",
        expected_entries=[ObjectiveGapEntry(namespace="__all__", gap_kind="missing")],
    )


def test_run_invalid_challenge_shape_keeps_canonical_deficit_without_synthetic_unknown_failure(
    kernel,
) -> None:
    kernel.ctx.genome.hooks.mode = "strict"
    kernel.ctx.genome.hooks.fail_on_missing_challenge_coverage = True
    kernel.ctx.genome.hooks.fail_on_requirement_audit_gap = False
    kernel.ctx.genome.hooks.require_requirement_audit = False
    kernel.on_session_start(
        {
            "session_id": "sess-stop-run-invalid-challenge-shape-complete",
            "objective": "Check invalid challenge coverage shape completeness",
        }
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-invalid-challenge-shape-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage=["not", "a", "mapping"],  # type: ignore[arg-type]
            requirement_audit=None,
            truth_claims=None,
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="missing_challenge_coverage",
        expected_namespace="challenges",
        expected_entries=[ObjectiveGapEntry(namespace="__all__", gap_kind="invalid_shape")],
    )


def test_run_failed_stop_contract_keeps_contract_deficit_without_synthetic_unknown_failure(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-contract-gap-complete", "objective": "Check contract gap completeness"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-contract-gap-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage={"null_inputs": True},
            requirement_audit=None,
            truth_claims=None,
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=True,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="failed_stop_contract",
        expected_namespace="contract",
        expected_entries=[
            ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")
        ],
    )


def test_run_failed_challenges_keeps_challenge_deficit_without_synthetic_unknown_failure(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-challenge-gap-complete", "objective": "Check challenge gap completeness"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-challenge-gap-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage={"null_inputs": False},
            requirement_audit=None,
            truth_claims=None,
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="failed_challenges",
        expected_namespace="challenges",
        expected_entries=[ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered")],
    )


def test_run_failed_requirements_keeps_requirement_deficit_without_synthetic_unknown_failure(kernel) -> None:
    kernel.ctx.genome.hooks.mode = "strict"
    kernel.ctx.genome.hooks.fail_on_requirement_audit_gap = True
    kernel.on_session_start(
        {"session_id": "sess-stop-run-requirement-gap-complete", "objective": "Check requirement gap completeness"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-requirement-gap-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage={"null_inputs": True},
            requirement_audit={
                "items": [{"id": "REQ-1", "status": "fail", "gap": "missing evidence"}],
                "completeness_verdict": "fail",
            },
            truth_claims=None,
            required_requirement_ids=["REQ-1"],
            failed_approach=None,
            stuck_declaration=None,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="failed_requirements",
        expected_namespace="requirements",
        expected_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="fail_declared")],
    )


def test_run_missing_requirement_audit_keeps_canonical_requirement_deficit_without_synthetic_unknown_failure(kernel) -> None:
    kernel.ctx.genome.hooks.mode = "strict"
    kernel.ctx.genome.hooks.fail_on_requirement_audit_gap = True
    kernel.ctx.genome.hooks.require_requirement_audit = True
    kernel.on_session_start(
        {"session_id": "sess-stop-run-requirement-missing-gap-complete", "objective": "Check missing requirement audit gap completeness"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-requirement-missing-gap-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage={"null_inputs": True},
            requirement_audit=None,
            truth_claims=None,
            required_requirement_ids=["REQ-1"],
            failed_approach=None,
            stuck_declaration=None,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="failed_requirements",
        expected_namespace="requirements",
        expected_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
    )


def test_run_failed_requirements_keeps_truth_claim_deficit_without_synthetic_unknown_failure(kernel) -> None:
    kernel.ctx.genome.hooks.mode = "strict"
    kernel.ctx.genome.hooks.fail_on_requirement_audit_gap = True
    kernel.ctx.genome.hooks.require_requirement_audit = False
    kernel.on_session_start(
        {"session_id": "sess-stop-run-truth-gap-complete", "objective": "Check truth-claims gap completeness"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-truth-gap-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage={"null_inputs": True},
            requirement_audit=None,
            truth_claims=["invalid", "shape"],  # type: ignore[arg-type]
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="failed_requirements",
        expected_namespace="truth_claims",
        expected_entries=[ObjectiveGapEntry(namespace="__truth_claims__", gap_kind="invalid_shape")],
    )


def test_run_failed_invariants_keeps_invariant_deficit_without_synthetic_unknown_failure(kernel) -> None:
    kernel.ctx.genome.invariants.run_on_stop = True
    kernel.on_session_start(
        {"session_id": "sess-stop-run-invariant-gap-complete", "objective": "Check invariant gap completeness"}
    )
    kernel.stop_path.invariants = cast(
        Any,
        type(
            "InvariantRunnerStub",
            (),
            {
                "run": lambda *_args, **_kwargs: InvariantReport(
                    configured_paths=["tests/invariants/test_gap.py"],
                    results=[
                        InvariantCaseResult(
                            test_path="tests/invariants/test_gap.py",
                            status="missing",
                            duration_ms=0,
                            stdout="",
                            stderr="Invariant path not found: tests/invariants/test_gap.py",
                        )
                    ],
                    diagnostics=[],
                    ok=False,
                    had_errors=False,
                    recommend_revert=False,
                )
            },
        )(),
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-invariant-gap-complete",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage={"null_inputs": True},
            requirement_audit=None,
            truth_claims=None,
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
        ),
    )

    _assert_failed_run_keeps_canonical_deficits(
        outcome,
        expected_status="failed_invariants",
        expected_namespace="invariants",
        expected_entries=[
            ObjectiveGapEntry(namespace="tests/invariants/test_gap.py", gap_kind="missing_path")
        ],
    )


def test_run_omits_post_run_requirement_details(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-requirement-details", "objective": "Check requirement details transport"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-requirement-details",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            requirement_audit={
                "items": [{"id": "REQ-1", "status": "fail", "gap": "missing evidence"}],
                "completeness_verdict": "fail",
            },
            stuck_declaration=None,
        ),
    )

    assert _evidence(outcome).requirement_audit.report == {
        "ok": False,
        "errors": [],
        "missing_required_ids": [],
        "item_count": 1,
        "pass_count": 0,
        "fail_count": 1,
        "diagnostics": [],
    }
    assert _evidence(outcome).requirement_audit.gap_entries == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="fail_declared")
    ]
    assert not hasattr(_evidence(outcome).requirement_audit, "details")
    assert _kernel_state(outcome).objective_gap_signature["requirements"] == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="fail_declared")
    ]


def test_run_omits_post_run_requirement_diagnostics(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-requirement-diagnostics", "objective": "Check requirement diagnostics transport"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-requirement-diagnostics",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            requirement_audit={
                "items": [{"id": "REQ-1", "status": "pass", "evidence": []}],
                "completeness_verdict": "pass",
            },
            stuck_declaration=None,
        ),
    )

    assert _evidence(outcome).requirement_audit.report == {
        "ok": False,
        "errors": [
            "requirement 'REQ-1' is pass but has no evidence.",
            "requirement_audit.completeness_verdict=pass does not match computed verdict=fail.",
        ],
        "missing_required_ids": [],
        "item_count": 1,
        "pass_count": 1,
        "fail_count": 0,
        "diagnostics": [
            {
                "evidence_found": ["requirement 'REQ-1' marked pass without evidence"],
                "evidence_expected": ["verified evidence for requirement 'REQ-1'"],
                "gap_description": "Requirement 'REQ-1' was marked pass without evidence.",
                "gap_characterization": "execution_gap",
                "distance_signal": "close",
            },
            {
                "evidence_found": ["completeness_verdict=pass"],
                "evidence_expected": ["completeness_verdict=fail"],
                "gap_description": "Requirement audit completeness verdict did not match the computed result.",
                "gap_characterization": "execution_gap",
                "distance_signal": "close",
            }
        ],
    }
    assert _evidence(outcome).requirement_audit.gap_entries == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="evidence_missing"),
        ObjectiveGapEntry(namespace="__audit__", gap_kind="incomplete"),
    ]
    assert not hasattr(_evidence(outcome).requirement_audit, "gap")
    assert not hasattr(_evidence(outcome).requirement_audit, "diagnostics")
    assert _kernel_state(outcome).objective_gap_signature["requirements"] == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="evidence_missing"),
        ObjectiveGapEntry(namespace="__audit__", gap_kind="incomplete"),
    ]


def test_run_omits_post_run_requirement_missing(kernel) -> None:
    kernel.ctx.genome.hooks.require_requirement_audit = True
    kernel.on_session_start(
        {"session_id": "sess-stop-run-requirement-missing", "objective": "Check requirement missing transport"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-requirement-missing",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            required_requirement_ids=["REQ-1"],
            requirement_audit=None,
            stuck_declaration=None,
        ),
    )

    assert _evidence(outcome).requirement_audit is not None
    assert _evidence(outcome).requirement_audit.report is None
    assert _evidence(outcome).requirement_audit.gap_entries == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")
    ]
    assert not hasattr(_evidence(outcome).requirement_audit, "warnings")
    assert _hard_facts(outcome).requirement_audit_missing is True
    assert _kernel_state(outcome).objective_gap_signature["requirements"] == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")
    ]


def test_run_omits_empty_requirement_and_truth_witness_carriers(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-empty-evidence", "objective": "Check empty evidence carrier transport"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-empty-evidence",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            required_requirement_ids=[],
            requirement_audit=None,
            truth_claims=None,
            stuck_declaration=None,
        ),
    )

    assert _evidence(outcome).requirement_audit is None
    assert _evidence(outcome).truth_claims is None

    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_transition(outcome),
        stop_contract=replace(
            _sample_stop_contract(),
            required_requirement_ids=[],
            requirement_audit=None,
            truth_claims=None,
            stuck_declaration=None,
        ),
        challenge_coverage_required=True,
        required_requirement_ids=[],
    )

    assert response["requirement_audit_report"] is None
    assert response["truth_claims_report"] is None
    assert response["requirement_audit_diagnostics"] == []
    assert response["truth_claims_diagnostics"] == []
    assert response["requirement_audit_gap"] is False
    assert response["truth_claims_gap"] is False


def test_run_omits_whole_witness_bundle_when_no_witness_surface_survives(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-no-evidence-envelope", "objective": "Check empty evidence envelope transport"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-no-evidence-envelope",
        payload={"run_invariants": False},
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage=None,
            required_requirement_ids=[],
            requirement_audit=None,
            truth_claims=None,
            stuck_declaration=None,
        ),
    )

    assert outcome.witness is None

    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_transition(outcome),
        stop_contract=replace(
            _sample_stop_contract(),
            challenge_coverage=None,
            required_requirement_ids=[],
            requirement_audit=None,
            truth_claims=None,
            stuck_declaration=None,
        ),
        challenge_coverage_required=True,
        required_requirement_ids=[],
    )

    assert response["challenge_report"] is None
    assert response["invariant_report"] is None
    assert response["requirement_audit_report"] is None
    assert response["truth_claims_report"] is None


def test_run_omits_post_run_stop_attempt_signature_transport(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-signature", "objective": "Check stop attempt signature transport"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-signature",
        payload={},
        stop_contract=_sample_stop_contract(),
    )
    transition = _transition(outcome)

    assert not hasattr(outcome, "stop_attempt_signature")
    assert outcome.kernel.claims is _claims(outcome)
    assert not hasattr(outcome.kernel, "signature")
    assert _current_stop_attempt_signature(outcome) == {
        "challenge_shape": ["null_inputs:covered=True"],
        "witnessed_commands": [],
        "file_signal": ["src/app.py"],
    }
    assert not hasattr(transition, "stop_attempt_signature")
    assert transition.objective_gap_state is None
    assert _next_memory(transition).objective_gap_unchanged_attempts == 0


def test_run_returns_explicit_objective_gap_transition(kernel) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-transition", "objective": "Check objective gap transition embodiment"}
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-transition",
        payload={},
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
    )
    transition = _transition(outcome)

    assert not hasattr(outcome, "objective_gap_state")
    assert not hasattr(outcome, "objective_gap_unchanged_attempts")
    assert transition.objective_gap_state == "observed"
    assert _next_memory(transition).objective_gap_unchanged_attempts == 1
    assert not hasattr(_claims(outcome), "objective_gap_state")
    assert not hasattr(_claims(outcome), "stop_stage")


def test_response_payload_omits_outward_stop_attempt_signature() -> None:
    outcome = _with_memory(
        _with_current_stop_attempt_signature(
            _sample_stop_outcome(),
            stop_attempt_signature={
                "challenge_shape": ["looped:covered=False"],
                "witnessed_commands": ["python -m pytest"],
                "file_signal": ["src/alt.py"],
            },
        ),
        previous_stop_signature=None,
    )

    response = StopPathRunner.response_payload(
        outcome=outcome,
        stop_contract=_sample_stop_contract(),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert "stop_attempt_signature" not in response
    assert response["loop_detected"] is False
    assert response["loop_similarity"] is None


def test_build_stop_path_transition_reduced_branch_reads_only_objective_gap_history() -> None:
    previous_signature = {"requirements": ["REQ-1:missing"], "challenges": ["null_inputs:missing"]}
    current_signature = {"challenges": ["null_inputs:missing"]}

    transition = _build_stop_path_transition(
        memory=MemoryState(
            previous_stop_signature=_sample_previous_stop_attempt_signature(),
            previous_objective_gap_signature=previous_signature,
            objective_gap_unchanged_attempts=2,
        ),
        current_objective_gap_signature=current_signature,
        session_status="failed_challenges",
        stuck_declared=False,
        stop_attempt_signature=_sample_stop_attempt_signature(),
    )

    assert transition.objective_gap_state == "reduced"
    assert _next_memory(transition).objective_gap_unchanged_attempts == 1


def test_build_stop_path_transition_expanded_branch_reads_only_objective_gap_history() -> None:
    previous_signature = {"requirements": ["R1:missing"]}
    current_signature = {"requirements": ["R1:missing", "R2:missing"]}

    transition = _build_stop_path_transition(
        memory=MemoryState(
            previous_stop_signature=_sample_previous_stop_attempt_signature(),
            previous_objective_gap_signature=previous_signature,
            objective_gap_unchanged_attempts=2,
        ),
        current_objective_gap_signature=current_signature,
        session_status="failed_requirements",
        stuck_declared=False,
        stop_attempt_signature=_sample_stop_attempt_signature(),
    )

    assert transition.objective_gap_state == "expanded"
    assert _next_memory(transition).objective_gap_unchanged_attempts == 1


def test_build_stop_path_transition_substituted_branch_reads_only_objective_gap_history() -> None:
    previous_signature = {"requirements": ["R1:missing"]}
    current_signature = {"requirements": ["R1:fail_declared"]}

    transition = _build_stop_path_transition(
        memory=MemoryState(
            previous_stop_signature=_sample_previous_stop_attempt_signature(),
            previous_objective_gap_signature=previous_signature,
            objective_gap_unchanged_attempts=2,
        ),
        current_objective_gap_signature=current_signature,
        session_status="failed_requirements",
        stuck_declared=False,
        stop_attempt_signature=_sample_stop_attempt_signature(),
    )

    assert transition.objective_gap_state == "substituted"
    assert _next_memory(transition).objective_gap_unchanged_attempts == 1


def test_build_stop_path_transition_completed_branch_resets_memory() -> None:
    previous_signature = {"challenges": ["null_inputs:missing"]}

    transition = _build_stop_path_transition(
        memory=MemoryState(
            previous_stop_signature=_sample_previous_stop_attempt_signature(),
            previous_objective_gap_signature=previous_signature,
            objective_gap_unchanged_attempts=2,
        ),
        current_objective_gap_signature={},
        session_status="completed",
        stuck_declared=False,
        stop_attempt_signature=_sample_stop_attempt_signature(),
    )

    assert transition.objective_gap_state is None
    assert _next_memory(transition).objective_gap_unchanged_attempts == 0


def test_build_stop_path_transition_stuck_branch_resets_memory() -> None:
    signature = {"truth_claims": ["modified_files:unverified"]}

    transition = _build_stop_path_transition(
        memory=MemoryState(
            previous_stop_signature=_sample_previous_stop_attempt_signature(),
            previous_objective_gap_signature=signature,
            objective_gap_unchanged_attempts=2,
        ),
        current_objective_gap_signature=signature,
        session_status="failed_requirements",
        stuck_declared=True,
        stop_attempt_signature=_sample_stop_attempt_signature(),
    )

    assert transition.objective_gap_state is None
    assert _next_memory(transition).objective_gap_unchanged_attempts == 0


def test_run_omits_post_run_truth_claims_diagnostics(kernel, monkeypatch) -> None:
    kernel.on_session_start(
        {"session_id": "sess-stop-run-truth-diagnostics", "objective": "Check truth diagnostics transport"}
    )
    monkeypatch.setattr(
        kernel.stop_path,
        "_session_changed_files_since_baseline",
        lambda **_: ([], None),
    )

    outcome = kernel.stop_path.run(
        session_id="sess-stop-run-truth-diagnostics",
        payload={},
        stop_contract=replace(
            _sample_stop_contract(),
            truth_claims={"modified_files": ["src/app.py"]},
            stuck_declaration=None,
        ),
    )

    assert _evidence(outcome).truth_claims.report == {
        "ok": False,
        "modified_files_claimed": ["src/app.py"],
        "modified_files_verified": [],
        "modified_files_unverified": ["src/app.py"],
        "modified_files_uncheckable": [],
        "tests_ran_claimed": [],
        "tests_ran_verified": [],
        "tests_ran_unverified": [],
        "tests_ran_uncheckable": [],
        "diagnostics": [
            {
                "evidence_found": ["src/app.py"],
                "evidence_expected": ["src/app.py"],
                "gap_description": "Some claimed modified files were not observed in the session-scoped file delta.",
                "gap_characterization": "execution_gap",
                "distance_signal": "moderate",
            }
        ],
        "errors": ["truth_claims.modified_files not observed in repository changes: src/app.py"],
        "warnings": [],
    }
    assert _evidence(outcome).truth_claims.gap_entries == [
        ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
    ]
    assert not hasattr(_evidence(outcome).truth_claims, "gap")
    assert not hasattr(_evidence(outcome).truth_claims, "diagnostics")
    assert not hasattr(_evidence(outcome).truth_claims, "warnings")
    assert _kernel_state(outcome).objective_gap_signature["truth_claims"] == [
        ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
    ]


def test_response_payload_serializes_typed_requirement_and_truth_gap_entries() -> None:
    outcome = _sample_stop_outcome()
    _evidence(outcome).requirement_audit = StopPathRequirementAuditEvidence(
        report={
            "ok": False,
            "errors": [],
            "missing_required_ids": [],
            "item_count": 1,
            "pass_count": 0,
            "fail_count": 1,
            "diagnostics": [],
        },
        gap_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="fail_declared")],
    )
    _evidence(outcome).truth_claims = StopPathTruthClaimsEvidence(
        report={
            "ok": False,
            "modified_files_claimed": ["src/app.py"],
            "modified_files_verified": [],
            "modified_files_unverified": ["src/app.py"],
            "modified_files_uncheckable": [],
            "tests_ran_claimed": [],
            "tests_ran_verified": [],
            "tests_ran_unverified": [],
            "tests_ran_uncheckable": [],
            "diagnostics": [],
            "errors": ["truth_claims.modified_files not observed in repository changes: src/app.py"],
            "warnings": [],
        },
        gap_entries=[
            ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
        ],
    )

    response = StopPathRunner.response_payload(
        outcome=outcome,
        stop_contract=_sample_stop_contract(),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )

    assert response["requirement_audit_report"]["gap_entries"] == ["REQ-1:fail_declared"]
    assert response["truth_claims_report"]["gap_entries"] == ["modified_files:src/app.py:unverified"]


def test_response_payload_derives_challenge_diagnostics_from_report_without_internal_duplication() -> None:
    outcome = _sample_stop_outcome()
    _evidence(outcome).challenge_report = StopPathChallengeEvidence(
        results=[ChallengeCoverage(category="null_inputs", covered=False, evidence={})],
        diagnostics=[
            {
                "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
                "gap_entries": [ObjectiveGapEntry(namespace="null_inputs", gap_kind="missing")],
            }
        ],
    )
    _evidence(outcome).requirement_audit = StopPathRequirementAuditEvidence(
        report={"ok": True, "item_count": 0},
    )
    _evidence(outcome).truth_claims = StopPathTruthClaimsEvidence(
        report={"ok": True},
    )
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [],
        "challenges": [ObjectiveGapEntry(namespace="null_inputs", gap_kind="missing")],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).challenge_ok = False
    _hard_facts(outcome).requirements_gate_gap = False
    _hard_facts(outcome).stuck_declared = False

    response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        active_challenge_categories=["null_inputs"],
        custom_challenge_paths=["custom/checks.py"],
        required_requirement_ids=[],
    )
    metadata = StopPathRunner.close_session_metadata(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=replace(_sample_stop_contract(), stuck_declaration=None),
        challenge_coverage_required=True,
        required_requirement_ids=[],
        required_requirement_ids_source="none",
        git_snapshot=None,
        executive_signature=None,
        executive_record=None,
    )

    assert not hasattr(_evidence(outcome).challenge_report, "gap_entries")
    assert not hasattr(_evidence(outcome).challenge_report, "missing_categories")
    assert not hasattr(_evidence(outcome).challenge_report, "unverified_categories")
    assert not hasattr(_evidence(outcome).challenge_report, "uncheckable_categories")
    assert not hasattr(_evidence(outcome).challenge_report, "ok")
    assert not hasattr(_evidence(outcome).challenge_report, "active_categories")
    assert not hasattr(_evidence(outcome).challenge_report, "custom_paths")
    assert not hasattr(_evidence(outcome).challenge_report, "config_warnings")
    assert response["challenge_diagnostics"] == [
        {
            "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
            "gap_entries": ["null_inputs:missing"],
        }
    ]
    assert response["challenge_report"]["active_categories"] == ["null_inputs"]
    assert response["challenge_report"]["custom_paths"] == ["custom/checks.py"]
    assert response["challenge_report"]["config_warnings"] == [
        "Built-in challenge categories missing from active set: boundary_values, error_handling, graveyard_regression"
    ]
    assert response["challenge_report"]["gap_entries"] == ["null_inputs:missing"]
    assert response["challenge_report"]["missing_categories"] == ["null_inputs"]
    assert response["challenge_report"]["unverified_categories"] == []
    assert response["challenge_report"]["uncheckable_categories"] == []
    assert response["challenge_report"]["ok"] is False
    assert metadata["challenge_diagnostics"] == response["challenge_diagnostics"]
    assert metadata["challenge_unverified_categories"] == []
    assert metadata["challenge_uncheckable_categories"] == []
    assert response["repair_targets"] == [
        {
            "kind": "challenge_coverage",
            "gap_kind": "missing",
            "message": "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs.",
            "categories": ["null_inputs"],
        }
    ]


def test_response_payload_reads_explicit_canonical_claims_without_local_rederivation() -> None:
    claims = _make_claims(
        session_status="failed_requirements",
    )
    action = ControlAction(recommend_revert=True, stop_stage="halt")
    transition = _with_transition(
        _sample_stop_transition(),
        objective_gap_state="terminal_identical_gap",
        objective_gap_unchanged_attempts=3,
    )

    response = StopPathRunner.response_payload(
        outcome=_sample_stop_outcome(),
        transition=transition,
        stop_contract=_sample_stop_contract(),
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
        claims=claims,
        action=action,
    )

    assert response["session_status"] == "failed_requirements"
    assert response["enforcement_pass"] is False
    assert response["feedback_mode"] == "reconsider_approach"
    assert response["terminate_session"] is True
    assert response["stop_stage"] == "halt"
    assert response["objective_gap_state"] == "terminal_identical_gap"
    assert "objective_gap_unchanged_attempts" not in response
    assert response["objective_gap_reason"] == (
        "Unresolved objective gap is identical across 3+ failed stops; bounded terminal control is triggered because the same gap remains unresolved."
    )
    assert response["recommend_revert"] is True
    assert response["proceed"] is False
    assert response["repair_targets"] == []


def test_response_payload_reads_invalid_shape_missing_flag_from_hard_facts() -> None:
    outcome = _sample_stop_outcome()
    _evidence(outcome).challenge_report = None
    _kernel_state(outcome).objective_gap_signature = {
        "contract": [],
        "challenges": [ObjectiveGapEntry(namespace="__all__", gap_kind="invalid_shape")],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }
    _hard_facts(outcome).challenge_ok = None
    _hard_facts(outcome).missing_challenge_coverage = True
    stop_contract = replace(_sample_stop_contract(), challenge_coverage=["not", "a", "mapping"])  # type: ignore[arg-type]

    required_response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        challenge_coverage_required=True,
        required_requirement_ids=["REQ-1"],
    )
    optional_response = StopPathRunner.response_payload(
        outcome=outcome,
        transition=_sample_stop_transition(),
        stop_contract=stop_contract,
        challenge_coverage_required=False,
        required_requirement_ids=["REQ-1"],
    )

    assert required_response["challenge_coverage_missing"] is True
    assert optional_response["challenge_coverage_missing"] is True


def test_build_repair_targets_covers_current_kernel_gap_taxonomy() -> None:
    challenge_report = StopPathChallengeEvidence(
        results=[
            ChallengeCoverage(category="null_inputs", covered=False, evidence={}),
            ChallengeCoverage(
                category="boundary_values",
                covered=False,
                evidence={"verification": {"status": "unverified"}},
            ),
            ChallengeCoverage(
                category="error_handling",
                covered=False,
                evidence={"verification": {"status": "uncheckable"}},
            ),
            ChallengeCoverage(category="graveyard_regression", covered=True, evidence={}),
        ],
        diagnostics=[
            {
                "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
            }
        ],
    )
    invariant_report = StopPathInvariantEvidence(
        results=[
            InvariantCaseResult(
                test_path="tests/invariants/test_example.py",
                status="fail",
                duration_ms=12,
                stdout="",
                stderr="assert False",
            )
        ],
        diagnostics=[
            {
                "gap_description": "Invariant 'tests/invariants/test_example.py' failed.",
            }
        ],
    )
    repair_targets = _build_repair_targets(
        stop_stage="repair",
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
        contract_diagnostic={"gap_description": "Completion was claimed without machine-readable stop evidence."},
        objective_gap_signature={
            "contract": [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")],
            "challenges": [
                ObjectiveGapEntry(namespace="__all__", gap_kind="invalid_shape"),
                ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered"),
                ObjectiveGapEntry(namespace="boundary_values", gap_kind="unverified"),
                ObjectiveGapEntry(namespace="error_handling", gap_kind="uncheckable"),
            ],
            "requirements": [
                ObjectiveGapEntry(namespace="__audit__", gap_kind="invalid_shape"),
                ObjectiveGapEntry(namespace="__audit__", gap_kind="incomplete"),
                ObjectiveGapEntry(namespace="__item_0__", gap_kind="missing"),
                ObjectiveGapEntry(namespace="BUGFIX", gap_kind="missing"),
                ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_missing"),
                ObjectiveGapEntry(namespace="DOCS", gap_kind="evidence_unverified"),
                ObjectiveGapEntry(namespace="REQF", gap_kind="fail_declared"),
                ObjectiveGapEntry(namespace="REQG", gap_kind="gap_missing"),
                ObjectiveGapEntry(namespace="REQS", gap_kind="status_invalid"),
                ObjectiveGapEntry(namespace="REQD", gap_kind="duplicate_id"),
            ],
            "truth_claims": [
                ObjectiveGapEntry(namespace="__truth_claims__", gap_kind="invalid_shape"),
                ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified"),
                ObjectiveGapEntry(namespace="tests_ran", detail="python -m pytest -q", gap_kind="uncheckable"),
            ],
            "invariants": [ObjectiveGapEntry(namespace="tests/invariants/test_example.py", gap_kind="failed")],
        },
        challenge_report=challenge_report,
        challenge_diagnostics=challenge_report.diagnostics,
        requirement_audit=StopPathRequirementAuditEvidence(
            report={
                "ok": False,
                "diagnostics": [
                    {
                        "gap_description": "Requirement audit reported gaps: invalid shape, missing ids, and unverifiable evidence."
                    }
                ],
            },
        ),
        truth_claims=StopPathTruthClaimsEvidence(
            report={
                "ok": False,
                "diagnostics": [
                    {
                        "gap_description": "Truth claims reported gaps: modified_files and tests_ran are not fully verifiable."
                    }
                ],
            },
        ),
        invariant_report=invariant_report,
    )

    messages = [item["message"] for item in repair_targets]
    assert repair_targets[0]["contract_kind"] == "structured_stop"
    assert "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON." in messages
    assert "Use a `challenge_coverage` object keyed by the active challenge categories, not a collapsed or invalid shape." in messages
    assert "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs." in messages
    assert "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for: boundary_values." in messages
    assert "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for: error_handling." in messages
    assert "Use a `requirement_audit` object with an `items` list of requirement entries, not an invalid payload shape." in messages
    assert "Set `requirement_audit.completeness_verdict` to `pass` or `fail` so it matches the reported items truthfully." in messages
    assert "Add required `requirement_audit.items` for: BUGFIX." in messages
    assert "Add `evidence` arrays for passed `requirement_audit.items`: TEST." in messages
    assert "Replace unverifiable evidence for `requirement_audit.items`: DOCS." in messages
    assert "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: REQF." in messages
    assert "If these requirements remain `fail`, add truthful `gap` descriptions: REQG." in messages
    assert 'Use exact `status: "pass"` or `status: "fail"` for: REQS.' in messages
    assert "Use each requirement id only once in `requirement_audit.items`: REQD." in messages
    assert "Repair malformed `requirement_audit.items` entries so each item has a non-empty `id`, valid `status`, and the required supporting fields." in messages
    assert "Use a `truth_claims` object with supported fields such as `modified_files` and `tests_ran`." in messages
    assert "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files." in messages
    assert "Replace uncheckable `truth_claims` with checkable file or command claims, especially: tests_ran." in messages
    assert "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real." in messages
