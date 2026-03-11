from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class StopPathHardFacts:
    challenge_ok: bool | None
    invariant_ok: bool | None
    invariant_recommend_revert: bool
    missing_challenge_coverage: bool
    requirements_gate_gap: bool
    requirement_audit_missing: bool
    contract_gap_kind: str | None
    stuck_declared: bool

    @property
    def structured_stop_violation(self) -> bool: return self.contract_gap_kind is not None

    @property
    def strict_message_fallback_violation(self) -> bool: return self.contract_gap_kind == "strict_message_fallback_rejected"


@dataclass(slots=True)
class StopVerdict:
    session_status: str
    recommend_revert: bool
    stop_stage: str | None


def compute_stop_outcome(
    *,
    mode: str,
    fail_on_missing_challenge_coverage: bool,
    fail_on_requirement_audit_gap: bool,
    require_requirement_audit: bool,
    hard_facts: StopPathHardFacts,
    reconsider_required: bool = False,
    terminate_session: bool = False,
) -> StopVerdict:
    strict_mode = mode == "strict"
    strict_challenge_gate = strict_mode and fail_on_missing_challenge_coverage
    challenge_gate_violation = _challenge_gate_violation(
        strict_challenge_gate=strict_challenge_gate,
        missing_challenge_coverage=hard_facts.missing_challenge_coverage,
        challenge_ok=hard_facts.challenge_ok,
    )
    requirement_audit_violation = _requirement_audit_violation(
        strict_mode=strict_mode,
        fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
        requirements_gate_gap=hard_facts.requirements_gate_gap,
        requirement_audit_missing=hard_facts.requirement_audit_missing,
        require_requirement_audit=require_requirement_audit,
    )

    base_status = "completed"
    if hard_facts.invariant_ok is False:
        base_status = "failed_invariants"
    elif hard_facts.structured_stop_violation:
        base_status = "failed_stop_contract"
    elif requirement_audit_violation:
        base_status = "failed_requirements"
    elif hard_facts.challenge_ok is False:
        base_status = "failed_challenges"
    elif hard_facts.missing_challenge_coverage and strict_challenge_gate:
        base_status = "missing_challenge_coverage"

    if base_status != "completed" and hard_facts.stuck_declared:
        return StopVerdict(
            session_status="stuck",
            recommend_revert=False,
            stop_stage=None,
        )

    recommend_revert = bool(
        hard_facts.invariant_recommend_revert
        or challenge_gate_violation
        or requirement_audit_violation
        or (strict_mode and hard_facts.structured_stop_violation)
    )
    stop_stage = _stop_stage(
        base_status=base_status,
        reconsider_required=reconsider_required,
        terminate_session=terminate_session,
    )
    return StopVerdict(
        session_status=base_status,
        recommend_revert=recommend_revert,
        stop_stage=stop_stage,
    )


def _challenge_gate_violation(
    *,
    strict_challenge_gate: bool,
    missing_challenge_coverage: bool,
    challenge_ok: bool | None,
) -> bool:
    return strict_challenge_gate and (missing_challenge_coverage or challenge_ok is False)


def _requirement_audit_violation(
    *,
    strict_mode: bool,
    fail_on_requirement_audit_gap: bool,
    requirements_gate_gap: bool,
    requirement_audit_missing: bool,
    require_requirement_audit: bool,
) -> bool:
    return bool(
        strict_mode
        and fail_on_requirement_audit_gap
        and (requirements_gate_gap or (requirement_audit_missing and require_requirement_audit))
    )


def _stop_stage(
    *,
    base_status: str,
    reconsider_required: bool,
    terminate_session: bool,
) -> str | None:
    if base_status == "completed":
        return None
    if terminate_session:
        return "halt"
    if reconsider_required:
        return "reorient"
    return "repair"
