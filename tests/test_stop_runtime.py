from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from cortex.challenges import ChallengeCoverage, ChallengeReport
from cortex.invariants import InvariantCaseResult, InvariantReport
from cortex.requirements import RequirementAuditEvaluation, TruthClaimsEvaluation
from cortex.stop_contract import StopContract
from cortex.stop_policy import StopBoundaryVerdict, StopVerdict
from cortex.stop_runtime import StopPathOutcome, StopPathRunner, _build_repair_targets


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


def test_stop_path_runner_separates_boundary_verdict_from_control_projection(monkeypatch) -> None:
    call_order: list[str] = []
    boundary_verdict = StopBoundaryVerdict(session_status="completed")
    projected_verdict = StopVerdict(
        session_status="completed",
        recommend_revert=False,
        proceed=True,
        feedback_mode="normal",
        terminate_session=False,
        stop_stage=None,
    )

    def fake_boundary_verdict(**kwargs):
        call_order.append("boundary")
        assert kwargs["challenge_ok"] is None
        assert kwargs["invariant_ok"] is None
        return boundary_verdict

    def fake_control_posture(**kwargs):
        call_order.append("control")
        assert kwargs["boundary_verdict"] is boundary_verdict
        assert kwargs["reconsider_required"] is False
        assert kwargs["terminate_session"] is False
        return projected_verdict

    monkeypatch.setattr("cortex.stop_runtime.compute_stop_boundary_verdict", fake_boundary_verdict)
    monkeypatch.setattr("cortex.stop_runtime.compute_stop_control_posture", fake_control_posture)

    runner = StopPathRunner(
        root=Path("."),
        store=object(),
        genome=SimpleNamespace(
            hooks=SimpleNamespace(
                mode="strict",
                fail_on_missing_challenge_coverage=False,
                fail_on_requirement_audit_gap=False,
                require_requirement_audit=False,
                require_evidence_for_passed_requirement=True,
                allow_message_stop_fallback=False,
            ),
            challenges=SimpleNamespace(require_coverage=False),
            invariants=SimpleNamespace(run_on_stop=False),
        ),
        challenges=SimpleNamespace(),
        invariants=SimpleNamespace(),
        graveyard=SimpleNamespace(record_failure=lambda **_: None),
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
    assert outcome.session_status == "completed"
    assert outcome.recommend_revert is False
    assert outcome.proceed is True
    assert outcome.feedback_mode == "normal"
    assert outcome.terminate_session is False
    assert outcome.stop_stage is None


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
