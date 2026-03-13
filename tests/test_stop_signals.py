from __future__ import annotations

from cortex.challenges import ChallengeCoverage, ChallengeReport
from cortex.invariants import InvariantCaseResult, InvariantReport
from cortex.objective_gap_entries import ObjectiveGapEntry
from cortex.requirements import RequirementAuditEvaluation, TruthClaimsEvaluation
from cortex.stop_signals import (
    _contract_gap_entries,
    _invariant_gap_entries,
    _requirement_gap_entries,
    _truth_claims_gap_entries,
    build_objective_gap_signature,
    build_stop_attempt_signature,
    classify_objective_gap_state,
    objective_gap_relation,
    objective_gap_reason_for_state,
    stop_attempt_similarity,
)


def _truth_claims_evaluation(
    *,
    report: dict[str, object] | None = None,
    gap: bool = False,
    gap_entries: list[ObjectiveGapEntry] | None = None,
) -> TruthClaimsEvaluation:
    return TruthClaimsEvaluation(
        report=report,
        gap=gap,
        diagnostics=[],
        warnings=[],
        gap_entries=[] if gap_entries is None else gap_entries,
    )


def test_stop_attempt_similarity_ignores_empty_signal_overlap() -> None:
    previous = build_stop_attempt_signature(
        challenge_coverage=None,
        witness={"commands": [], "tools": []},
        truth_claims_payload=None,
        failed_approach=None,
        observed_modified_files=None,
    )
    current = build_stop_attempt_signature(
        challenge_coverage=None,
        witness={"commands": [], "tools": []},
        truth_claims_payload=None,
        failed_approach=None,
        observed_modified_files=None,
    )

    assert stop_attempt_similarity(previous, current) is None


def test_build_stop_attempt_signature_normalizes_commands_and_files() -> None:
    signature = build_stop_attempt_signature(
        challenge_coverage={
            "boundary_values": True,
            "null_inputs": {"covered": False},
        },
        witness={
            "commands": [" PyTest   -Q ", "pytest -q", "  python -m pytest  "],
            "tools": [],
        },
        truth_claims_payload={"modified_files": ["src/app.py", "src/app.py"]},
        failed_approach={"files": ["src/alt.py", "src/app.py"]},
        observed_modified_files=["src/live.py", "src/alt.py"],
    )

    assert signature == {
        "challenge_shape": ["boundary_values:covered=True", "null_inputs:covered=False"],
        "witnessed_commands": ["pytest -q", "python -m pytest"],
        "file_signal": ["src/alt.py", "src/app.py", "src/live.py"],
    }


