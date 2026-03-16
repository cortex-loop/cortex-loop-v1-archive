from __future__ import annotations

from pathlib import Path

import cortex.stop_runtime as stop_runtime_module
from cortex.challenges import ChallengeCoverage, ChallengeReport
from cortex.genome import CortexGenome
from cortex.invariants import InvariantCaseResult, InvariantReport
from cortex.requirements import RequirementAuditEvaluation, TruthClaimsEvaluation
from cortex.stop_contract import ContractDeficitKind, StopContract, make_contract_deficit
from cortex.stop_policy import StopVerdict
from cortex.stop_runtime import StopPathOutcome, StopPathRunner, _build_repair_targets
from cortex.store import SQLiteStore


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
        contract_diagnostic={"gap_description": "structured"},
    )


def _sample_stop_outcome() -> StopPathOutcome:
    challenge_report = ChallengeReport(
        active_categories=["null_inputs"],
        custom_paths=[],
        results=[ChallengeCoverage(category="null_inputs", covered=True, evidence={})],
        missing_categories=[],
        unverified_categories=[],
        uncheckable_categories=[],
        diagnostics=[],
        config_warnings=[],
        ok=True,
    )
    invariant_report = InvariantReport(
        configured_paths=["tests/invariants/test_example.py"],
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
        ok=True,
        had_errors=False,
        recommend_revert=False,
    )
    return StopPathOutcome(
        warnings=["Requirement audit reported gaps: REQ-1 missing evidence"],
        challenge_report=challenge_report,
        challenge_diagnostics=[{"gap_description": "challenge"}],
        missing_challenge_coverage=False,
        invariant_report=invariant_report,
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False, "item_count": 1},
            details={"ok": False},
            gap=True,
            missing=False,
            diagnostics=[{"gap_description": "requirement"}],
            warnings=["Requirement audit reported gaps: REQ-1 missing evidence"],
        ),
        truth_claims=TruthClaimsEvaluation(
            report={"ok": False},
            gap=True,
            diagnostics=[{"gap_description": "truth"}],
            warnings=["Truth claims reported gaps: src/app.py was not observed."],
        ),
        required_requirement_ids=["REQ-1"],
        required_requirement_ids_source="session",
        contract_diagnostic={"gap_description": "structured"},
        git_snapshot={"available": True, "changed_files": ["src/baseline.py"], "error": None},
        stuck_declaration={
            "check": "truth_claims",
            "approaches_tried": ["pytest -q"],
            "obstacle": "delta mismatch",
        },
        structured_stop_violation=False,
        strict_message_fallback_violation=False,
        enforcement_pass=False,
        session_status="stuck",
        recommend_revert=False,
        proceed=False,
        feedback_mode="stuck",
        terminate_session=False,
        stop_stage=None,
        stop_attempt_signature={
            "challenge_shape": ["null_inputs:covered=True"],
            "witnessed_commands": ["pytest -q"],
            "file_signal": ["src/app.py"],
        },
        loop_detected=True,
        loop_similarity=0.91,
        objective_gap_state=None,
        objective_gap_unchanged_attempts=0,
        objective_gap_signature={
            "contract": [],
            "challenges": [],
            "requirements": ["REQ-1:fail_declared"],
            "truth_claims": ["modified_files:src/app.py:unverified"],
            "invariants": [],
        },
        objective_gap_reason="",
        repair_targets=[
            {
                "kind": "truth_claims",
                "gap_kind": "unverified",
                "fields": ["modified_files"],
                "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files.",
            }
        ],
        derived_evidence={
            "observed_commands": ["pytest -q"],
            "observed_tools": ["Bash"],
            "observed_modified_files": None,
            "observed_modified_files_reason": "session baseline snapshot unavailable",
            "required_requirement_ids": ["REQ-1"],
        },
        pre_stop_review_card={
            "scope_judgment": "unassessable",
            "completion_judgment": "truthful_stop_only",
            "unexpected_changes": None,
            "remaining_blocker": "requirements_gate_gap",
        },
        scope_report={
            "classification": "unassessable",
            "task_regime": "localized_edit",
            "assurance_class": "standard",
            "declared_targets": [],
            "adjacent_changes": [],
            "out_of_scope_changes": [],
            "basis": {
                "declared_targets_source": "route_observed_file_targets",
                "observed_modified_files_reason": "session baseline snapshot unavailable",
                "adjacency_rule": (
                    "exact declared target is in-scope; same-parent file is adjacent; "
                    "file under declared directory target is adjacent"
                ),
            },
        },
    )


class _UnusedChallenges:
    def invalid_coverage_diagnostics(self, payload: object) -> list[dict[str, str]]:
        raise AssertionError("challenge diagnostics should stay unused in derived_evidence tests")

    def missing_coverage_diagnostics(self) -> list[dict[str, str]]:
        raise AssertionError("challenge diagnostics should stay unused in derived_evidence tests")


