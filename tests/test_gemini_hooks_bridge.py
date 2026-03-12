from __future__ import annotations

import io
import json
import sqlite3
import sys
from pathlib import Path

import cortex_ops_cli.gemini_hooks as gemini_hooks
from cortex.executive import get_base_executive_function


class _FakeKernel:
    def __init__(self, *, result: dict[str, object]) -> None:
        self._result = result

    def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
        _ = event
        _ = payload
        return dict(self._result)


class _CapturingKernel:
    last_event: str | None = None
    last_payload: dict[str, object] | None = None

    def __init__(self, *, result: dict[str, object]) -> None:
        self._result = result

    def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
        _CapturingKernel.last_event = event
        _CapturingKernel.last_payload = dict(payload)
        return dict(self._result)


def _after_agent_output(
    result: dict[str, object],
    *,
    payload: dict[str, object] | None = None,
    prior_retry_pending: bool = False,
) -> dict[str, object]:
    return gemini_hooks._to_gemini_output(
        event="AfterAgent",
        payload={} if payload is None else dict(payload),
        result=dict(result),
        prior_retry_pending=prior_retry_pending,
    )


def _after_agent_control_class(payload: dict[str, object]) -> str:
    if payload.get("continue") is False:
        return "stop"
    if payload.get("decision") == "deny":
        return "deny"
    return "pass"