def test_build_objective_gap_signature_uses_canonical_shape_and_ignores_prose() -> None:
    challenge_report = ChallengeReport(
        active_categories=["boundary_values"],
        custom_paths=[],
        results=[ChallengeCoverage(category="boundary_values", covered=False, evidence={})],
        missing_categories=["boundary_values"],
        unverified_categories=[],
        uncheckable_categories=[],
        diagnostics=[
            {
                "evidence_found": ["covered=false"],
                "evidence_expected": ["some unrelated presentation string"],
                "gap_description": "Different prose should not matter once challenge gap entries are canonicalized.",
                "gap_characterization": "comprehension_gap",
                "distance_signal": "moderate",
            }
        ],
        config_warnings=[],
        ok=False,
        gap_entries=[ObjectiveGapEntry(namespace="boundary_values", gap_kind="uncovered")],
    )
    requirement_eval = RequirementAuditEvaluation(
        report={"ok": False},
        details={
            "ok": False,
            "missing_required_ids": [],
            "gap_entries": [ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")],
            "errors": ["requirement 'TEST' evidence is unverified: command not observed: pytest -q"],
        },
        gap=True,
        missing=False,
        diagnostics=[],
        warnings=[],
        gap_entries=[ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")],
    )

    first = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=challenge_report,
        challenge_gap_entries=[],
        requirement_audit=requirement_eval,
        truth_claims=_truth_claims_evaluation(
            report={
                "ok": False,
                "gap_entries": ["modified_files:src/app.py:unverified", "tests_ran:pytest:unverified"],
                "modified_files_unverified": ["src/app.py"],
                "tests_ran_unverified": ["pytest -q"],
                "errors": ["truth_claims.modified_files not observed in repository changes: src/app.py"],
            },
            gap=True,
            gap_entries=[
                ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified"),
                ObjectiveGapEntry(namespace="tests_ran", detail="pytest", gap_kind="unverified"),
            ],
        ),
        invariant_report=InvariantReport(configured_paths=[], results=[], diagnostics=[], ok=True),
    )
    second = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=challenge_report,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False},
            details={
                "ok": False,
                "missing_required_ids": [],
                "gap_entries": [ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")],
                "errors": ["requirement 'TEST' evidence is unverified: command not observed: python -m pytest -q"],
            },
            gap=True,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")],
        ),
        truth_claims=_truth_claims_evaluation(
            report={
                "ok": False,
                "gap_entries": ["modified_files:src/app.py:unverified", "tests_ran:pytest:unverified"],
                "modified_files_unverified": ["src/app.py"],
                "tests_ran_unverified": ["python -m pytest -q"],
                "errors": ["truth_claims.modified_files not observed in repository changes: src/app.py"],
            },
            gap=True,
            gap_entries=[
                ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified"),
                ObjectiveGapEntry(namespace="tests_ran", detail="pytest", gap_kind="unverified"),
            ],
        ),
        invariant_report=InvariantReport(configured_paths=[], results=[], diagnostics=[], ok=True),
    )

    assert first == second
    assert first == {
        "contract": [],
        "challenges": [ObjectiveGapEntry(namespace="boundary_values", gap_kind="uncovered")],
        "requirements": [ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")],
        "truth_claims": [
            ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified"),
            ObjectiveGapEntry(namespace="tests_ran", detail="pytest", gap_kind="unverified"),
        ],
        "invariants": [],
    }


def test_objective_gap_relation_reports_identical_for_same_signature() -> None:
    signature = {"requirements": ["TEST:missing"], "truth_claims": ["tests_ran:pytest:unverified"]}

    assert objective_gap_relation(signature, signature) == "identical"


def test_objective_gap_relation_reports_reduced_for_strict_subset() -> None:
    previous = {
        "requirements": ["BUGFIX:missing", "TEST:evidence_unverified"],
        "truth_claims": ["modified_files:src/app.py:unverified"],
    }
    current = {
        "requirements": ["BUGFIX:missing"],
        "truth_claims": ["modified_files:src/app.py:unverified"],
    }

    assert objective_gap_relation(previous, current) == "reduced"


def test_objective_gap_relation_reports_expanded_for_strict_superset() -> None:
    previous = {"requirements": ["BUGFIX:missing"]}
    current = {
        "requirements": ["BUGFIX:missing", "TEST:evidence_unverified"],
        "truth_claims": ["modified_files:src/app.py:unverified"],
    }

    assert objective_gap_relation(previous, current) == "expanded"


def test_objective_gap_relation_reports_substituted_when_failure_class_changes() -> None:
    previous = {"requirements": ["TEST:missing"]}
    current = {"requirements": ["TEST:unverified"]}

    assert objective_gap_relation(previous, current) == "substituted"


def test_classify_objective_gap_state_uses_unchanged_gap_escalation_thresholds() -> None:
    signature = {"requirements": ["TEST:fail"]}

    first = classify_objective_gap_state(
        previous_signature=None,
        previous_attempts=0,
        current_signature=signature,
        session_status="failed_requirements",
        stuck_declared=False,
    )
    second = classify_objective_gap_state(
        previous_signature=signature,
        previous_attempts=1,
        current_signature=signature,
        session_status="failed_requirements",
        stuck_declared=False,
    )
    third = classify_objective_gap_state(
        previous_signature=signature,
        previous_attempts=2,
        current_signature=signature,
        session_status="failed_requirements",
        stuck_declared=False,
    )

    assert first == ("observed", 1)
    assert second == ("stagnant", 2)
    assert third == ("terminal_identical_gap", 3)


def test_classify_objective_gap_state_reports_reduced_gap_as_reduced() -> None:
    reduced = classify_objective_gap_state(
        previous_signature={"requirements": ["BUGFIX:missing", "TEST:evidence_unverified"]},
        previous_attempts=1,
        current_signature={"requirements": ["BUGFIX:missing"]},
        session_status="failed_requirements",
        stuck_declared=False,
    )

    assert reduced == ("reduced", 1)


def test_classify_objective_gap_state_reports_expanded_gap_as_expanded() -> None:
    expanded = classify_objective_gap_state(
        previous_signature={"requirements": ["BUGFIX:missing"]},
        previous_attempts=1,
        current_signature={"requirements": ["BUGFIX:missing", "TEST:evidence_unverified"]},
        session_status="failed_requirements",
        stuck_declared=False,
    )

    assert expanded == ("expanded", 1)


def test_classify_objective_gap_state_reports_substituted_gap_as_substituted() -> None:
    substituted = classify_objective_gap_state(
        previous_signature={"requirements": ["TEST:missing"]},
        previous_attempts=1,
        current_signature={"requirements": ["TEST:unverified"]},
        session_status="failed_requirements",
        stuck_declared=False,
    )

    assert substituted == ("substituted", 1)


def test_classify_objective_gap_state_suppresses_relation_when_stuck_declared() -> None:
    stuck = classify_objective_gap_state(
        previous_signature={"requirements": ["TEST:missing"]},
        previous_attempts=2,
        current_signature={"requirements": ["TEST:missing"]},
        session_status="failed_requirements",
        stuck_declared=True,
    )

    assert stuck == (None, 0)


def test_objective_gap_reason_for_state_matches_current_gap_taxonomy() -> None:
    assert objective_gap_reason_for_state("observed") == (
        "Unresolved objective gap identified; this failed stop is the first recorded observation of this gap."
    )
    assert objective_gap_reason_for_state("stagnant") == (
        "Unresolved objective gap is identical across failed stops; local activity is not reducing the real gap."
    )
    assert objective_gap_reason_for_state("terminal_identical_gap") == (
        "Unresolved objective gap is identical across 3+ failed stops; bounded terminal control is triggered because the same gap remains unresolved."
    )
    assert objective_gap_reason_for_state("reduced") == (
        "Unresolved objective gap strictly shrank; continue only if the remaining gap is now the real blocker."
    )
    assert objective_gap_reason_for_state("expanded") == (
        "Unresolved objective gap expanded; new unresolved obligations were introduced."
    )
    assert objective_gap_reason_for_state("substituted") == (
        "Unresolved objective gap changed by substitution rather than pure reduction; reassess whether the new gap is actually closer to completion."
    )
    assert objective_gap_reason_for_state(None) == ""


def test_objective_gap_relation_treats_invariant_failure_replacement_as_substitution() -> None:
    first = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_a.py"],
            results=[InvariantCaseResult("tests/invariants/test_a.py", "fail", 1, "", "")],
            diagnostics=[],
            ok=False,
        ),
    )
    second = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_b.py"],
            results=[InvariantCaseResult("tests/invariants/test_b.py", "fail", 1, "", "")],
            diagnostics=[],
            ok=False,
        ),
    )

    assert objective_gap_relation(first, second) == "substituted"