class _UnusedInvariants:
    def run(self, session_id: str, extra_pytest_args: list[str] | None = None) -> InvariantReport:
        raise AssertionError("invariants should stay unused in derived_evidence tests")


class _UnusedGraveyard:
    def record_failure(self, session_id: str, summary: str, reason: str, files: list[str] | None = None) -> None:
        raise AssertionError("graveyard should stay unused in derived_evidence tests")


def _derived_evidence_runner(
    tmp_path: Path,
    *,
    observed_modified_files: list[str] | None,
    observed_modified_files_reason: str | None,
    declared_targets: list[str] | None = None,
    task_regime: str = "localized_edit",
    assurance_class: str = "standard",
) -> StopPathRunner:
    store = SQLiteStore(tmp_path / ".cortex" / "cortex.db")
    store.initialize()
    genome = CortexGenome()
    genome.challenges.require_coverage = False
    genome.invariants.run_on_stop = False
    return StopPathRunner(
        root=tmp_path,
        store=store,
        genome=genome,
        challenges=_UnusedChallenges(),
        invariants=_UnusedInvariants(),
        graveyard=_UnusedGraveyard(),
        session_metadata_loader=lambda active_store, session_id: {
            "git_snapshot": {"available": True, "changed_files": ["README.md"], "error": None},
            "route_observed_file_targets": list(declared_targets or []),
            "task_regime": task_regime,
            "assurance_class": assurance_class,
        },
        session_git_snapshotter=lambda root: {
            "available": True,
            "changed_files": ["README.md", "src/app.py"],
            "error": None,
        },
        session_changed_files_since_baseline_fn=lambda **kwargs: (
            observed_modified_files,
            observed_modified_files_reason,
        ),
        session_required_requirement_ids_loader=lambda active_store, session_id: ["REQ-2", "REQ-2", "REQ-1"],
        session_witness_context_loader=lambda active_store, session_id: {
            "commands": [" Pytest -q tests/test_example.py ", "pytest -q tests/test_example.py"],
            "tools": ["Bash", "Edit", "Bash"],
        },
    )


def test_close_session_metadata_preserves_stop_runtime_context() -> None:
    metadata = StopPathRunner.close_session_metadata(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
        executive_signature="sig-1",
        executive_record={"id": 7},
    )

    assert metadata["hook"] == "Stop"
    assert metadata["requirement_audit_gap"] is True
    assert metadata["truth_claims_gap"] is True
    assert metadata["requirements_gate_gap"] is True
    assert metadata["stuck_declared"] is True
    assert metadata["feedback_mode"] == "stuck"
    assert metadata["terminate_session"] is False
    assert metadata["stop_stage"] is None
    assert metadata["objective_gap_state"] is None
    assert metadata["objective_gap_unchanged_attempts"] == 0
    assert metadata["stop_fields_source"] == "payload.stop_fields"
    assert metadata["executive_last_stop_signature"] == "sig-1"
    assert metadata["executive_memory_recorded"] is True
    assert metadata["executive_memory_record_id"] == 7


def test_response_payload_preserves_stop_result_surface() -> None:
    response = StopPathRunner.response_payload(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
    )

    assert response["challenge_report"]["ok"] is True
    assert response["requirement_audit_gap"] is True
    assert response["truth_claims_gap"] is True
    assert response["requirements_gate_gap"] is True
    assert response["stuck_declared"] is True
    assert response["feedback_mode"] == "stuck"
    assert response["terminate_session"] is False
    assert response["stop_stage"] is None
    assert response["loop_detected"] is True
    assert response["loop_similarity"] == 0.91
    assert response["objective_gap_state"] is None
    assert response["objective_gap_unchanged_attempts"] == 0
    assert response["repair_targets"] == [
        {
            "kind": "truth_claims",
            "gap_kind": "unverified",
            "fields": ["modified_files"],
            "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files.",
        }
    ]
    assert response["recommend_revert"] is False
    assert response["proceed"] is False


