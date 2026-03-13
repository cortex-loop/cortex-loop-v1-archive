from __future__ import annotations

import pytest

from cortex.stop_policy import (
    ControlAction,
    StopBoundaryVerdict,
    StopPathHardFacts,
    compute_stop_boundary_verdict,
    compute_stop_control_posture,
    compute_stop_outcome,
)


def _derived_proceed(verdict: object) -> bool:
    return bool(
        getattr(verdict, "session_status") != "stuck"
        and not getattr(verdict, "recommend_revert")
        and getattr(verdict, "stop_stage") != "halt"
    )


def _derived_feedback_mode(verdict: object) -> str:
    if getattr(verdict, "session_status") == "stuck":
        return "stuck"
    if getattr(verdict, "stop_stage") in {"reorient", "halt"}:
        return "reconsider_approach"
    return "normal"


def _sample_hard_facts(**changes: object) -> StopPathHardFacts:
    facts = StopPathHardFacts(
        challenge_ok=True,
        invariant_ok=True,
        invariant_recommend_revert=False,
        missing_challenge_coverage=False,
        requirements_gate_gap=False,
        requirement_audit_missing=False,
        contract_gap_kind=None,
        stuck_declared=False,
    )
    for key, value in changes.items():
        setattr(facts, key, value)
    return facts


def test_compute_stop_boundary_verdict_is_control_free() -> None:
    boundary_verdict = compute_stop_boundary_verdict(
        hard_facts=_sample_hard_facts(contract_gap_kind="missing_structured_stop_fields"),
    )

    assert boundary_verdict.session_status == "failed_stop_contract"
    assert not hasattr(boundary_verdict, "recommend_revert")
    assert not hasattr(boundary_verdict, "stop_stage")


def test_compute_stop_boundary_verdict_accepts_only_explicit_hard_facts() -> None:
    with pytest.raises(TypeError):
        compute_stop_boundary_verdict(  # type: ignore[call-arg]
            mode="strict",
            hard_facts=_sample_hard_facts(),
        )


@pytest.mark.parametrize(
    ("hard_fact_changes", "expected_status"),
    [
        ({}, "completed"),
        ({"invariant_ok": False}, "failed_invariants"),
        ({"contract_gap_kind": "missing_structured_stop_fields"}, "failed_stop_contract"),
        ({"requirements_boundary_failure": True}, "failed_requirements"),
        ({"challenge_boundary_status": "failed_challenges"}, "failed_challenges"),
        ({"challenge_boundary_status": "missing_challenge_coverage"}, "missing_challenge_coverage"),
        (
            {
                "requirements_boundary_failure": True,
                "stuck_declared": True,
            },
            "stuck",
        ),
    ],
)
def test_compute_stop_boundary_verdict_is_deterministic_on_explicit_hard_facts(
    hard_fact_changes: dict[str, object],
    expected_status: str,
) -> None:
    left = compute_stop_boundary_verdict(
        hard_facts=_sample_hard_facts(**hard_fact_changes),
    )
    right = compute_stop_boundary_verdict(
        hard_facts=_sample_hard_facts(**hard_fact_changes),
    )

    assert left == right == StopBoundaryVerdict(session_status=expected_status)


def test_compute_stop_control_posture_uses_boundary_verdict_for_control_projection() -> None:
    action = compute_stop_control_posture(
        boundary_verdict=StopBoundaryVerdict(session_status="failed_stop_contract"),
        mode="advisory",
        fail_on_missing_challenge_coverage=False,
        fail_on_requirement_audit_gap=False,
        require_requirement_audit=False,
        hard_facts=_sample_hard_facts(contract_gap_kind="missing_structured_stop_fields"),
    )

    assert action == ControlAction(
        recommend_revert=False,
        stop_stage="repair",
    )


def test_compute_stop_outcome_blocks_on_strict_structured_violation() -> None:
    verdict = compute_stop_outcome(
        mode="strict",
        fail_on_missing_challenge_coverage=False,
        fail_on_requirement_audit_gap=False,
        require_requirement_audit=False,
        hard_facts=_sample_hard_facts(contract_gap_kind="missing_structured_stop_fields"),
    )
    assert verdict.session_status == "failed_stop_contract"
    assert verdict.recommend_revert is True
    assert _derived_proceed(verdict) is False
    assert _derived_feedback_mode(verdict) == "normal"
    assert verdict.stop_stage == "repair"
    assert not hasattr(verdict, "feedback_mode")
    assert not hasattr(verdict, "terminate_session")