def test_gemini_bridge_maps_before_tool_policy_denial_to_deny(monkeypatch, capsys, tmp_project: Path) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(result={"proceed": False, "warnings": ["Retry budget exhausted"]}),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-1"})))

    assert gemini_hooks.main(["BeforeTool", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["decision"] == "deny"
    assert payload["reason"] == "Retry budget exhausted"


def test_gemini_bridge_surfaces_non_blocking_warnings_as_system_message(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": True,
                "warnings": [
                    "Top graveyard match resembles current approach",
                    "Invariant suite reported failures.",
                ],
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-2"})))

    assert gemini_hooks.main(["AfterTool", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "decision" not in payload
    assert "Top graveyard match resembles current approach" in payload["systemMessage"]
    assert "Invariant suite reported failures." in payload["systemMessage"]


def test_gemini_bridge_session_start_includes_additional_context(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _CapturingKernel(
            result={
                "warnings": ["Session initialized."],
                "completion_preview": "## Completion preview\n- If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line.",
                "context_blocks": ["part-a", "learned", "graveyard"],
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-start"})))

    assert gemini_hooks.main(["SessionStart", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["hookSpecificOutput"]["additionalContext"] == (
        "## Completion preview\n"
        "- If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line.\n\n"
        "part-a\n\nlearned\n\ngraveyard"
    )
    assert "Session initialized." in payload["systemMessage"]
    assert _CapturingKernel.last_event == "SessionStart"
    assert _CapturingKernel.last_payload == {
        "session_id": "sess-start",
        "runtime_mode": "gemini_native",
        "stop_trailer_marker": "STOP_FIELDS_JSON",
    }


def test_gemini_bridge_before_agent_keeps_part_b_without_completion_preview(monkeypatch, capsys) -> None:
    _part_a, part_b = get_base_executive_function()
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-before-agent"})))

    assert gemini_hooks.main(["BeforeAgent"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"hookSpecificOutput": {"additionalContext": part_b}}
    assert "Completion preview" not in payload["hookSpecificOutput"]["additionalContext"]


def test_gemini_bridge_returns_empty_payload_for_clean_pass(monkeypatch, capsys, tmp_project: Path) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(result={"proceed": True, "warnings": []}),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-3"})))

    assert gemini_hooks.main(["BeforeTool", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {}


def test_gemini_bridge_returns_exit_1_when_kernel_raises(monkeypatch, capsys, tmp_project: Path) -> None:
    class _FailKernel:
        def __init__(self, **_: object) -> None:
            pass

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            _ = event
            _ = payload
            raise RuntimeError("boom")

    monkeypatch.setattr(gemini_hooks, "CortexKernel", _FailKernel)
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-4"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 1
    output = capsys.readouterr()
    assert output.out == ""
    assert "Gemini bridge error: boom" in output.err


def test_gemini_bridge_stops_session_when_after_agent_retry_still_fails(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(result={"proceed": False, "warnings": ["Still failing"]}),
    )
    monkeypatch.setattr(
        sys,
        "stdin",
        io.StringIO(json.dumps({"session_id": "sess-4b", "stop_hook_active": True})),
    )

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["continue"] is False
    assert payload["stopReason"] == "Cortex stop path failed after retry. Manual review required."
    assert payload["systemMessage"] == "[cortex] Still failing"


def test_gemini_bridge_denies_after_agent_on_structured_gap_even_when_proceed_true(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": True,
                "warnings": ["No challenge_coverage provided in Stop payload."],
                "challenge_coverage_missing": True,
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-gap"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["decision"] == "deny"
    assert "challenge_coverage" in payload["reason"]


def test_gemini_bridge_after_agent_structured_stop_violation_has_marker_guidance(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": True,
                "warnings": ["Structured stop payload is required."],
                "structured_stop_violation": True,
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-structured-violation"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["decision"] == "deny"
    assert "STOP_FIELDS_JSON" in payload["reason"]


def test_gemini_bridge_after_agent_requirements_gap_uses_report_errors(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": True,
                "warnings": [
                    "Requirement audit reported gaps: requirement 'tests_ran' evidence is unverified: command not observed: pytest -q",
                    "Top graveyard match resembles current approach",
                ],
                "requirements_gate_gap": True,
                "requirement_audit_report": {
                    "ok": False,
                    "errors": ["requirement 'tests_ran' evidence is unverified: command not observed: pytest -q"],
                },
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-req-gap"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["decision"] == "deny"
    assert payload["reason"].startswith("Requirement evidence gaps:")
    assert payload["systemMessage"] == "[cortex] Requirement audit reported gaps: requirement 'tests_ran' evidence is unverified: command not observed: pytest -q\n[cortex] Top graveyard match resembles current approach"


def test_gemini_bridge_after_agent_terminates_on_terminal_identical_gap(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": False,
                "terminate_session": True,
                "stop_stage": "halt",
                "feedback_mode": "reconsider_approach",
                "objective_gap_state": "terminal_identical_gap",
                "objective_gap_reason": (
                    "Unresolved objective gap is identical across 3+ failed stops; bounded terminal control "
                    "is triggered because the same gap remains unresolved."
                ),
                "warnings": [
                    "Unresolved objective gap is identical across 3+ failed stops; bounded terminal control is triggered because the same gap remains unresolved."
                ],
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-terminal-identical"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["continue"] is False
    assert payload["stopReason"].startswith("Unresolved objective gap is identical across 3+ failed stops")


def test_gemini_bridge_after_agent_repair_stage_denies_without_shadow_policy_fields(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": False,
                "stop_stage": "repair",
                "warnings": ["Structured stop payload is required."],
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-stage-repair"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"decision": "deny", "reason": "Structured stop payload is required."}


def test_gemini_bridge_after_agent_denial_renders_short_kernel_repair_brief(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": False,
                "stop_stage": "repair",
                "warnings": [
                    "Requirement audit reported gaps: requirement 'BUGFIX' evidence is unverified.",
                    "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.",
                    "Top graveyard match resembles current approach",
                ],
                "repair_targets": [
                    {
                        "kind": "requirement_audit",
                        "gap_kind": "evidence_unverified",
                        "requirement_ids": ["BUGFIX"],
                        "message": "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.",
                    },
                    {
                        "kind": "truth_claims",
                        "gap_kind": "unverified",
                        "fields": ["tests_ran"],
                        "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: tests_ran.",
                    },
                    {
                        "kind": "challenge_coverage",
                        "gap_kind": "missing",
                        "categories": ["null_inputs"],
                        "message": "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs.",
                    },
                ],
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-repair-brief"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["decision"] == "deny"
    assert payload["reason"] == "Requirement audit reported gaps: requirement 'BUGFIX' evidence is unverified."
    assert payload["systemMessage"] == (
        "[cortex] Repair focus:\n"
        "[cortex] - Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.\n"
        "[cortex] - Keep `truth_claims` aligned with actual repository changes and executed commands, especially: tests_ran.\n"
        "[cortex] Top graveyard match resembles current approach"
    )
    assert "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs." not in payload["systemMessage"]
    assert "Completion preview" not in payload["systemMessage"]


def test_gemini_bridge_after_agent_reorient_stage_uses_objective_gap_reason(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": False,
                "stop_stage": "reorient",
                "feedback_mode": "reconsider_approach",
                "objective_gap_state": "stagnant",
                "objective_gap_reason": "Unresolved objective gap is unchanged across 2 failed stops; local activity is not reducing the real gap.",
                "warnings": [
                    "Unresolved objective gap is unchanged across 2 failed stops; local activity is not reducing the real gap.",
                    "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.",
                ],
                "repair_targets": [
                    {
                        "kind": "requirement_audit",
                        "gap_kind": "evidence_unverified",
                        "requirement_ids": ["BUGFIX"],
                        "message": "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.",
                    },
                    {
                        "kind": "truth_claims",
                        "gap_kind": "unverified",
                        "fields": ["tests_ran"],
                        "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: tests_ran.",
                    },
                ],
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-stage-reorient"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["decision"] == "deny"
    assert payload["reason"].startswith("Unresolved objective gap is unchanged across 2 failed stops")
    assert payload["systemMessage"] == (
        "[cortex] Repair focus:\n"
        "[cortex] - Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.\n"
        "[cortex] - Keep `truth_claims` aligned with actual repository changes and executed commands, especially: tests_ran."
    )


def test_gemini_bridge_after_agent_terminal_retry_stop_keeps_manual_review_stop_without_repair_brief(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": False,
                "stop_stage": "repair",
                "warnings": ["Still failing"],
                "repair_targets": [
                    {
                        "kind": "contract",
                        "contract_kind": "structured_stop",
                        "message": "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
                    }
                ],
            }
        ),
    )
    monkeypatch.setattr(
        sys,
        "stdin",
        io.StringIO(json.dumps({"session_id": "sess-terminal-no-brief", "stop_hook_active": True})),
    )

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["continue"] is False
    assert payload["stopReason"] == gemini_hooks.RETRY_STOP_REASON
    assert payload["systemMessage"] == "[cortex] Still failing"


def test_gemini_bridge_after_agent_missing_stop_hook_active_is_treated_as_false(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": True,
                "warnings": ["No challenge_coverage provided in Stop payload."],
                "challenge_coverage_missing": True,
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-gap-no-flag"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["decision"] == "deny"
    assert "continue" not in payload


def test_gemini_adapter_caveat_lane_halts_when_prior_after_agent_failure_exists_without_stop_hook_flag(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "_session_has_pending_after_agent_retry",
        lambda **_: True,
    )
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": True,
                "warnings": ["No challenge_coverage provided in Stop payload."],
                "challenge_coverage_missing": True,
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-gap-no-flag"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["continue"] is False
    assert payload["stopReason"] == gemini_hooks.RETRY_STOP_REASON


def test_gemini_bridge_allows_retry_turn_when_stop_hook_active_true_and_stop_passes(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": True,
                "warnings": ["Using challenge_coverage from payload.stop_fields."],
                "challenge_report": {"ok": True},
                "challenge_coverage_missing": False,
                "requirements_gate_gap": False,
                "structured_stop_violation": False,
            }
        ),
    )
    monkeypatch.setattr(
        sys,
        "stdin",
        io.StringIO(json.dumps({"session_id": "sess-retry-pass", "stop_hook_active": True})),
    )

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"systemMessage": "[cortex] Using challenge_coverage from payload.stop_fields."}


def test_gemini_bridge_stops_session_on_invariant_failure(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": False,
                "warnings": ["Invariant suite reported failures."],
                "invariant_report": {"ok": False},
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-stop"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {
        "continue": False,
        "stopReason": "Invariant suite reported failures.",
    }


def test_gemini_bridge_after_agent_stuck_result_stops_without_retry_prompt(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(
            result={
                "proceed": False,
                "feedback_mode": "stuck",
                "stuck_declared": True,
                "stuck_declaration": {
                    "check": "truth_claims",
                    "approaches_tried": ["git status", "re-read stop diagnostics"],
                    "obstacle": "session-scoped delta does not show the claimed file",
                },
                "requirements_gate_gap": True,
                "warnings": [
                    "Truth claims reported gaps: truth_claims.modified_files not observed in repository changes: src/claimed.py"
                ],
            }
        ),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-stuck"})))

    assert gemini_hooks.main(["AfterAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["continue"] is False
    assert payload["stopReason"] == (
        "Cortex reported stuck on truth_claims: session-scoped delta does not show the claimed file"
    )
    assert payload["systemMessage"] == (
        "[cortex] Truth claims reported gaps: "
        "truth_claims.modified_files not observed in repository changes: src/claimed.py"
    )


def test_gemini_after_agent_clean_pass_control_class_ignores_warning_witness_variation() -> None:
    base = {
        "proceed": True,
        "stop_stage": None,
        "feedback_mode": "normal",
        "terminate_session": False,
        "objective_gap_state": None,
        "stuck_declared": False,
        "structured_stop_violation": False,
        "challenge_coverage_missing": False,
        "requirements_gate_gap": False,
        "challenge_report": {"ok": True},
    }

    quiet = _after_agent_output({**base, "warnings": []})
    warned = _after_agent_output(
        {
            **base,
            "warnings": [
                "Top graveyard match resembles current approach",
                "Truth claims were already checked against the changed files.",
            ],
        }
    )

    assert _after_agent_control_class(quiet) == "pass"
    assert _after_agent_control_class(warned) == "pass"
    assert quiet == {}
    assert "decision" not in warned
    assert "continue" not in warned
    assert warned["systemMessage"] == (
        "[cortex] Top graveyard match resembles current approach\n"
        "[cortex] Truth claims were already checked against the changed files."
    )


def test_gemini_after_agent_reorient_control_class_ignores_witness_variation() -> None:
    base = {
        "proceed": False,
        "stop_stage": "reorient",
        "feedback_mode": "reconsider_approach",
        "terminate_session": False,
        "objective_gap_state": "stagnant",
        "stuck_declared": False,
        "structured_stop_violation": False,
        "challenge_coverage_missing": False,
        "requirements_gate_gap": False,
        "challenge_report": {"ok": True},
    }

    first = _after_agent_output(
        {
            **base,
            "objective_gap_reason": "The unresolved completion gap is unchanged across repeated attempts.",
            "warnings": ["The unresolved completion gap is unchanged across repeated attempts."],
            "repair_targets": [
                {"message": "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX."},
                {"message": "Keep `truth_claims` aligned with executed commands."},
            ],
        }
    )
    second = _after_agent_output(
        {
            **base,
            "objective_gap_reason": "The unresolved completion gap is still stagnant after a different witness bundle.",
            "warnings": ["The unresolved completion gap is still stagnant after a different witness bundle."],
            "repair_targets": [
                {"message": "Switch to a different mechanism before retrying."},
            ],
        }
    )

    assert _after_agent_control_class(first) == "deny"
    assert _after_agent_control_class(second) == "deny"
    assert first["reason"] != second["reason"]
    assert first["systemMessage"] != second["systemMessage"]


def test_gemini_after_agent_gate_driven_deny_control_class_ignores_report_witness_variation() -> None:
    base = {
        "proceed": True,
        "stop_stage": None,
        "feedback_mode": "normal",
        "terminate_session": False,
        "objective_gap_state": None,
        "stuck_declared": False,
        "structured_stop_violation": False,
        "challenge_coverage_missing": False,
        "requirements_gate_gap": True,
        "challenge_report": {"ok": True},
    }

    requirement_case = _after_agent_output(
        {
            **base,
            "warnings": ["Requirement audit reported gaps: requirement 'BUGFIX' evidence is unverified."],
            "requirement_audit_report": {
                "ok": False,
                "errors": ["requirement 'BUGFIX' evidence is unverified"],
            },
            "repair_targets": [
                {"message": "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX."},
            ],
        }
    )
    truth_case = _after_agent_output(
        {
            **base,
            "warnings": ["Truth claims reported gaps: src/app.py was not observed."],
            "truth_claims_report": {
                "ok": False,
                "errors": ["src/app.py was not observed."],
            },
            "repair_targets": [
                {"message": "Keep `truth_claims` aligned with the observed repository delta."},
            ],
        }
    )

    assert _after_agent_control_class(requirement_case) == "deny"
    assert _after_agent_control_class(truth_case) == "deny"
    assert requirement_case["reason"] != truth_case["reason"]
    assert requirement_case["systemMessage"] != truth_case["systemMessage"]


def test_gemini_after_agent_halt_control_class_ignores_witness_variation() -> None:
    base = {
        "proceed": False,
        "stop_stage": "halt",
        "feedback_mode": "reconsider_approach",
        "terminate_session": True,
        "objective_gap_state": "terminal_identical_gap",
        "stuck_declared": False,
        "structured_stop_violation": False,
        "challenge_coverage_missing": False,
        "requirements_gate_gap": False,
        "challenge_report": {"ok": True},
    }

    first = _after_agent_output(
        {
            **base,
            "objective_gap_reason": "The unresolved completion gap is identical across 3+ failed stops.",
            "warnings": ["The unresolved completion gap is identical across 3+ failed stops."],
        }
    )
    second = _after_agent_output(
        {
            **base,
            "objective_gap_reason": "The unresolved completion gap is still terminal after a different witness narrative.",
            "warnings": ["The unresolved completion gap is still terminal after a different witness narrative."],
        }
    )

    assert _after_agent_control_class(first) == "stop"
    assert _after_agent_control_class(second) == "stop"
    assert first["stopReason"] != second["stopReason"]


def test_gemini_after_agent_stuck_control_class_ignores_witness_variation() -> None:
    base = {
        "proceed": False,
        "stop_stage": None,
        "feedback_mode": "stuck",
        "terminate_session": False,
        "objective_gap_state": None,
        "stuck_declared": True,
        "structured_stop_violation": False,
        "challenge_coverage_missing": False,
        "requirements_gate_gap": True,
    }

    first = _after_agent_output(
        {
            **base,
            "stuck_declaration": {
                "check": "truth_claims",
                "approaches_tried": ["git status", "re-read stop diagnostics"],
                "obstacle": "session-scoped delta does not show the claimed file",
            },
            "warnings": [
                "Truth claims reported gaps: truth_claims.modified_files not observed in repository changes: src/claimed.py"
            ],
        }
    )
    second = _after_agent_output(
        {
            **base,
            "stuck_declaration": {
                "check": "requirement_audit",
                "approaches_tried": ["pytest -q", "git diff --name-only"],
                "obstacle": "requirement witness still does not prove the claimed command",
            },
            "warnings": [
                "Requirement audit reported gaps: requirement 'tests_ran' evidence is unverified."
            ],
        }
    )

    assert _after_agent_control_class(first) == "stop"
    assert _after_agent_control_class(second) == "stop"
    assert first["stopReason"] != second["stopReason"]
    assert first["systemMessage"] != second["systemMessage"]


def test_gemini_bridge_before_agent_injects_persistent_anchor(monkeypatch, capsys, tmp_project: Path) -> None:
    class _FailIfCalled:
        def __init__(self, **_: object) -> None:
            pass

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            raise AssertionError(f"dispatch should not be called for {event}: {payload}")

    monkeypatch.setattr(gemini_hooks, "CortexKernel", _FailIfCalled)
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-4c"})))

    assert gemini_hooks.main(["BeforeAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "hookSpecificOutput" in payload
    additional = payload["hookSpecificOutput"]["additionalContext"]
    _part_a, part_b = get_base_executive_function()
    assert additional == part_b
    assert "## Implementation Notes" not in additional
    assert "SOUL.md" not in additional


def test_gemini_bridge_before_agent_skips_duplicate_anchor_if_payload_already_contains_it(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    class _FailIfCalled:
        def __init__(self, **_: object) -> None:
            pass

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            raise AssertionError(f"dispatch should not be called for {event}: {payload}")

    monkeypatch.setattr(gemini_hooks, "CortexKernel", _FailIfCalled)
    _part_a, part_b = get_base_executive_function()
    monkeypatch.setattr(
        sys,
        "stdin",
        io.StringIO(json.dumps({"session_id": "sess-dup", "prompt": f"user prompt\n\n{part_b}"})),
    )

    assert gemini_hooks.main(["BeforeAgent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {}


def test_gemini_bridge_before_agent_anchor_output_is_constant_across_turns(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    class _FailIfCalled:
        def __init__(self, **_: object) -> None:
            pass

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            raise AssertionError(f"dispatch should not be called for {event}: {payload}")

    monkeypatch.setattr(gemini_hooks, "CortexKernel", _FailIfCalled)
    _part_a, part_b = get_base_executive_function()
    for idx in range(5):
        monkeypatch.setattr(
            sys,
            "stdin",
            io.StringIO(json.dumps({"session_id": "sess-repeat", "prompt": f"turn-{idx}"})),
        )
        assert gemini_hooks.main(["BeforeAgent", "--root", str(tmp_project)]) == 0
        payload = json.loads(capsys.readouterr().out)
        assert payload == {"hookSpecificOutput": {"additionalContext": part_b}}


def test_session_has_pending_after_agent_retry_reads_latest_stop_event(tmp_path: Path) -> None:
    db_path = tmp_path / "cortex.db"
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE sessions (
                session_id TEXT PRIMARY KEY,
                status TEXT NOT NULL,
                metadata_json TEXT NOT NULL
            )
            """
        )
        conn.execute(
            "INSERT INTO sessions (session_id, status, metadata_json) VALUES (?, ?, ?)",
            (
                "sess-1",
                "pass",
                json.dumps({"hook": "Stop", "stop_stage": "repair"}),
            ),
        )
        conn.commit()

    assert (
        gemini_hooks._session_has_pending_after_agent_retry(
            root=tmp_path,
            db_path=str(db_path),
            session_id="sess-1",
        )
        is True
    )

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "UPDATE sessions SET metadata_json = ?, status = ? WHERE session_id = ?",
            (
                json.dumps(
                    {
                        "structured_stop_violation": False,
                        "challenge_coverage_missing": False,
                        "requirements_gate_gap": False,
                        "stop_stage": None,
                        "challenge_ok": True,
                        "hook": "Stop",
                    }
                ),
                "pass",
                "sess-1",
            ),
        )
        conn.commit()

    assert (
        gemini_hooks._session_has_pending_after_agent_retry(
            root=tmp_path,
            db_path=str(db_path),
            session_id="sess-1",
        )
        is False
    )

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "UPDATE sessions SET metadata_json = ?, status = ? WHERE session_id = ?",
            (
                json.dumps(
                    {
                        "feedback_mode": "stuck",
                        "stop_stage": None,
                        "stuck_declared": True,
                        "requirements_gate_gap": True,
                        "hook": "Stop",
                    }
                ),
                "stuck",
                "sess-1",
            ),
        )
        conn.commit()

    assert (
        gemini_hooks._session_has_pending_after_agent_retry(
            root=tmp_path,
            db_path=str(db_path),
            session_id="sess-1",
        )
        is False
    )


def test_gemini_fallback_session_id_is_stable_without_timestamp(tmp_project: Path) -> None:
    first = gemini_hooks._ensure_session_id(
        {
            "cwd": str(tmp_project),
            "transcript_path": "transcripts/session-a.json",
            "hook_event_name": "AfterAgent",
            "timestamp": "2026-03-08T01:00:00Z",
        },
        event="AfterAgent",
    )
    second = gemini_hooks._ensure_session_id(
        {
            "cwd": str(tmp_project),
            "transcript_path": "transcripts/session-a.json",
            "hook_event_name": "AfterAgent",
            "timestamp": "2026-03-08T01:00:05Z",
        },
        event="AfterAgent",
    )

    assert first["session_id"] == second["session_id"]


def test_gemini_bridge_ignores_unrecognized_hook_events(monkeypatch, capsys, tmp_project: Path) -> None:
    class _FailIfCalled:
        def __init__(self, **_: object) -> None:
            pass

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            raise AssertionError(f"dispatch should not be called for {event}: {payload}")

    monkeypatch.setattr(gemini_hooks, "CortexKernel", _FailIfCalled)
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-future"})))

    assert gemini_hooks.main(["FutureHookEvent", "--root", str(tmp_project)]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {}


def test_gemini_bridge_adds_deterministic_session_id_when_missing(
    monkeypatch, capsys, tmp_project: Path
) -> None:
    captured: dict[str, object] = {}

    class _CaptureKernel:
        def __init__(self, **_: object) -> None:
            pass

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            captured["event"] = event
            captured["session_id"] = payload.get("session_id")
            return {"proceed": True, "warnings": []}

    monkeypatch.setattr(gemini_hooks, "CortexKernel", _CaptureKernel)
    monkeypatch.setattr(
        sys,
        "stdin",
        io.StringIO(
            json.dumps(
                {
                    "timestamp": "2026-03-04T00:00:00Z",
                    "transcript_path": "transcripts/sess.json",
                    "cwd": "workspace/project_a",
                }
            )
        ),
    )

    assert gemini_hooks.main(["AfterTool", "--root", str(tmp_project)]) == 0
    output = capsys.readouterr()
    assert json.loads(output.out) == {}
    assert str(captured.get("event")) == "AfterTool"
    assert str(captured.get("session_id", "")).startswith("gemini-fallback-")
    assert "missing session_id" in output.err


def test_gemini_bridge_uses_sys_argv_when_called_as_module(monkeypatch, capsys, tmp_project: Path) -> None:
    monkeypatch.setattr(
        gemini_hooks,
        "CortexKernel",
        lambda **_: _FakeKernel(result={"proceed": True, "warnings": []}),
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps({"session_id": "sess-5"})))
    monkeypatch.setattr(
        sys,
        "argv",
        ["gemini_hooks.py", "BeforeTool", "--root", str(tmp_project)],
    )

    assert gemini_hooks.main() == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {}
