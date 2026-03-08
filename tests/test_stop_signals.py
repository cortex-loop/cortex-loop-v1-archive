from __future__ import annotations

from cortex.challenges import ChallengeCoverage, ChallengeReport
from cortex.invariants import InvariantCaseResult, InvariantReport
from cortex.requirements import RequirementAuditEvaluation
from cortex.stop_signals import (
    build_objective_gap_signature,
    build_stop_attempt_signature,
    classify_objective_gap_state,
    objective_gap_materially_changed,
    stop_attempt_similarity,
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
        gap_entries=["boundary_values:uncovered"],
    )
    requirement_eval = RequirementAuditEvaluation(
        report={"ok": False},
        details={
            "ok": False,
            "missing_required_ids": [],
            "gap_entries": ["TEST:evidence_unverified"],
            "errors": ["requirement 'TEST' evidence is unverified: command not observed: pytest -q"],
        },
        gap=True,
        missing=False,
        diagnostics=[],
        warnings=[],
    )

    first = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=challenge_report,
        challenge_diagnostics=list(challenge_report.diagnostics),
        missing_challenge_coverage=False,
        requirement_audit=requirement_eval,
        required_requirement_ids=["TEST"],
        truth_claims_report={
            "ok": False,
            "gap_entries": ["modified_files:src/app.py:unverified", "tests_ran:pytest:unverified"],
            "modified_files_unverified": ["src/app.py"],
            "tests_ran_unverified": ["pytest -q"],
            "errors": ["truth_claims.modified_files not observed in repository changes: src/app.py"],
        },
        truth_claims_gap=True,
        invariant_report=InvariantReport(configured_paths=[], results=[], diagnostics=[], ok=True),
    )
    second = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=challenge_report,
        challenge_diagnostics=list(challenge_report.diagnostics),
        missing_challenge_coverage=False,
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False},
            details={
                "ok": False,
                "missing_required_ids": [],
                "gap_entries": ["TEST:evidence_unverified"],
                "errors": ["requirement 'TEST' evidence is unverified: command not observed: python -m pytest -q"],
            },
            gap=True,
            missing=False,
            diagnostics=[],
            warnings=[],
        ),
        required_requirement_ids=["TEST"],
        truth_claims_report={
            "ok": False,
            "gap_entries": ["modified_files:src/app.py:unverified", "tests_ran:pytest:unverified"],
            "modified_files_unverified": ["src/app.py"],
            "tests_ran_unverified": ["python -m pytest -q"],
            "errors": ["truth_claims.modified_files not observed in repository changes: src/app.py"],
        },
        truth_claims_gap=True,
        invariant_report=InvariantReport(configured_paths=[], results=[], diagnostics=[], ok=True),
    )

    assert first == second
    assert first == {
        "contract": [],
        "challenges": ["boundary_values:uncovered"],
        "requirements": ["TEST:evidence_unverified"],
        "truth_claims": [
            "modified_files:src/app.py:unverified",
            "tests_ran:pytest:unverified",
        ],
        "invariants": [],
    }


def test_objective_gap_materially_changes_when_failure_class_changes() -> None:
    previous = {"requirements": ["TEST:missing"]}
    current = {"requirements": ["TEST:unverified"]}

    assert objective_gap_materially_changed(previous, current) is True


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

    assert first == (
        "moved",
        1,
        "Unresolved objective gap identified; this failed stop is the first observation of this gap or a materially changed version of it.",
    )
    assert second == (
        "stagnant",
        2,
        "Unresolved objective gap is unchanged across 2 failed stops; local activity is not reducing the real gap.",
    )
    assert third == (
        "misaligned",
        3,
        "Unresolved objective gap is unchanged across 3+ failed stops; reassess the goal, mechanism, and whether the current path is actually solving the task.",
    )


def test_build_objective_gap_signature_tracks_invariant_failure_replacement_as_material_change() -> None:
    first = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_diagnostics=[],
        missing_challenge_coverage=False,
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
        ),
        required_requirement_ids=[],
        truth_claims_report=None,
        truth_claims_gap=False,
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
        challenge_diagnostics=[],
        missing_challenge_coverage=False,
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
        ),
        required_requirement_ids=[],
        truth_claims_report=None,
        truth_claims_gap=False,
        invariant_report=InvariantReport(
            configured_paths=["tests/invariants/test_b.py"],
            results=[InvariantCaseResult("tests/invariants/test_b.py", "fail", 1, "", "")],
            diagnostics=[],
            ok=False,
        ),
    )

    assert objective_gap_materially_changed(first, second) is True


def test_build_objective_gap_signature_always_includes_all_top_level_keys() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_diagnostics=[],
        missing_challenge_coverage=False,
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
        ),
        required_requirement_ids=[],
        truth_claims_report=None,
        truth_claims_gap=False,
        invariant_report=None,
    )

    assert signature == {
        "contract": [],
        "challenges": [],
        "requirements": [],
        "truth_claims": [],
        "invariants": [],
    }


def test_build_objective_gap_signature_reads_invalid_challenge_shape_from_structured_gap_entries() -> None:
    signature = build_objective_gap_signature(
        stop_source="payload.stop_fields",
        stop_fields_fallback_used=False,
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        challenge_report=None,
        challenge_diagnostics=[
            {
                "gap_entries": ["__all__:invalid_shape"],
                "gap_description": "Challenge coverage used an invalid payload shape.",
            }
        ],
        missing_challenge_coverage=False,
        requirement_audit=RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
        ),
        required_requirement_ids=[],
        truth_claims_report=None,
        truth_claims_gap=False,
        invariant_report=None,
    )

    assert signature["challenges"] == ["__all__:invalid_shape"]