def test_compute_stop_outcome_respects_advisory_mode_for_structured_violation() -> None:
    verdict = compute_stop_outcome(
        mode="advisory",
        fail_on_missing_challenge_coverage=False,
        fail_on_requirement_audit_gap=False,
        require_requirement_audit=False,
        hard_facts=_sample_hard_facts(contract_gap_kind="missing_structured_stop_fields"),
    )
    assert verdict.session_status == "failed_stop_contract"
    assert verdict.recommend_revert is False
    assert _derived_proceed(verdict) is True
    assert _derived_feedback_mode(verdict) == "normal"
    assert verdict.stop_stage == "repair"
    assert not hasattr(verdict, "feedback_mode")
    assert not hasattr(verdict, "proceed")
    assert not hasattr(verdict, "terminate_session")


def test_compute_stop_outcome_is_pure_and_rejects_payload_arguments() -> None:
    try:
        compute_stop_outcome(  # type: ignore[call-arg]
            mode="strict",
            fail_on_missing_challenge_coverage=False,
            fail_on_requirement_audit_gap=False,
            require_requirement_audit=False,
            hard_facts=_sample_hard_facts(),
            payload={"challenge_coverage": {"null_inputs": True}},
        )
        raise AssertionError("expected TypeError for unexpected payload argument")
    except TypeError:
        pass


def test_compute_stop_outcome_marks_failed_challenges_without_parsing_payload_shape() -> None:
    verdict = compute_stop_outcome(
        mode="strict",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=False,
        require_requirement_audit=False,
        hard_facts=_sample_hard_facts(challenge_ok=False),
    )
    assert verdict.session_status == "failed_challenges"
    assert verdict.recommend_revert is True
    assert _derived_proceed(verdict) is False
    assert _derived_feedback_mode(verdict) == "normal"
    assert verdict.stop_stage == "repair"
    assert not hasattr(verdict, "feedback_mode")
    assert not hasattr(verdict, "terminate_session")


def test_compute_stop_outcome_marks_reconsider_feedback_mode_from_reconsider_required() -> None:
    verdict = compute_stop_outcome(
        mode="strict",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=False,
        require_requirement_audit=False,
        hard_facts=_sample_hard_facts(challenge_ok=False),
        reconsider_required=True,
    )
    assert verdict.session_status == "failed_challenges"
    assert verdict.recommend_revert is True
    assert _derived_proceed(verdict) is False
    assert _derived_feedback_mode(verdict) == "reconsider_approach"
    assert verdict.stop_stage == "reorient"
    assert not hasattr(verdict, "feedback_mode")
    assert not hasattr(verdict, "terminate_session")


def test_compute_stop_outcome_terminate_session_blocks_even_without_revert_signal() -> None:
    verdict = compute_stop_outcome(
        mode="advisory",
        fail_on_missing_challenge_coverage=False,
        fail_on_requirement_audit_gap=False,
        require_requirement_audit=False,
        hard_facts=_sample_hard_facts(contract_gap_kind="missing_structured_stop_fields"),
        reconsider_required=True,
        terminate_session=True,
    )
    assert verdict.session_status == "failed_stop_contract"
    assert verdict.recommend_revert is False
    assert _derived_proceed(verdict) is False
    assert _derived_feedback_mode(verdict) == "reconsider_approach"
    assert verdict.stop_stage == "halt"
    assert not hasattr(verdict, "feedback_mode")
    assert not hasattr(verdict, "terminate_session")


def test_compute_stop_outcome_promotes_stuck_to_session_verdict() -> None:
    verdict = compute_stop_outcome(
        mode="strict",
        fail_on_missing_challenge_coverage=False,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        hard_facts=_sample_hard_facts(
            requirements_gate_gap=True,
            stuck_declared=True,
        ),
    )
    assert verdict.session_status == "stuck"
    assert verdict.recommend_revert is False
    assert _derived_proceed(verdict) is False
    assert _derived_feedback_mode(verdict) == "stuck"
    assert verdict.stop_stage is None
    assert not hasattr(verdict, "feedback_mode")
    assert not hasattr(verdict, "terminate_session")