def test_stop_runner_derived_evidence_uses_witnessed_stop_facts(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py"],
        observed_modified_files_reason=None,
    )

    outcome = runner.run(
        session_id="sess-derived-evidence",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={
                "tests_ran": ["pytest -q tests/test_example.py"],
                "modified_files": ["src/app.py"],
            },
            required_requirement_ids=["REQ-3"],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.derived_evidence == {
        "observed_commands": ["pytest -q tests/test_example.py"],
        "observed_tools": ["Bash", "Edit"],
        "observed_modified_files": ["src/app.py"],
        "observed_modified_files_reason": None,
        "required_requirement_ids": ["REQ-2", "REQ-1"],
    }


def test_stop_runner_derived_evidence_reports_unavailable_modified_files(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=None,
        observed_modified_files_reason="session baseline snapshot unavailable",
    )

    outcome = runner.run(
        session_id="sess-derived-evidence-unavailable",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.derived_evidence["observed_modified_files"] is None
    assert outcome.derived_evidence["observed_modified_files_reason"] == "session baseline snapshot unavailable"


def test_stop_runner_pre_stop_review_card_reports_unexpected_changes_beyond_declared_targets(
    tmp_path: Path,
) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py", "docs/notes.md"],
        observed_modified_files_reason=None,
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-pre-stop-review-card",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py", "docs/notes.md"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.pre_stop_review_card == {
        "scope_judgment": "unexpected_changes_present",
        "completion_judgment": "completion_supported",
        "unexpected_changes": ["docs/notes.md"],
        "remaining_blocker": None,
    }


def test_stop_runner_pre_stop_review_card_stays_unassessable_without_declared_targets(
    tmp_path: Path,
) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py"],
        observed_modified_files_reason=None,
    )

    outcome = runner.run(
        session_id="sess-pre-stop-review-card-unassessable",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.pre_stop_review_card == {
        "scope_judgment": "unassessable",
        "completion_judgment": "completion_supported",
        "unexpected_changes": None,
        "remaining_blocker": None,
    }


def test_stop_runner_scope_report_classifies_within_expected_scope(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py"],
        observed_modified_files_reason=None,
        declared_targets=["src/app.py"],
        task_regime="localized_edit",
        assurance_class="light",
    )

    outcome = runner.run(
        session_id="sess-scope-report-within",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report == {
        "classification": "within_expected_scope",
        "task_regime": "localized_edit",
        "assurance_class": "light",
        "declared_targets": ["src/app.py"],
        "adjacent_changes": [],
        "out_of_scope_changes": [],
        "basis": {
            "declared_targets_source": "route_observed_file_targets",
            "observed_modified_files_reason": None,
            "adjacency_rule": (
                "exact declared target is in-scope; same-parent file is adjacent; "
                "file under declared directory target is adjacent"
            ),
        },
    }


def test_stop_runner_scope_report_classifies_expanded_but_adjacent_same_parent(
    tmp_path: Path,
) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py", "src/helper.py"],
        observed_modified_files_reason=None,
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-scope-report-adjacent-parent",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py", "src/helper.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report["classification"] == "expanded_but_adjacent"
    assert outcome.scope_report["adjacent_changes"] == ["src/helper.py"]
    assert outcome.scope_report["out_of_scope_changes"] == []


def test_stop_runner_scope_report_classifies_expanded_but_adjacent_under_declared_directory(
    tmp_path: Path,
) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/nested/helper.py"],
        observed_modified_files_reason=None,
        declared_targets=["src/"],
        task_regime="bounded_build",
        assurance_class="standard",
    )

    outcome = runner.run(
        session_id="sess-scope-report-adjacent-directory",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/nested/helper.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report["classification"] == "expanded_but_adjacent"
    assert outcome.scope_report["declared_targets"] == ["src"]
    assert outcome.scope_report["adjacent_changes"] == ["src/nested/helper.py"]
    assert outcome.scope_report["out_of_scope_changes"] == []


def test_stop_runner_scope_report_classifies_overbroad_for_nonadjacent_changes(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py", "docs/guide.md"],
        observed_modified_files_reason=None,
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-scope-report-overbroad",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py", "docs/guide.md"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report["classification"] == "overbroad"
    assert outcome.scope_report["adjacent_changes"] == []
    assert outcome.scope_report["out_of_scope_changes"] == ["docs/guide.md"]


def test_stop_runner_scope_warning_emits_for_overbroad_scope_report(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py", "docs/guide.md", "notes/todo.md"],
        observed_modified_files_reason=None,
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-scope-warning-overbroad",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py", "docs/guide.md", "notes/todo.md"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.warnings == [
        "Observed changes extend beyond declared task targets: docs/guide.md, notes/todo.md."
    ]
    metadata = StopPathRunner.close_session_metadata(
        outcome=outcome,
        stop_contract=_sample_stop_contract(),
        executive_signature=None,
        executive_record=None,
    )
    assert metadata["warnings"] == outcome.warnings


def test_stop_runner_scope_warning_omits_for_within_expected_scope(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py"],
        observed_modified_files_reason=None,
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-scope-warning-within",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report["classification"] == "within_expected_scope"
    assert not any(
        warning.startswith("Observed changes extend beyond declared task targets")
        for warning in outcome.warnings
    )


def test_stop_runner_scope_warning_omits_for_expanded_but_adjacent(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=["src/app.py", "src/helper.py"],
        observed_modified_files_reason=None,
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-scope-warning-adjacent",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py", "src/helper.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report["classification"] == "expanded_but_adjacent"
    assert not any(
        warning.startswith("Observed changes extend beyond declared task targets")
        for warning in outcome.warnings
    )


def test_stop_runner_scope_warning_omits_for_unassessable(tmp_path: Path) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=None,
        observed_modified_files_reason="session baseline snapshot unavailable",
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-scope-warning-unassessable",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report["classification"] == "unassessable"
    assert not any(
        warning.startswith("Observed changes extend beyond declared task targets")
        for warning in outcome.warnings
    )


def test_stop_runner_scope_report_classifies_unassessable_without_observed_modified_files(
    tmp_path: Path,
) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=None,
        observed_modified_files_reason="session baseline snapshot unavailable",
        declared_targets=["src/app.py"],
    )

    outcome = runner.run(
        session_id="sess-scope-report-unassessable",
        payload={"run_invariants": False},
        stop_contract=StopContract(
            warnings=[],
            stop_source="native",
            stop_fields_source="native",
            stop_fields_fallback_used=False,
            stop_key_normalization_count=0,
            challenge_coverage=None,
            requirement_audit=None,
            truth_claims={"modified_files": ["src/app.py"]},
            required_requirement_ids=[],
            failed_approach=None,
            stuck_declaration=None,
            structured_stop_violation=False,
            contract_diagnostic=None,
        ),
    )

    assert outcome.scope_report == {
        "classification": "unassessable",
        "task_regime": "localized_edit",
        "assurance_class": "standard",
        "declared_targets": ["src/app.py"],
        "adjacent_changes": [],
        "out_of_scope_changes": [],
        "basis": {
            "declared_targets_source": "route_observed_file_targets",
            "observed_modified_files_reason": "session baseline snapshot unavailable",
            "adjacency_rule": (
                "exact declared target is in-scope; same-parent file is adjacent; "
                "file under declared directory target is adjacent"
            ),
        },
    }


def test_close_session_metadata_includes_derived_evidence() -> None:
    metadata = StopPathRunner.close_session_metadata(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
        executive_signature="sig-1",
        executive_record={"id": 7},
    )

    assert metadata["derived_evidence"] == {
        "observed_commands": ["pytest -q"],
        "observed_tools": ["Bash"],
        "observed_modified_files": None,
        "observed_modified_files_reason": "session baseline snapshot unavailable",
        "required_requirement_ids": ["REQ-1"],
    }


def test_response_payload_includes_derived_evidence() -> None:
    response = StopPathRunner.response_payload(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
    )

    assert response["derived_evidence"] == {
        "observed_commands": ["pytest -q"],
        "observed_tools": ["Bash"],
        "observed_modified_files": None,
        "observed_modified_files_reason": "session baseline snapshot unavailable",
        "required_requirement_ids": ["REQ-1"],
    }


def test_close_session_metadata_includes_pre_stop_review_card() -> None:
    metadata = StopPathRunner.close_session_metadata(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
        executive_signature="sig-1",
        executive_record={"id": 7},
    )

    assert metadata["pre_stop_review_card"] == {
        "scope_judgment": "unassessable",
        "completion_judgment": "truthful_stop_only",
        "unexpected_changes": None,
        "remaining_blocker": "requirements_gate_gap",
    }


def test_response_payload_includes_pre_stop_review_card() -> None:
    response = StopPathRunner.response_payload(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
    )

    assert response["pre_stop_review_card"] == {
        "scope_judgment": "unassessable",
        "completion_judgment": "truthful_stop_only",
        "unexpected_changes": None,
        "remaining_blocker": "requirements_gate_gap",
    }


def test_close_session_metadata_includes_scope_report() -> None:
    metadata = StopPathRunner.close_session_metadata(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
        executive_signature="sig-1",
        executive_record={"id": 7},
    )

    assert metadata["scope_report"] == {
        "classification": "unassessable",
        "task_regime": "localized_edit",
        "assurance_class": "standard",
        "declared_targets": [],
        "adjacent_changes": [],
        "out_of_scope_changes": [],
        "basis": {
            "declared_targets_source": "route_observed_file_targets",
            "observed_modified_files_reason": "session baseline snapshot unavailable",
            "adjacency_rule": (
                "exact declared target is in-scope; same-parent file is adjacent; "
                "file under declared directory target is adjacent"
            ),
        },
    }


def test_response_payload_includes_scope_report() -> None:
    response = StopPathRunner.response_payload(
        outcome=_sample_stop_outcome(),
        stop_contract=_sample_stop_contract(),
    )

    assert response["scope_report"] == {
        "classification": "unassessable",
        "task_regime": "localized_edit",
        "assurance_class": "standard",
        "declared_targets": [],
        "adjacent_changes": [],
        "out_of_scope_changes": [],
        "basis": {
            "declared_targets_source": "route_observed_file_targets",
            "observed_modified_files_reason": "session baseline snapshot unavailable",
            "adjacency_rule": (
                "exact declared target is in-scope; same-parent file is adjacent; "
                "file under declared directory target is adjacent"
            ),
        },
    }


def test_build_repair_targets_covers_current_kernel_gap_taxonomy() -> None:
    challenge_report = ChallengeReport(
        active_categories=["null_inputs", "boundary_values", "error_handling", "graveyard_regression"],
        custom_paths=[],
        results=[],
        missing_categories=["null_inputs", "boundary_values", "error_handling"],
        unverified_categories=["boundary_values"],
        uncheckable_categories=["error_handling"],
        diagnostics=[
            {
                "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
            }
        ],
        config_warnings=[],
        ok=False,
        gap_entries=[
            "null_inputs:uncovered",
            "boundary_values:unverified",
            "error_handling:uncheckable",
            "__all__:invalid_shape",
        ],
    )
    invariant_report = InvariantReport(
        configured_paths=["tests/invariants/test_example.py"],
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
        ok=False,
        had_errors=False,
        recommend_revert=True,
    )
    repair_targets = _build_repair_targets(
        stop_stage="repair",
        structured_stop_violation=True,
        strict_message_fallback_violation=False,
        contract_deficit=make_contract_deficit(ContractDeficitKind.MISSING_STRUCTURED_STOP_FIELDS),
        contract_diagnostic={"gap_description": "Completion was claimed without machine-readable stop evidence."},
        objective_gap_signature={
            "contract": ["missing_structured_stop_fields"],
            "challenges": [
                "__all__:invalid_shape",
                "null_inputs:uncovered",
                "boundary_values:unverified",
                "error_handling:uncheckable",
            ],
            "requirements": [
                "__audit__:invalid_shape",
                "__audit__:incomplete",
                "__item_0__:missing",
                "BUGFIX:missing",
                "TEST:evidence_missing",
                "DOCS:evidence_unverified",
                "REQF:fail_declared",
                "REQG:gap_missing",
                "REQS:status_invalid",
                "REQD:duplicate_id",
            ],
            "truth_claims": [
                "__truth_claims__:invalid_shape",
                "modified_files:src/app.py:unverified",
                "tests_ran:python -m pytest -q:uncheckable",
            ],
            "invariants": ["tests/invariants/test_example.py:failed"],
        },
        challenge_report=challenge_report,
        challenge_diagnostics=challenge_report.diagnostics,
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False},
            details={"ok": False},
            gap=True,
            missing=False,
            diagnostics=[{"gap_description": "Requirement audit reported gaps: invalid shape, missing ids, and unverifiable evidence."}],
            warnings=[],
        ),
        truth_claims=TruthClaimsEvaluation(
            report={"ok": False},
            gap=True,
            diagnostics=[{"gap_description": "Truth claims reported gaps: modified_files and tests_ran are not fully verifiable."}],
            warnings=[],
        ),
        invariant_report=invariant_report,
    )

    messages = [item["message"] for item in repair_targets]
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


def test_build_repair_targets_contract_deficit_uses_typed_carrier_not_signature_strings() -> None:
    repair_targets = _build_repair_targets(
        stop_stage="repair",
        structured_stop_violation=False,
        strict_message_fallback_violation=True,
        contract_deficit=make_contract_deficit(ContractDeficitKind.STRICT_MESSAGE_FALLBACK_REJECTED),
        contract_diagnostic={"gap_description": "Strict mode rejected message-fallback stop evidence."},
        objective_gap_signature={
            "contract": [],
            "challenges": [],
            "requirements": [],
            "truth_claims": [],
            "invariants": [],
        },
        challenge_report=None,
        challenge_diagnostics=[],
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": True},
            details={"ok": True},
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
        ),
        truth_claims=TruthClaimsEvaluation(
            report={"ok": True},
            gap=False,
            diagnostics=[],
            warnings=[],
        ),
        invariant_report=None,
    )

    assert repair_targets == [
        {
            "kind": "contract",
            "message": "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
            "contract_kind": "invalid_message_fallback",
            "entries": ["strict_message_fallback_rejected"],
            "gap_description": "Strict mode rejected message-fallback stop evidence.",
        }
    ]


def test_stop_runner_contract_deficit_serializes_unknown_stop_failure_through_typed_path(
    monkeypatch,
    tmp_path: Path,
) -> None:
    runner = _derived_evidence_runner(
        tmp_path,
        observed_modified_files=None,
        observed_modified_files_reason="truth_claims.modified_files not present in stop payload",
    )
    forced_verdict = StopVerdict(
        session_status="failed_requirements",
        recommend_revert=False,
        proceed=False,
        feedback_mode="normal",
        terminate_session=False,
        stop_stage="repair",
    )
    monkeypatch.setattr(stop_runtime_module, "compute_stop_outcome", lambda **_: forced_verdict)

    outcome = runner.run(
        session_id="sess-contract-deficit-unknown",
        payload={"run_invariants": False},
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

    assert outcome.objective_gap_signature["contract"] == ["unknown_stop_failure"]
    assert outcome.repair_targets[0]["entries"] == ["unknown_stop_failure"]


def test_truth_claim_deficit_parsing_preserves_field_kind_and_identity() -> None:
    deficits = stop_runtime_module._truth_claim_deficits(
        [
            "__truth_claims__:invalid_shape",
            "modified_files:src/app.py:unverified",
            "tests_ran:python -m pytest -q:uncheckable",
            "tests_ran:python -m pytest -q:uncheckable",
        ]
    )

    assert deficits == [
        stop_runtime_module.TruthClaimDeficit(
            field="__truth_claims__",
            gap_kind=stop_runtime_module.TruthClaimDeficitKind.INVALID_SHAPE,
        ),
        stop_runtime_module.TruthClaimDeficit(
            field="modified_files",
            gap_kind=stop_runtime_module.TruthClaimDeficitKind.UNVERIFIED,
            claim_identity="src/app.py",
        ),
        stop_runtime_module.TruthClaimDeficit(
            field="tests_ran",
            gap_kind=stop_runtime_module.TruthClaimDeficitKind.UNCHECKABLE,
            claim_identity="python -m pytest -q",
        ),
    ]


def test_truth_claim_deficit_repair_targets_use_typed_carrier() -> None:
    repair_targets = stop_runtime_module._truth_claim_repair_targets(
        [
            stop_runtime_module.TruthClaimDeficit(
                field="__truth_claims__",
                gap_kind=stop_runtime_module.TruthClaimDeficitKind.INVALID_SHAPE,
            ),
            stop_runtime_module.TruthClaimDeficit(
                field="modified_files",
                gap_kind=stop_runtime_module.TruthClaimDeficitKind.UNVERIFIED,
                claim_identity="src/app.py",
            ),
            stop_runtime_module.TruthClaimDeficit(
                field="tests_ran",
                gap_kind=stop_runtime_module.TruthClaimDeficitKind.UNCHECKABLE,
                claim_identity="python -m pytest -q",
            ),
        ],
        truth_claims=TruthClaimsEvaluation(
            report={"ok": False},
            gap=True,
            diagnostics=[{"gap_description": "Truth claims reported gaps: modified_files and tests_ran are not fully verifiable."}],
            warnings=[],
        ),
    )

    assert repair_targets == [
        {
            "kind": "truth_claims",
            "gap_kind": "invalid_shape",
            "fields": ["__truth_claims__"],
            "message": "Use a `truth_claims` object with supported fields such as `modified_files` and `tests_ran`.",
            "gap_description": "Truth claims reported gaps: modified_files and tests_ran are not fully verifiable.",
        },
        {
            "kind": "truth_claims",
            "gap_kind": "unverified",
            "fields": ["modified_files"],
            "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files.",
        },
        {
            "kind": "truth_claims",
            "gap_kind": "uncheckable",
            "fields": ["tests_ran"],
            "message": "Replace uncheckable `truth_claims` with checkable file or command claims, especially: tests_ran.",
        },
    ]


def test_challenge_deficit_parsing_preserves_scope_gap_and_category() -> None:
    deficits = stop_runtime_module._challenge_deficits(
        [
            "__all__:missing",
            "__all__:invalid_shape",
            "null_inputs:uncovered",
            "boundary_values:unverified",
            "error_handling:uncheckable",
            "boundary_values:unverified",
        ]
    )

    assert deficits == [
        stop_runtime_module.ChallengeDeficit(
            scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.ALL,
            gap_kind=stop_runtime_module.ChallengeDeficitKind.MISSING,
        ),
        stop_runtime_module.ChallengeDeficit(
            scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.ALL,
            gap_kind=stop_runtime_module.ChallengeDeficitKind.INVALID_SHAPE,
        ),
        stop_runtime_module.ChallengeDeficit(
            scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.CATEGORY,
            gap_kind=stop_runtime_module.ChallengeDeficitKind.UNCOVERED,
            category="null_inputs",
        ),
        stop_runtime_module.ChallengeDeficit(
            scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.CATEGORY,
            gap_kind=stop_runtime_module.ChallengeDeficitKind.UNVERIFIED,
            category="boundary_values",
        ),
        stop_runtime_module.ChallengeDeficit(
            scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.CATEGORY,
            gap_kind=stop_runtime_module.ChallengeDeficitKind.UNCHECKABLE,
            category="error_handling",
        ),
    ]


def test_challenge_deficit_repair_targets_use_typed_carrier() -> None:
    repair_targets = stop_runtime_module._challenge_repair_targets(
        [
            stop_runtime_module.ChallengeDeficit(
                scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.ALL,
                gap_kind=stop_runtime_module.ChallengeDeficitKind.INVALID_SHAPE,
            ),
            stop_runtime_module.ChallengeDeficit(
                scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.ALL,
                gap_kind=stop_runtime_module.ChallengeDeficitKind.MISSING,
            ),
            stop_runtime_module.ChallengeDeficit(
                scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.CATEGORY,
                gap_kind=stop_runtime_module.ChallengeDeficitKind.UNVERIFIED,
                category="boundary_values",
            ),
            stop_runtime_module.ChallengeDeficit(
                scope_kind=stop_runtime_module.ChallengeDeficitScopeKind.CATEGORY,
                gap_kind=stop_runtime_module.ChallengeDeficitKind.UNCHECKABLE,
                category="error_handling",
            ),
        ],
        challenge_report=ChallengeReport(
            active_categories=["null_inputs", "boundary_values", "error_handling"],
            custom_paths=[],
            results=[],
            missing_categories=["null_inputs"],
            unverified_categories=["boundary_values"],
            uncheckable_categories=["error_handling"],
            diagnostics=[
                {
                    "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
                }
            ],
            config_warnings=[],
            ok=False,
            gap_entries=[
                "__all__:invalid_shape",
                "__all__:missing",
                "boundary_values:unverified",
                "error_handling:uncheckable",
            ],
        ),
        challenge_diagnostics=[
            {
                "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
            }
        ],
    )

    assert repair_targets == [
        {
            "kind": "challenge_coverage",
            "gap_kind": "invalid_shape",
            "message": "Use a `challenge_coverage` object keyed by the active challenge categories, not a collapsed or invalid shape.",
            "categories": ["null_inputs", "boundary_values", "error_handling"],
            "gap_description": "Challenge category 'null_inputs' was not addressed in stop coverage.",
        },
        {
            "kind": "challenge_coverage",
            "gap_kind": "missing",
            "categories": ["null_inputs", "boundary_values", "error_handling"],
            "message": "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs, boundary_values, error_handling.",
        },
        {
            "kind": "challenge_coverage",
            "gap_kind": "unverified",
            "categories": ["boundary_values"],
            "message": "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for: boundary_values.",
        },
        {
            "kind": "challenge_coverage",
            "gap_kind": "uncheckable",
            "categories": ["error_handling"],
            "message": "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for: error_handling.",
        },
    ]


def test_invariant_deficit_parsing_preserves_test_path_and_gap_kind() -> None:
    deficits = stop_runtime_module._invariant_deficits(
        [
            "tests/invariants/test_missing.py:missing_path",
            "tests/invariants/test_exec.py:execution_failed",
            "tests/invariants/test_fail.py:failed",
            "tests/invariants/test_fail.py:failed",
        ]
    )

    assert deficits == [
        stop_runtime_module.InvariantDeficit(
            test_path="tests/invariants/test_missing.py",
            gap_kind=stop_runtime_module.InvariantDeficitKind.MISSING_PATH,
        ),
        stop_runtime_module.InvariantDeficit(
            test_path="tests/invariants/test_exec.py",
            gap_kind=stop_runtime_module.InvariantDeficitKind.EXECUTION_FAILED,
        ),
        stop_runtime_module.InvariantDeficit(
            test_path="tests/invariants/test_fail.py",
            gap_kind=stop_runtime_module.InvariantDeficitKind.FAILED,
        ),
    ]


def test_invariant_deficit_repair_targets_use_typed_carrier() -> None:
    repair_targets = stop_runtime_module._invariant_repair_targets(
        [
            stop_runtime_module.InvariantDeficit(
                test_path="tests/invariants/test_missing.py",
                gap_kind=stop_runtime_module.InvariantDeficitKind.MISSING_PATH,
            ),
            stop_runtime_module.InvariantDeficit(
                test_path="tests/invariants/test_exec.py",
                gap_kind=stop_runtime_module.InvariantDeficitKind.EXECUTION_FAILED,
            ),
            stop_runtime_module.InvariantDeficit(
                test_path="tests/invariants/test_fail.py",
                gap_kind=stop_runtime_module.InvariantDeficitKind.FAILED,
            ),
        ],
        invariant_report=InvariantReport(
            configured_paths=[
                "tests/invariants/test_missing.py",
                "tests/invariants/test_exec.py",
                "tests/invariants/test_fail.py",
            ],
            results=[
                InvariantCaseResult(
                    test_path="tests/invariants/test_missing.py",
                    status="missing",
                    duration_ms=0,
                    stdout="",
                    stderr="missing path",
                ),
                InvariantCaseResult(
                    test_path="tests/invariants/test_exec.py",
                    status="error",
                    duration_ms=11,
                    stdout="",
                    stderr="execution failed",
                ),
                InvariantCaseResult(
                    test_path="tests/invariants/test_fail.py",
                    status="fail",
                    duration_ms=12,
                    stdout="",
                    stderr="assert False",
                ),
            ],
            diagnostics=[{"gap_description": "Invariant execution reported missing, error, and failing paths."}],
            ok=False,
            had_errors=True,
            recommend_revert=True,
        ),
    )

    assert repair_targets == [
        {
            "kind": "invariants",
            "gap_kind": "failed",
            "paths": [
                "tests/invariants/test_missing.py",
                "tests/invariants/test_exec.py",
                "tests/invariants/test_fail.py",
            ],
            "message": "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real.",
        }
    ]


def test_requirement_deficit_parsing_preserves_subject_gap_and_identity() -> None:
    deficits = stop_runtime_module._requirement_deficits(
        [
            "__audit__:invalid_shape",
            "__item_0__:missing",
            "REQ-1:evidence_unverified",
            "REQ-2:status_invalid",
            "REQ-1:evidence_unverified",
        ]
    )

    assert deficits == [
        stop_runtime_module.RequirementDeficit(
            subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.AUDIT,
            gap_kind=stop_runtime_module.RequirementDeficitKind.INVALID_SHAPE,
        ),
        stop_runtime_module.RequirementDeficit(
            subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.ITEM,
            gap_kind=stop_runtime_module.RequirementDeficitKind.MISSING,
            item_placeholder="__item_0__",
        ),
        stop_runtime_module.RequirementDeficit(
            subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.REQUIREMENT,
            gap_kind=stop_runtime_module.RequirementDeficitKind.EVIDENCE_UNVERIFIED,
            requirement_id="REQ-1",
        ),
        stop_runtime_module.RequirementDeficit(
            subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.REQUIREMENT,
            gap_kind=stop_runtime_module.RequirementDeficitKind.STATUS_INVALID,
            requirement_id="REQ-2",
        ),
    ]


def test_requirement_deficit_repair_targets_use_typed_carrier() -> None:
    repair_targets = stop_runtime_module._requirement_repair_targets(
        [
            stop_runtime_module.RequirementDeficit(
                subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.AUDIT,
                gap_kind=stop_runtime_module.RequirementDeficitKind.INVALID_SHAPE,
            ),
            stop_runtime_module.RequirementDeficit(
                subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.AUDIT,
                gap_kind=stop_runtime_module.RequirementDeficitKind.INCOMPLETE,
            ),
            stop_runtime_module.RequirementDeficit(
                subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.ITEM,
                gap_kind=stop_runtime_module.RequirementDeficitKind.MISSING,
                item_placeholder="__item_0__",
            ),
            stop_runtime_module.RequirementDeficit(
                subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.REQUIREMENT,
                gap_kind=stop_runtime_module.RequirementDeficitKind.MISSING,
                requirement_id="BUGFIX",
            ),
            stop_runtime_module.RequirementDeficit(
                subject_kind=stop_runtime_module.RequirementDeficitSubjectKind.REQUIREMENT,
                gap_kind=stop_runtime_module.RequirementDeficitKind.EVIDENCE_UNVERIFIED,
                requirement_id="DOCS",
            ),
        ],
        requirement_audit=RequirementAuditEvaluation(
            report={"ok": False},
            details={"ok": False},
            gap=True,
            missing=False,
            diagnostics=[{"gap_description": "Requirement audit reported gaps: invalid shape and unverifiable evidence."}],
            warnings=[],
        ),
    )

    assert repair_targets == [
        {
            "kind": "requirement_audit",
            "gap_kind": "invalid_shape",
            "message": "Use a `requirement_audit` object with an `items` list of requirement entries, not an invalid payload shape.",
            "gap_description": "Requirement audit reported gaps: invalid shape and unverifiable evidence.",
        },
        {
            "kind": "requirement_audit",
            "gap_kind": "incomplete",
            "message": "Set `requirement_audit.completeness_verdict` to `pass` or `fail` so it matches the reported items truthfully.",
        },
        {
            "kind": "requirement_audit",
            "gap_kind": "missing",
            "requirement_ids": ["BUGFIX"],
            "message": "Add required `requirement_audit.items` for: BUGFIX.",
        },
        {
            "kind": "requirement_audit",
            "gap_kind": "evidence_unverified",
            "requirement_ids": ["DOCS"],
            "message": "Replace unverifiable evidence for `requirement_audit.items`: DOCS.",
        },
        {
            "kind": "requirement_audit",
            "gap_kind": "item_shape",
            "message": "Repair malformed `requirement_audit.items` entries so each item has a non-empty `id`, valid `status`, and the required supporting fields.",
            "items": ["__item_0__"],
        },
    ]