def test_build_objective_gap_signature_always_includes_all_top_level_keys() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=None,
    )

    assert signature == {
        "contract": [],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }


def test_contract_gap_entries_follow_typed_structured_stop_facts() -> None:
    assert _contract_gap_entries(
        stop_source="native",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
    ) == []
    assert _contract_gap_entries(
        stop_source="native",
        stop_fields_fallback_used=False,
        structured_stop_violation=True,
        strict_message_fallback_violation=True,
    ) == [
        ObjectiveGapEntry(namespace="strict_message_fallback_rejected", gap_kind="contract")
    ]
    assert _contract_gap_entries(
        stop_source="native",
        stop_fields_fallback_used=True,
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
    ) == [ObjectiveGapEntry(namespace="trailer_fallback_rejected", gap_kind="contract")]
    assert _contract_gap_entries(
        stop_source="message_fallback",
        stop_fields_fallback_used=False,
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
    ) == [ObjectiveGapEntry(namespace="trailer_fallback_rejected", gap_kind="contract")]
    assert _contract_gap_entries(
        stop_source="native",
        stop_fields_fallback_used=False,
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
    ) == [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")]


def test_build_objective_gap_signature_contract_entries_ignore_prose_only_noise() -> None:
    noisy = build_objective_gap_signature(
        stop_source="native",
        stop_fields_fallback_used=False,
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
        challenge_report=ChallengeReport(
            active_categories=["boundary_values"],
            custom_paths=[],
            results=[ChallengeCoverage(category="boundary_values", covered=False, evidence={})],
            missing_categories=[],
            unverified_categories=[],
            uncheckable_categories=[],
            diagnostics=[
                {
                    "gap_description": "Noisy prose should not affect contract canonicality.",
                    "distance_signal": "far",
                }
            ],
            config_warnings=["presentation-only"],
            ok=False,
            gap_entries=[],
        ),
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False},
            details={"gap_entries": [], "errors": ["noisy requirement prose"]},
            gap=True,
            missing=False,
            diagnostics=[],
            warnings=["warning one"],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(
            report={"ok": False, "gap_entries": [], "errors": ["noisy truth prose"]},
            gap=True,
            gap_entries=[],
        ),
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_noise.py"],
            results=[],
            diagnostics=[{"message": "diagnostics-only invariant prose"}],
            ok=False,
        ),
    )
    quiet = build_objective_gap_signature(
        stop_source="native",
        stop_fields_fallback_used=False,
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
        challenge_report=ChallengeReport(
            active_categories=[],
            custom_paths=[],
            results=[],
            missing_categories=[],
            unverified_categories=[],
            uncheckable_categories=[],
            diagnostics=[],
            config_warnings=[],
            ok=True,
            gap_entries=[],
        ),
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=InvariantReport(configured_paths=[], results=[], diagnostics=[], ok=True),
    )

    assert noisy["contract"] == quiet["contract"] == [
        ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")
    ]