@pytest.mark.parametrize(
    (
        "mode",
        "fail_on_missing_challenge_coverage",
        "fail_on_requirement_audit_gap",
        "require_requirement_audit",
        "hard_fact_changes",
        "reconsider_required",
        "terminate_session",
        "expected_status",
        "expected_recommend_revert",
        "expected_stop_stage",
        "expected_proceed",
        "expected_feedback_mode",
    ),
    [
        (
            "advisory",
            False,
            False,
            False,
            {},
            False,
            False,
            "completed",
            False,
            None,
            True,
            "normal",
        ),
        (
            "advisory",
            False,
            False,
            False,
            {"invariant_ok": False, "invariant_recommend_revert": True},
            False,
            False,
            "failed_invariants",
            True,
            "repair",
            False,
            "normal",
        ),
        (
            "strict",
            False,
            False,
            False,
            {"contract_gap_kind": "missing_structured_stop_fields"},
            False,
            False,
            "failed_stop_contract",
            True,
            "repair",
            False,
            "normal",
        ),
        (
            "strict",
            False,
            True,
            False,
            {"requirements_gate_gap": True},
            False,
            False,
            "failed_requirements",
            True,
            "repair",
            False,
            "normal",
        ),
        (
            "strict",
            False,
            True,
            True,
            {"requirement_audit_missing": True},
            False,
            False,
            "failed_requirements",
            True,
            "repair",
            False,
            "normal",
        ),
        (
            "advisory",
            False,
            True,
            False,
            {"requirements_gate_gap": True},
            False,
            False,
            "completed",
            False,
            None,
            True,
            "normal",
        ),
        (
            "strict",
            True,
            False,
            False,
            {"challenge_ok": False},
            False,
            False,
            "failed_challenges",
            True,
            "repair",
            False,
            "normal",
        ),
        (
            "strict",
            True,
            False,
            False,
            {"challenge_ok": True, "missing_challenge_coverage": True},
            False,
            False,
            "missing_challenge_coverage",
            True,
            "repair",
            False,
            "normal",
        ),
        (
            "advisory",
            True,
            False,
            False,
            {"challenge_ok": True, "missing_challenge_coverage": True},
            False,
            False,
            "completed",
            False,
            None,
            True,
            "normal",
        ),
        (
            "strict",
            True,
            False,
            False,
            {"challenge_ok": False},
            True,
            False,
            "failed_challenges",
            True,
            "reorient",
            False,
            "reconsider_approach",
        ),
        (
            "strict",
            True,
            False,
            False,
            {"challenge_ok": False},
            True,
            True,
            "failed_challenges",
            True,
            "halt",
            False,
            "reconsider_approach",
        ),
        (
            "strict",
            False,
            True,
            True,
            {"requirements_gate_gap": True, "stuck_declared": True},
            False,
            False,
            "stuck",
            False,
            None,
            False,
            "stuck",
        ),
    ],
)
def test_compute_stop_outcome_embodied_control_law_is_explicit_over_policy_inputs_and_hard_facts(
    mode: str,
    fail_on_missing_challenge_coverage: bool,
    fail_on_requirement_audit_gap: bool,
    require_requirement_audit: bool,
    hard_fact_changes: dict[str, object],
    reconsider_required: bool,
    terminate_session: bool,
    expected_status: str,
    expected_recommend_revert: bool,
    expected_stop_stage: str | None,
    expected_proceed: bool,
    expected_feedback_mode: str,
) -> None:
    verdict = compute_stop_outcome(
        mode=mode,
        fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
        fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
        require_requirement_audit=require_requirement_audit,
        hard_facts=_sample_hard_facts(**hard_fact_changes),
        reconsider_required=reconsider_required,
        terminate_session=terminate_session,
    )

    assert verdict.session_status == expected_status
    assert verdict.recommend_revert is expected_recommend_revert
    assert verdict.stop_stage == expected_stop_stage
    assert _derived_proceed(verdict) is expected_proceed
    assert _derived_feedback_mode(verdict) == expected_feedback_mode


def test_compute_stop_outcome_returns_identical_verdicts_for_identical_explicit_inputs() -> None:
    left = compute_stop_outcome(
        mode="strict",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        hard_facts=_sample_hard_facts(
            challenge_ok=True,
            invariant_ok=False,
            invariant_recommend_revert=True,
            missing_challenge_coverage=True,
            requirements_gate_gap=True,
            requirement_audit_missing=True,
            contract_gap_kind="strict_message_fallback_rejected",
        ),
        reconsider_required=True,
        terminate_session=False,
    )
    right = compute_stop_outcome(
        mode="strict",
        fail_on_missing_challenge_coverage=True,
        fail_on_requirement_audit_gap=True,
        require_requirement_audit=True,
        hard_facts=_sample_hard_facts(
            challenge_ok=True,
            invariant_ok=False,
            invariant_recommend_revert=True,
            missing_challenge_coverage=True,
            requirements_gate_gap=True,
            requirement_audit_missing=True,
            contract_gap_kind="strict_message_fallback_rejected",
        ),
        reconsider_required=True,
        terminate_session=False,
    )

    assert left == right