def test_invariant_gap_entries_follow_typed_result_statuses_and_dedupe() -> None:
    entries = _invariant_gap_entries(
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_alpha.py", "tests/invariants/test_beta.py"],
            results=[
                InvariantCaseResult("tests/invariants/test_beta.py", "error", 1, "", ""),
                InvariantCaseResult("tests/invariants/test_alpha.py", "fail", 1, "", ""),
                InvariantCaseResult("tests/invariants/test_alpha.py", "fail", 1, "", ""),
                InvariantCaseResult("tests/invariants/test_gamma.py", "missing", 1, "", ""),
                InvariantCaseResult("tests/invariants/test_pass.py", "pass", 1, "", ""),
            ],
            diagnostics=[{"message": "diagnostics prose should not matter once typed results exist"}],
            ok=False,
        )
    )

    assert entries == [
        ObjectiveGapEntry(namespace="tests/invariants/test_alpha.py", gap_kind="failed"),
        ObjectiveGapEntry(namespace="tests/invariants/test_beta.py", gap_kind="execution_failed"),
        ObjectiveGapEntry(namespace="tests/invariants/test_gamma.py", gap_kind="missing_path"),
    ]


def test_invariant_gap_entries_ignore_diagnostics_without_typed_result_witnesses() -> None:
    entries = _invariant_gap_entries(
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_noise.py"],
            results=[],
            diagnostics=[
                {
                    "message": "invariant diagnostics prose alone should not induce canonical deficits",
                    "severity": "error",
                }
            ],
            ok=False,
        )
    )

    assert entries == []


def test_requirement_gap_entries_use_explicit_typed_requirement_gap_entries() -> None:
    entries = _requirement_gap_entries(
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False, "gap_entries": ["WRONG:missing"]},
            details={
                "ok": False,
                "gap_entries": [ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")],
            },
            gap=True,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")],
        ),
    )

    assert entries == [ObjectiveGapEntry(namespace="TEST", gap_kind="evidence_unverified")]


def test_requirement_gap_entries_use_explicit_typed_missing_entries() -> None:
    entries = _requirement_gap_entries(
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False, "gap_entries": ["WRONG:missing"]},
            details={
                "ok": False,
                "gap_entries": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
            },
            gap=False,
            missing=True,
            diagnostics=[],
            warnings=[],
            gap_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
        ),
    )

    assert entries == [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")]


def test_requirement_gap_entries_do_not_reconstruct_from_report_or_missing_ids() -> None:
    entries = _requirement_gap_entries(
        requirement_audit=RequirementAuditEvaluation(
            report={
                "ok": False,
                "gap_entries": [ObjectiveGapEntry(namespace="WRONG", gap_kind="evidence_unverified")],
                "missing_required_ids": ["REQ-2"],
            },
            details={
                "ok": False,
                "gap_entries": [ObjectiveGapEntry(namespace="WRONG", gap_kind="missing")],
            },
            gap=True,
            missing=True,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
    )

    assert entries == []


def test_build_objective_gap_signature_uses_explicit_missing_requirement_entries() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details={
                "ok": False,
                "gap_entries": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
            },
            gap=False,
            missing=True,
            diagnostics=[],
            warnings=[],
            gap_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=None,
    )

    assert signature["requirements"] == [ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing")]


def test_build_objective_gap_signature_uses_explicit_requirement_entries_without_report_fallback() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report={
                "ok": False,
                "gap_entries": [ObjectiveGapEntry(namespace="WRONG", gap_kind="missing")],
                "missing_required_ids": [],
            },
            details=None,
            gap=True,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="evidence_unverified")],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=None,
    )

    assert signature["requirements"] == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="evidence_unverified")
    ]


def test_build_objective_gap_signature_uses_typed_truth_claim_entries_without_reparsing_strings() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(
            report={"ok": False, "gap_entries": ["WRONG:missing"], "errors": ["truth gap"]},
            gap=True,
            gap_entries=[
                ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
            ],
        ),
        invariant_report=None,
    )

    assert signature["truth_claims"] == [
        ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
    ]


def test_truth_claim_gap_entries_do_not_reconstruct_from_report() -> None:
    entries = _truth_claims_gap_entries(
        truth_claims=_truth_claims_evaluation(
            report={
                "ok": False,
                "gap_entries": [
                    ObjectiveGapEntry(namespace="tests_ran", detail="pytest -q", gap_kind="unverified")
                ],
                "errors": ["truth gap"],
            },
            gap=True,
            gap_entries=[],
        )
    )

    assert entries == []


def test_build_objective_gap_signature_does_not_reconstruct_truth_report_entries_when_gap_entries_are_absent() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(
            report={
                "ok": False,
                "gap_entries": [
                    ObjectiveGapEntry(namespace="tests_ran", detail="pytest -q", gap_kind="unverified")
                ],
                "errors": ["truth gap"],
            },
            gap=True,
            gap_entries=[],
        ),
        invariant_report=None,
    )

    assert signature["truth_claims"] == []


def test_build_objective_gap_signature_does_not_reconstruct_truth_claim_invalid_shape_from_report_errors() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(
            report={"ok": False, "gap_entries": [], "errors": ["Invalid truth_claims format; expected an object."]},
            gap=True,
            gap_entries=[],
        ),
        invariant_report=None,
    )

    assert signature["truth_claims"] == []


def test_build_objective_gap_signature_reads_invalid_challenge_shape_from_direct_gap_entries() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[ObjectiveGapEntry(namespace="__all__", gap_kind="invalid_shape")],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=None,
    )

    assert signature["challenges"] == [
        ObjectiveGapEntry(namespace="__all__", gap_kind="invalid_shape")
    ]


def test_build_objective_gap_signature_reads_missing_challenge_coverage_from_direct_gap_entries() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_gap_entries=[ObjectiveGapEntry(namespace="__all__", gap_kind="missing")],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=None,
    )

    assert signature["challenges"] == [ObjectiveGapEntry(namespace="__all__", gap_kind="missing")]


def test_build_objective_gap_signature_uses_report_present_typed_challenge_entries_without_category_fallback() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=ChallengeReport(
            active_categories=["null_inputs"],
            custom_paths=[],
            results=[],
            missing_categories=["null_inputs"],
            unverified_categories=[],
            uncheckable_categories=[],
            diagnostics=[],
            config_warnings=[],
            ok=False,
            gap_entries=[ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered")],
        ),
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=None,
    )

    assert signature["challenges"] == [
        ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered")
    ]


def test_build_objective_gap_signature_derives_challenge_entries_from_report_categories_when_typed_entries_missing() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=ChallengeReport(
            active_categories=["null_inputs", "boundary_values", "error_handling"],
            custom_paths=[],
            results=[],
            missing_categories=["null_inputs"],
            unverified_categories=["boundary_values"],
            uncheckable_categories=["error_handling"],
            diagnostics=[],
            config_warnings=[],
            ok=False,
            gap_entries=[],
        ),
        challenge_gap_entries=[],
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        ),
        truth_claims=_truth_claims_evaluation(),
        invariant_report=None,
    )

    assert signature["challenges"] == [
        ObjectiveGapEntry(namespace="boundary_values", gap_kind="unverified"),
        ObjectiveGapEntry(namespace="error_handling", gap_kind="uncheckable"),
        ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered"),
    ]


def test_build_objective_gap_signature_is_stable_when_typed_producer_state_is_fixed() -> None:
    left = build_objective_gap_signature(
        stop_source="native",
        stop_fields_fallback_used=False,
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
        challenge_report=ChallengeReport(
            active_categories=["null_inputs", "boundary_values", "error_handling"],
            custom_paths=["tests/challenges/custom_one.py"],
            results=[
                ChallengeCoverage(category="null_inputs", covered=False, evidence={"files": ["tests/test_one.py"]}),
                ChallengeCoverage(
                    category="boundary_values",
                    covered=False,
                    evidence={"commands": ["pytest -q tests/test_boundary.py"]},
                ),
            ],
            missing_categories=["null_inputs"],
            unverified_categories=["boundary_values"],
            uncheckable_categories=["error_handling"],
            diagnostics=[{"gap_description": "left challenge prose", "gap_entries": ["WRONG:missing"]}],
            config_warnings=["left challenge warning"],
            ok=False,
            gap_entries=[],
        ),
        challenge_gap_entries=[ObjectiveGapEntry(namespace="WRONG", gap_kind="missing")],
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False, "gap_entries": ["WRONG:missing"], "errors": ["left requirement prose"]},
            details={"ok": False, "gap_entries": [ObjectiveGapEntry(namespace="WRONG", gap_kind="missing")]},
            gap=True,
            missing=False,
            diagnostics=[{"gap_description": "left requirement diagnostics"}],
            warnings=["left requirement warning"],
            gap_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="evidence_unverified")],
        ),
        truth_claims=_truth_claims_evaluation(
            report={
                "ok": False,
                "gap_entries": ["WRONG:missing"],
                "errors": ["left truth prose"],
                "warnings": ["left truth warning"],
            },
            gap=True,
            gap_entries=[
                ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
            ],
        ),
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_gap.py"],
            results=[
                InvariantCaseResult(
                    "tests/invariants/test_gap.py",
                    "fail",
                    1,
                    "left stdout",
                    "left stderr",
                )
            ],
            diagnostics=[{"message": "left invariant prose"}],
            ok=False,
        ),
    )
    right = build_objective_gap_signature(
        stop_source="native",
        stop_fields_fallback_used=False,
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
        challenge_report=ChallengeReport(
            active_categories=["error_handling", "boundary_values", "null_inputs"],
            custom_paths=["tests/challenges/custom_two.py"],
            results=[
                ChallengeCoverage(category="error_handling", covered=False, evidence={"raw": "alt-evidence"}),
                ChallengeCoverage(
                    category="null_inputs",
                    covered=False,
                    evidence={"files": ["tests/test_two.py"]},
                ),
            ],
            missing_categories=["null_inputs"],
            unverified_categories=["boundary_values"],
            uncheckable_categories=["error_handling"],
            diagnostics=[{"gap_description": "right challenge prose", "gap_entries": ["ALSO_WRONG:missing"]}],
            config_warnings=["right challenge warning"],
            ok=False,
            gap_entries=[],
        ),
        challenge_gap_entries=[ObjectiveGapEntry(namespace="ALSO_WRONG", gap_kind="missing")],
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False, "gap_entries": ["ALSO_WRONG:missing"], "errors": ["right requirement prose"]},
            details={"ok": False, "gap_entries": [ObjectiveGapEntry(namespace="ALSO_WRONG", gap_kind="missing")]},
            gap=True,
            missing=False,
            diagnostics=[{"gap_description": "right requirement diagnostics"}],
            warnings=["right requirement warning"],
            gap_entries=[ObjectiveGapEntry(namespace="REQ-1", gap_kind="evidence_unverified")],
        ),
        truth_claims=_truth_claims_evaluation(
            report={
                "ok": False,
                "gap_entries": ["ALSO_WRONG:missing"],
                "errors": ["right truth prose"],
                "warnings": ["right truth warning"],
            },
            gap=True,
            gap_entries=[
                ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
            ],
        ),
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_gap.py"],
            results=[
                InvariantCaseResult(
                    "tests/invariants/test_gap.py",
                    "fail",
                    9,
                    "right stdout",
                    "right stderr",
                )
            ],
            diagnostics=[{"message": "right invariant prose"}],
            ok=False,
        ),
    )

    assert left == right == {
        "contract": [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")],
        "challenges": [
            ObjectiveGapEntry(namespace="boundary_values", gap_kind="unverified"),
            ObjectiveGapEntry(namespace="error_handling", gap_kind="uncheckable"),
            ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered"),
        ],
        "requirements": [ObjectiveGapEntry(namespace="REQ-1", gap_kind="evidence_unverified")],
        "truth_claims": [
            ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
        ],
        "invariants": [ObjectiveGapEntry(namespace="tests/invariants/test_gap.py", gap_kind="failed")],
    }
