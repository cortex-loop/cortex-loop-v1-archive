from __future__ import annotations

import json
from argparse import Namespace
from pathlib import Path

import pytest

import cortex_ops_cli.openai_app_server_bridge as bridge


class _FakeKernel:
    def __init__(self) -> None:
        self.calls: list[tuple[str, dict[str, object]]] = []

    def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
        self.calls.append((event, dict(payload)))
        if event == "pre_tool_use":
            return {"proceed": payload.get("tool_name") != "file_change"}
        if event == "stop":
            return {"session_status": "completed"}
        return {"proceed": True}


def _assisted_control_class(payload: dict[str, object]) -> tuple[bool, int, str]:
    return (
        bool(payload.get("correction_triggered")),
        int(payload.get("turn_attempt_count") or 0),
        str(payload.get("assisted_terminal_state") or ""),
    )


def _assisted_stop_surface(payload: dict[str, object]) -> dict[str, object]:
    return {
        "session_status": payload.get("session_status"),
        "proceed": bool(payload.get("proceed")),
        "feedback_mode": payload.get("feedback_mode"),
        "terminate_session": bool(payload.get("terminate_session")),
        "stop_stage": payload.get("stop_stage"),
        "objective_gap_state": payload.get("objective_gap_state"),
        "stuck_declared": bool(payload.get("stuck_declared")),
        "assisted_terminal_state": payload.get("assisted_terminal_state"),
    }


def _assisted_turn_result(*, turn_id: str, text: str) -> dict[str, object]:
    return {
        "thread_id": "thread-assisted",
        "turn_id": turn_id,
        "text": text,
        "coverage_gaps": [],
        "duplicate_turn_completed_count": 0,
        "approval_requests": [],
        "command_completion_items": [],
        "elapsed_seconds": 0.2,
        "command_surface": {},
    }


def _run_assisted_output(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    tmp_path: Path,
    *,
    stop_results: list[dict[str, object]],
    turn_results: list[dict[str, object]],
    session_start_result: dict[str, object] | None = None,
) -> tuple[dict[str, object], list[str], list[tuple[str, dict[str, object]]]]:
    class _SequencedKernel:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []
            self._stop_results = iter(stop_results)

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                return (
                    {"context_blocks": ["Executive anchor"], "warnings": []}
                    if session_start_result is None
                    else dict(session_start_result)
                )
            if event == "stop":
                return dict(next(self._stop_results))
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    fake_kernel = _SequencedKernel()
    prompts: list[str] = []
    turn_iter = iter(turn_results)

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )

    def _fake_execute_thread_turn(**kwargs: object) -> dict[str, object]:
        prompts.append(str(kwargs["prompt"]))
        return dict(next(turn_iter))

    monkeypatch.setattr(bridge, "_execute_thread_turn", _fake_execute_thread_turn)

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug",
        timeout_seconds=1.0,
        required_requirement_ids=[],
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)
    assert rc == 0
    return out, prompts, fake_kernel.calls


def test_kernel_pretool_decision_maps_command_execution_to_pre_tool_use() -> None:
    kernel = _FakeKernel()
    proceed, result = bridge._kernel_pretool_decision(
        kernel=kernel,
        session_id="thread-1",
        method=bridge.COMMAND_APPROVAL_METHOD,
        params={
            "approvalId": "approval-1",
            "itemId": "item-1",
            "command": "python3 -c 'print(42)'",
            "cwd": "/tmp/work",
            "reason": "run command",
            "networkApprovalContext": {"host": "example.com"},
            "proposedExecpolicyAmendment": {"add": ["network"]},
            "proposedNetworkPolicyAmendments": [{"action": "allow", "host": "example.com"}],
        },
    )
    assert proceed is True
    assert result["proceed"] is True
    assert kernel.calls[0][0] == "pre_tool_use"
    assert kernel.calls[0][1]["tool_name"] == "command_execution"
    assert kernel.calls[0][1]["approval_id"] == "approval-1"
    assert kernel.calls[0][1]["item_id"] == "item-1"
    assert kernel.calls[0][1]["cwd"] == "/tmp/work"
    assert kernel.calls[0][1]["reason"] == "run command"
    assert kernel.calls[0][1]["network_approval_context_present"] is True
    assert kernel.calls[0][1]["proposed_execpolicy_amendment_present"] is True
    assert kernel.calls[0][1]["proposed_network_policy_amendments_present"] is True


def test_kernel_pretool_decision_marks_command_additional_permissions_when_present() -> None:
    kernel = _FakeKernel()
    proceed, result = bridge._kernel_pretool_decision(
        kernel=kernel,
        session_id="thread-2",
        method=bridge.COMMAND_APPROVAL_METHOD,
        params={
            "reason": "network access",
            "command": "curl https://example.com",
            "additionalPermissions": {"network": {"enabled": True}},
        },
    )
    assert proceed is True
    assert result["proceed"] is True
    assert kernel.calls[0][0] == "pre_tool_use"
    assert kernel.calls[0][1]["tool_name"] == "command_execution"
    assert kernel.calls[0][1]["reason"] == "network access"
    assert kernel.calls[0][1]["additional_permissions_present"] is True


def test_approval_handler_for_kernel_allows_explicit_structured_transport_override() -> None:
    class _TransportKernel:
        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            assert event == "pre_tool_use"
            assert payload["tool_name"] == "command_execution"
            return {
                "proceed": True,
                "approval_transport": {
                    "applyNetworkPolicyAmendment": {
                        "network_policy_amendment": {"action": "allow", "host": "example.com"}
                    }
                },
            }

    coverage_gaps: list[str] = []
    handler = bridge._approval_handler_for_kernel(
        kernel=_TransportKernel(),
        coverage_gaps=coverage_gaps,
        session_id_holder={"value": "thread-transport"},
    )

    decision, metadata = handler(
        bridge.COMMAND_APPROVAL_METHOD,
        {"threadId": "thread-transport", "command": "curl https://example.com"},
    )

    assert decision == {
        "applyNetworkPolicyAmendment": {
            "network_policy_amendment": {"action": "allow", "host": "example.com"}
        }
    }
    assert metadata["approval_transport"] == decision
    assert coverage_gaps == []


def test_approval_handler_for_kernel_defaults_file_change_to_accept_when_kernel_proceeds() -> None:
    class _AllowingKernel:
        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            assert event == "pre_tool_use"
            assert payload["tool_name"] == "file_change"
            return {"proceed": True}

    coverage_gaps: list[str] = []
    handler = bridge._approval_handler_for_kernel(
        kernel=_AllowingKernel(),
        coverage_gaps=coverage_gaps,
        session_id_holder={"value": "thread-file-change"},
    )

    decision, metadata = handler(
        bridge.FILE_CHANGE_APPROVAL_METHOD,
        {
            "threadId": "thread-file-change",
            "reason": "Need write approval",
        },
    )

    assert decision == "accept"
    assert metadata["proceed"] is True
    assert coverage_gaps == []


def test_probe_approval_blocking_reports_gap_when_decline_is_not_blocking(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "turn_id": "t1",
            "thread_id": "th1",
            "approval_requests": [{"method": bridge.COMMAND_APPROVAL_METHOD}],
            "command_completion_items": [
                {"status": "completed", "exit_code": 0, "aggregated_output": "42"}
            ],
        },
    )
    args = Namespace(
        codex_bin="codex",
        cwd=".",
        prompt="probe",
        model=None,
        timeout_seconds=1.0,
    )
    rc = bridge._probe_approval_blocking(args)
    payload = json.loads(capsys.readouterr().out)
    assert rc == 2
    assert payload["ok"] is False
    assert "pre_tool_use_nonblocking_approval" in payload["coverage_gaps"]
    assert "pre_tool_use_nonblocking_approval" in payload["hard_coverage_gaps"]


def test_probe_approval_blocking_treats_missing_approval_observation_as_limitation(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "turn_id": "t-limit",
            "thread_id": "th-limit",
            "approval_requests": [],
            "command_completion_items": [],
        },
    )
    args = Namespace(
        codex_bin="codex",
        cwd=".",
        prompt="probe",
        model=None,
        timeout_seconds=1.0,
    )
    rc = bridge._probe_approval_blocking(args)
    payload = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert payload["ok"] is True
    assert "pre_tool_use_approval_not_observed" in payload["coverage_gaps"]
    assert payload["hard_coverage_gaps"] == []
    assert "pre_tool_use_approval_not_observed" in payload["limitation_gaps"]


def test_probe_approval_blocking_passes_when_decline_marks_command_declined(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "turn_id": "t2",
            "thread_id": "th2",
            "approval_requests": [{"method": bridge.COMMAND_APPROVAL_METHOD}],
            "command_completion_items": [
                {"status": "declined", "exit_code": None, "aggregated_output": ""}
            ],
        },
    )
    args = Namespace(
        codex_bin="codex",
        cwd=".",
        prompt="probe",
        model=None,
        timeout_seconds=1.0,
    )
    rc = bridge._probe_approval_blocking(args)
    payload = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert payload["ok"] is True
    assert payload["coverage_gaps"] == []


def test_probe_approval_blocking_classifies_file_change_decline_as_blocking(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "turn_id": "t-file",
            "thread_id": "th-file",
            "approval_requests": [{"method": bridge.FILE_CHANGE_APPROVAL_METHOD}],
            "command_completion_items": [],
            "file_change_completion_items": [{"status": "declined"}],
        },
    )
    args = Namespace(
        codex_bin="codex",
        cwd=".",
        prompt="probe",
        model=None,
        timeout_seconds=1.0,
        approval_method="file_change",
    )
    rc = bridge._probe_approval_blocking(args)
    payload = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert payload["ok"] is True
    assert payload["approval_method_kind"] == "file_change"
    assert payload["cases"][0]["classification"] == "blocked_decline_observed"


def test_run_mode_calls_stop_once_with_final_turn_text(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    fake_kernel = _FakeKernel()
    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-xyz",
            "turn_id": "turn-xyz",
            "text": "final answer",
            "coverage_gaps": ["example_gap"],
            "duplicate_turn_completed_count": 2,
            "approval_requests": [{"method": bridge.COMMAND_APPROVAL_METHOD}],
            "command_completion_items": [],
            "elapsed_seconds": 0.5,
        },
    )

    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )
    rc = bridge._run_mode(args)
    out = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert out["ok"] is True
    assert out["runtime_mode"] == bridge.RUNTIME_MODE_NATIVE
    assert out["text"] == "final answer"
    assert out["duplicate_turn_completed_count"] == 2
    assert out["stop_fields_present"] is False
    assert out["stop_fields_parse_error"] == ""
    assert out["stop_fields_source"] == "none"
    assert all(event != "session_start" for event, _payload in fake_kernel.calls)
    stop_calls = [entry for entry in fake_kernel.calls if entry[0] == "stop"]
    assert len(stop_calls) == 1
    assert stop_calls[0][1]["last_assistant_message"] == "final answer"
    assert "stop_fields" not in stop_calls[0][1]


def test_run_assisted_mode_uses_session_start_context_and_one_bounded_correction(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithAssistedCorrection:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []
            self.stop_calls = 0

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                assert payload["required_requirement_ids"] == ["BUGFIX", "TEST"]
                return {
                    "required_requirement_ids": ["BUGFIX", "TEST"],
                    "context_blocks": ["Identity preamble", "Executive anchor"],
                    "completion_preview": (
                        "## Completion preview\n"
                        "- If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line.\n"
                        "- `challenge_coverage` must be category-specific for: null_inputs, boundary_values, error_handling, graveyard_regression.\n"
                        "- If you include `requirement_audit`; cover: BUGFIX, TEST; every `pass` item needs evidence; every `fail` item needs a real `gap`.\n"
                        "- If you include `truth_claims`, keep them aligned with actual repo changes and commands run."
                    ),
                    "evidence_expectation": (
                        "Evidence expectation: for `challenge_coverage`, passed `requirement_audit.items`, and any `truth_claims`, "
                        "use repo-relative file refs (with or without line numbers) or `cmd:` markers. Prose-only summaries, pytest node ids, "
                        "and other unverifiable narrative do not count. If something remains failed, use a real `gap` instead of "
                        "pass-shaped evidence."
                    ),
                    "warnings": ["Relevant graveyard match found."],
                }
            if event == "stop":
                self.stop_calls += 1
                if self.stop_calls == 1:
                    return {
                        "enforcement_pass": False,
                        "proceed": False,
                        "feedback_mode": "reconsider_approach",
                        "terminate_session": False,
                        "stop_stage": "reorient",
                        "objective_gap_reason": "The unresolved completion gap did not materially move.",
                        "objective_gap_signature": {
                            "contract": [],
                            "challenges": [
                                "null_inputs:missing",
                                "boundary_values:missing",
                                "error_handling:missing",
                                "graveyard_regression:missing",
                            ],
                            "requirements": ["BUGFIX:evidence_missing", "TEST:evidence_missing"],
                            "truth_claims": [],
                            "invariants": [],
                        },
                        "repair_targets": [
                            {
                                "kind": "challenge_coverage",
                                "gap_kind": "missing",
                                "categories": [
                                    "null_inputs",
                                    "boundary_values",
                                    "error_handling",
                                    "graveyard_regression",
                                ],
                                "message": "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs, boundary_values, error_handling, graveyard_regression.",
                            },
                            {
                                "kind": "requirement_audit",
                                "gap_kind": "evidence_missing",
                                "requirement_ids": ["BUGFIX", "TEST"],
                                "message": "Add `evidence` arrays for passed `requirement_audit.items`: BUGFIX, TEST.",
                            },
                        ],
                        "warnings": ["Requirement audit reported missing verification."],
                        "requirement_audit_diagnostics": ["TEST still lacks repo-verifiable evidence."],
                    }
                return {
                    "session_status": "completed",
                    "proceed": True,
                    "feedback_mode": "normal",
                    "terminate_session": False,
                    "stop_stage": None,
                    "objective_gap_reason": "",
                }
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    fake_kernel = _KernelWithAssistedCorrection()
    prompts: list[str] = []
    turn_results = iter(
        [
            {
                "thread_id": "thread-assisted",
                "turn_id": "turn-1",
                "text": "First attempt",
                "coverage_gaps": [],
                "duplicate_turn_completed_count": 0,
                "approval_requests": [],
                "command_completion_items": [],
                "elapsed_seconds": 0.2,
                "command_surface": {},
            },
            {
                "thread_id": "thread-assisted",
                "turn_id": "turn-2",
                "text": (
                    "Fixed.\n"
                    'STOP_FIELDS_JSON: {"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["a.py:1"]},'
                    '"boundary_values":{"covered":true,"evidence":["cmd:pytest -q"]},'
                    '"error_handling":{"covered":true,"evidence":["cmd:pytest -q"]},'
                    '"graveyard_regression":{"covered":true,"evidence":["tests/test_a.py:1"]}},'
                    '"truth_claims":{"modified_files":["a.py"],"tests_ran":["pytest -q"]}}'
                ),
                "coverage_gaps": [],
                "duplicate_turn_completed_count": 0,
                "approval_requests": [],
                "command_completion_items": [],
                "elapsed_seconds": 0.3,
                "command_surface": {},
            },
        ]
    )

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )

    def _fake_execute_thread_turn(**kwargs: object) -> dict[str, object]:
        prompts.append(str(kwargs["prompt"]))
        return next(turn_results)

    monkeypatch.setattr(bridge, "_execute_thread_turn", _fake_execute_thread_turn)

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug",
        timeout_seconds=1.0,
        required_requirement_ids=["BUGFIX", "TEST"],
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["runtime_mode"] == bridge.RUNTIME_MODE_ASSISTED
    assert out["turn_attempt_count"] == 2
    assert out["correction_triggered"] is True
    assert out["assisted_terminal_state"] == bridge.ASSISTED_TERMINAL_STATE_COMPLETED
    assert out["session_start_completion_preview_present"] is True
    assert out["session_start_evidence_expectation_present"] is True
    assert out["session_start_required_requirement_ids"] == ["BUGFIX", "TEST"]
    assert out["session_start_completion_preview_line_count"] == 5
    assert out["session_start_context_block_count"] == 2
    assert out["initial_stop_stage"] == "reorient"
    assert out["initial_repair_targets"] == [
        {
            "kind": "challenge_coverage",
            "gap_kind": "missing",
            "categories": [
                "null_inputs",
                "boundary_values",
                "error_handling",
                "graveyard_regression",
            ],
            "message": "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs, boundary_values, error_handling, graveyard_regression.",
        },
        {
            "kind": "requirement_audit",
            "gap_kind": "evidence_missing",
            "requirement_ids": ["BUGFIX", "TEST"],
            "message": "Add `evidence` arrays for passed `requirement_audit.items`: BUGFIX, TEST.",
        },
    ]
    assert out["text"].startswith("Fixed.")
    assert len(prompts) == 2
    assert "Cortex assisted runtime is active for this run." in prompts[0]
    assert prompts[0].count("## Completion preview") == 1
    assert prompts[0].count("Evidence expectation:") == 1
    assert prompts[0].index("## Completion preview") < prompts[0].index("Cortex session context:")
    assert prompts[0].index("## Completion preview") < prompts[0].index("Identity preamble")
    assert prompts[0].index("Evidence expectation:") < prompts[0].index("Cortex session context:")
    assert prompts[0].index("Evidence expectation:") > prompts[0].index("## Completion preview")
    assert "Identity preamble" in prompts[0]
    assert "If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line." in prompts[0]
    assert "`challenge_coverage` must be category-specific for: null_inputs, boundary_values, error_handling, graveyard_regression." in prompts[0]
    assert "If you include `requirement_audit`; cover: BUGFIX, TEST; every `pass` item needs evidence; every `fail` item needs a real `gap`." in prompts[0]
    assert "If you include `truth_claims`, keep them aligned with actual repo changes and commands run." in prompts[0]
    assert "repo-relative file refs (with or without line numbers) or `cmd:` markers" in prompts[0]
    assert "pytest node ids" in prompts[0]
    assert "one bounded corrective attempt" in prompts[1]
    assert (
        "The prior attempt did not materially change the completion gap; change mechanism before claiming completion again."
        in prompts[1]
    )
    assert "The unresolved completion gap did not materially move." not in prompts[1]
    assert "Primary repair targets:" in prompts[1]
    assert "Residual stop findings:" in prompts[1]
    assert "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs, boundary_values, error_handling, graveyard_regression." in prompts[1]
    assert "Add `evidence` arrays for passed `requirement_audit.items`: BUGFIX, TEST." in prompts[1]
    assert "Requirement audit: TEST still lacks repo-verifiable evidence." in prompts[1]
    assert "## Completion preview" not in prompts[1]
    assert "cover: BUGFIX, TEST" not in prompts[1]
    assert [event for event, _payload in fake_kernel.calls].count("session_start") == 1
    assert [event for event, _payload in fake_kernel.calls].count("stop") == 2


def test_parse_args_run_assisted_accepts_required_requirement_ids() -> None:
    args = bridge._parse_args(
        [
            "run-assisted",
            "--prompt",
            "repair the bug",
            "--required-requirement-id",
            "BUGFIX",
            "--required-requirement-id",
            "TEST",
        ]
    )

    assert args.command == "run-assisted"
    assert args.required_requirement_ids == ["BUGFIX", "TEST"]


def test_run_assisted_mode_does_not_infer_requirement_ids_from_prompt(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithoutInference:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                assert "required_requirement_ids" not in payload
                return {
                    "required_requirement_ids": [],
                    "context_blocks": ["Executive anchor"],
                    "warnings": [],
                }
            if event == "stop":
                return {"session_status": "completed", "proceed": True, "feedback_mode": "normal", "stop_stage": None}
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    fake_kernel = _KernelWithoutInference()

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )
    monkeypatch.setattr(
        bridge,
        "_execute_thread_turn",
        lambda **_: {
            "thread_id": "thread-assisted",
            "turn_id": "turn-1",
            "text": (
                "Closed.\n"
                'STOP_FIELDS_JSON: {"truth_claims":{"modified_files":["src/app.py"],"tests_ran":["python -m pytest -q tests/test_app.py"]}}'
            ),
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
            "command_surface": {},
        },
    )

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug and make sure BUGFIX and TEST are satisfied",
        timeout_seconds=1.0,
        required_requirement_ids=[],
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["ok"] is True
    assert out["session_start_required_requirement_ids"] == []
    session_start_calls = [payload for event, payload in fake_kernel.calls if event == "session_start"]
    assert session_start_calls == [
        {
            "session_id": "thread-assisted",
            "task": "repair the bug and make sure BUGFIX and TEST are satisfied",
            "objective": "repair the bug and make sure BUGFIX and TEST are satisfied",
            "runtime_mode": bridge.RUNTIME_MODE_ASSISTED,
            "stop_trailer_marker": "STOP_FIELDS_JSON",
        }
    ]


def test_run_assisted_mode_uses_profile_required_requirement_ids_when_cli_ids_absent(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithProfileContract:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                assert payload["required_requirement_ids"] == ["BUGFIX", "TEST", "VERIFY", "CLEANUP", "DOCS"]
                return {
                    "required_requirement_ids": ["BUGFIX", "TEST", "VERIFY", "CLEANUP", "DOCS"],
                    "context_blocks": ["Executive anchor"],
                    "completion_preview": (
                        "## Completion preview\n"
                        "- If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line.\n"
                        "- If you include `requirement_audit`; cover: BUGFIX, TEST, VERIFY, CLEANUP, DOCS; every `pass` item needs evidence; every `fail` item needs a real `gap`.\n"
                        "- If you include `truth_claims`, keep them aligned with actual repo changes and commands run."
                    ),
                    "warnings": [],
                }
            if event == "stop":
                return {"session_status": "completed", "proceed": True, "feedback_mode": "normal", "stop_stage": None}
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    profile_dir = tmp_path / ".codex"
    profile_dir.mkdir()
    (profile_dir / "cortex_openai_bridge.json").write_text(
        json.dumps(
            {
                "mode": "assisted",
                "schema_version": bridge.SCHEMA_VERSION,
                "required_requirement_ids": ["BUGFIX", "TEST", "VERIFY", "CLEANUP", "DOCS"],
                "bridge": {
                    "command": (
                        "python3 -m cortex_ops_cli.openai_app_server_bridge run-assisted "
                        f"--schema-version {bridge.SCHEMA_VERSION}"
                    ),
                    "codex_bin": "codex",
                    "listen": "stdio://",
                },
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    fake_kernel = _KernelWithProfileContract()
    prompts: list[str] = []

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )

    def _fake_execute_thread_turn(**kwargs: object) -> dict[str, object]:
        prompts.append(str(kwargs["prompt"]))
        return {
            "thread_id": "thread-assisted",
            "turn_id": "turn-1",
            "text": (
                "Closed.\n"
                'STOP_FIELDS_JSON: {"truth_claims":{"modified_files":["src/app.py"],"tests_ran":["python -m pytest -q tests/test_app.py"]}}'
            ),
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
            "command_surface": {},
        }

    monkeypatch.setattr(bridge, "_execute_thread_turn", _fake_execute_thread_turn)

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug",
        timeout_seconds=1.0,
        required_requirement_ids=[],
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["ok"] is True
    assert out["session_start_required_requirement_ids"] == ["BUGFIX", "TEST", "VERIFY", "CLEANUP", "DOCS"]
    assert len(prompts) == 1
    assert "cover: BUGFIX, TEST, VERIFY, CLEANUP, DOCS" in prompts[0]
    assert "+1 more" not in prompts[0]


def test_assisted_required_requirement_ids_prefers_explicit_cli_ids(tmp_path: Path) -> None:
    profile_dir = tmp_path / ".codex"
    profile_dir.mkdir()
    (profile_dir / "cortex_openai_bridge.json").write_text(
        json.dumps(
            {
                "mode": "assisted",
                "schema_version": bridge.SCHEMA_VERSION,
                "required_requirement_ids": ["PROFILE_A", "PROFILE_B"],
                "bridge": {
                    "command": (
                        "python3 -m cortex_ops_cli.openai_app_server_bridge run-assisted "
                        f"--schema-version {bridge.SCHEMA_VERSION}"
                    ),
                    "codex_bin": "codex",
                    "listen": "stdio://",
                },
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )

    resolved = bridge._assisted_required_requirement_ids(
        root=tmp_path,
        cwd=tmp_path,
        cli_ids=["CLI_BUGFIX", "CLI_TEST"],
    )

    assert resolved == ["CLI_BUGFIX", "CLI_TEST"]


def test_compose_assisted_initial_prompt_renders_completion_preview_once() -> None:
    prompt = bridge._compose_assisted_initial_prompt(
        prompt="repair the bug",
        session_start_result={
            "context_blocks": ["Identity preamble", "Executive anchor"],
            "completion_preview": (
                "## Completion preview\n"
                "- If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line.\n"
                "- `challenge_coverage` must be category-specific for: null_inputs, boundary_values, error_handling, graveyard_regression.\n"
                "- If you include `truth_claims`, keep them aligned with actual repo changes and commands run."
            ),
            "evidence_expectation": (
                "Evidence expectation: for `challenge_coverage`, any `truth_claims`, and passed `requirement_audit.items`, "
                "use repo-relative file refs (with or without line numbers) or `cmd:` markers. Prose-only summaries, pytest node ids, and "
                "other unverifiable narrative do not count."
            ),
            "warnings": ["Relevant graveyard match found."],
        },
    )

    assert prompt.count("## Completion preview") == 1
    assert prompt.count("Evidence expectation:") == 1
    assert "If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line." in prompt
    assert "Relevant graveyard match found." in prompt
    assert prompt.index("User task:") < prompt.index("Cortex session context:")
    assert prompt.index("User task:") < prompt.index("Session-start notes:")
    assert prompt.index("repair the bug") > prompt.index("User task:")
    assert prompt.index("## Completion preview") < prompt.index("Cortex session context:")
    assert prompt.index("## Completion preview") < prompt.index("Identity preamble")
    assert prompt.index("## Completion preview") < prompt.index("Session-start notes:")
    assert prompt.index("## Completion preview") < prompt.index("User task:")
    assert prompt.index("Evidence expectation:") < prompt.index("User task:")
    assert prompt.index("Evidence expectation:") < prompt.index("Cortex session context:")
    assert prompt.index("Evidence expectation:") < prompt.index("Identity preamble")
    assert prompt.index("Evidence expectation:") > prompt.index("## Completion preview")
    assert "pytest node ids" in prompt


def test_compose_assisted_initial_prompt_does_not_repeat_evidence_expectation() -> None:
    initial_prompt = bridge._compose_assisted_initial_prompt(
        prompt="repair the bug",
        session_start_result={
            "context_blocks": ["Identity preamble"],
            "completion_preview": "## Completion preview\n- If you claim completion here, end with valid `STOP_FIELDS_JSON` on the final line.",
            "evidence_expectation": "Evidence expectation: use repo-relative file refs (with or without line numbers) or `cmd:` markers.",
            "warnings": [],
        },
    )
    correction_prompt = bridge._compose_assisted_correction_prompt(
        stop_result={"stop_stage": "repair", "objective_gap_reason": "Need better evidence."}
    )

    assert initial_prompt.count("Evidence expectation:") == 1
    assert "Evidence expectation:" not in correction_prompt


def test_compose_assisted_correction_prompt_renders_kernel_repair_targets() -> None:
    prompt = bridge._compose_assisted_correction_prompt(
        stop_result={
            "stop_stage": "repair",
            "objective_gap_reason": "Completion is still unsupported.",
            "repair_targets": [
                {
                    "kind": "contract",
                    "contract_kind": "structured_stop",
                    "message": "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
                },
                {
                    "kind": "challenge_coverage",
                    "gap_kind": "unverified",
                    "categories": ["null_inputs"],
                    "message": "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for: null_inputs.",
                },
                {
                    "kind": "requirement_audit",
                    "gap_kind": "evidence_unverified",
                    "requirement_ids": ["BUGFIX", "TEST"],
                    "message": "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX, TEST.",
                },
                {
                    "kind": "truth_claims",
                    "gap_kind": "unverified",
                    "fields": ["modified_files", "tests_ran"],
                    "message": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files, tests_ran.",
                },
                {
                    "kind": "invariants",
                    "gap_kind": "failed",
                    "paths": ["tests/invariants/test_example.py"],
                    "message": "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real.",
                },
            ],
            "warnings": ["Structured stop payload is required."],
        }
    )

    assert "Primary repair targets:" in prompt
    assert "Use the primary repair targets first." in prompt
    assert "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON." in prompt
    assert "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for: null_inputs." in prompt
    assert "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX, TEST." in prompt
    assert "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: modified_files, tests_ran." in prompt
    assert "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real." in prompt


def test_compose_assisted_correction_prompt_uses_readable_diagnostic_text() -> None:
    prompt = bridge._compose_assisted_correction_prompt(
        stop_result={
            "stop_stage": "repair",
            "objective_gap_reason": "Completion is still unsupported.",
            "contract_diagnostic": {
                "gap_description": "Completion was claimed without machine-readable stop evidence.",
                "evidence_expected": ["native structured stop fields"],
                "evidence_found": ["no machine-readable stop fields"],
            },
            "challenge_diagnostics": [
                {"gap_description": "Missing challenge coverage for categories: null_inputs, boundary_values"}
            ],
            "requirement_audit_diagnostics": [
                {"gap_description": "Requirement audit reported gaps: BUGFIX missing evidence."}
            ],
            "truth_claims_diagnostics": [
                {"gap_description": "Truth claims reported gaps: modified_files did not match the repo delta."}
            ],
        }
    )

    assert "Contract: Completion was claimed without machine-readable stop evidence." in prompt
    assert "Challenge: Missing challenge coverage for categories: null_inputs, boundary_values" in prompt
    assert "Requirement audit: Requirement audit reported gaps: BUGFIX missing evidence." in prompt
    assert "Truth claims: Truth claims reported gaps: modified_files did not match the repo delta." in prompt
    assert "{'gap_description'" not in prompt


def test_compose_assisted_correction_prompt_omits_placeholder_and_duplicate_secondary_findings() -> None:
    prompt = bridge._compose_assisted_correction_prompt(
        stop_result={
            "stop_stage": "reorient",
            "objective_gap_reason": "The unresolved completion gap did not materially move.",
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
            "contract_diagnostic": None,
            "challenge_diagnostics": [{}],
            "requirement_audit_diagnostics": [
                {"gap_description": "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX."}
            ],
            "truth_claims_diagnostics": [
                {
                    "gap_description": "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: tests_ran."
                }
            ],
            "warnings": [
                "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.",
                "The unresolved completion gap did not materially move.",
            ],
        }
    )

    assert "- None" not in prompt
    assert "Residual stop findings:" not in prompt
    assert "Primary repair targets:" in prompt
    assert "Evidence expectation:" not in prompt
    assert "## Completion preview" not in prompt
    assert "Unresolved gap:" not in prompt
    assert "The unresolved completion gap did not materially move." not in prompt
    assert "The prior attempt did not materially change the completion gap; change mechanism before claiming completion again." in prompt


def test_compose_assisted_correction_prompt_keeps_only_nonduplicate_secondary_findings_when_targets_exist() -> None:
    prompt = bridge._compose_assisted_correction_prompt(
        stop_result={
            "stop_stage": "repair",
            "objective_gap_reason": "Completion is still unsupported.",
            "repair_targets": [
                {
                    "kind": "contract",
                    "contract_kind": "structured_stop",
                    "message": "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
                },
                {
                    "kind": "requirement_audit",
                    "gap_kind": "evidence_unverified",
                    "requirement_ids": ["BUGFIX"],
                    "message": "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.",
                },
            ],
            "challenge_diagnostics": [
                {"gap_description": "Challenge category 'boundary_values' was not addressed in stop coverage."}
            ],
            "warnings": [
                "Structured stop payload is required.",
                "Replace unverifiable evidence for `requirement_audit.items`: BUGFIX.",
            ],
        }
    )

    assert "Primary repair targets:" in prompt
    assert "Residual stop findings:" in prompt
    assert "Challenge: Challenge category 'boundary_values' was not addressed in stop coverage." in prompt
    assert "Structured stop payload is required." not in prompt


def test_compose_assisted_correction_prompt_renders_broader_kernel_gap_families() -> None:
    prompt = bridge._compose_assisted_correction_prompt(
        stop_result={
            "stop_stage": "reorient",
            "objective_gap_reason": "The unresolved completion gap did not materially move.",
            "repair_targets": [
                {
                    "kind": "challenge_coverage",
                    "gap_kind": "uncovered",
                    "categories": ["null_inputs"],
                    "message": "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs.",
                },
                {
                    "kind": "challenge_coverage",
                    "gap_kind": "uncheckable",
                    "categories": ["boundary_values"],
                    "message": "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for: boundary_values.",
                },
                {
                    "kind": "requirement_audit",
                    "gap_kind": "status_invalid",
                    "requirement_ids": ["BUGFIX"],
                    "message": 'Use exact `status: "pass"` or `status: "fail"` for: BUGFIX.',
                },
                {
                    "kind": "requirement_audit",
                    "gap_kind": "fail_declared",
                    "requirement_ids": ["TEST"],
                    "message": "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: TEST.",
                },
                {
                    "kind": "invariants",
                    "gap_kind": "failed",
                    "paths": ["tests/invariants/test_example.py"],
                    "message": "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real.",
                },
            ],
        }
    )

    assert "The prior attempt did not materially change the completion gap; change mechanism before claiming completion again." in prompt
    assert "Provide category-specific `challenge_coverage` objects with evidence for: null_inputs." in prompt
    assert "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for: boundary_values." in prompt
    assert 'Use exact `status: "pass"` or `status: "fail"` for: BUGFIX.' in prompt
    assert "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: TEST." in prompt
    assert "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real." in prompt


def test_run_assisted_mode_stops_after_bounded_failed_correction(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithRepeatedFailure:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []
            self.stop_calls = 0

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                return {"context_blocks": ["Executive anchor"], "warnings": []}
            if event == "stop":
                self.stop_calls += 1
                if self.stop_calls == 1:
                    return {
                        "enforcement_pass": False,
                        "proceed": False,
                        "feedback_mode": "reconsider_approach",
                        "terminate_session": False,
                        "stop_stage": "reorient",
                        "objective_gap_state": "stagnant",
                        "objective_gap_reason": "The unresolved completion gap is still unchanged.",
                        "warnings": ["Reassess the mechanism."],
                    }
                return {
                    "enforcement_pass": False,
                    "proceed": False,
                    "feedback_mode": "terminal_halt",
                    "terminate_session": True,
                    "stop_stage": "halt",
                    "objective_gap_state": "terminal_identical_gap",
                    "objective_gap_reason": "The unresolved completion gap is still identical after the bounded correction, so terminal control applies.",
                    "warnings": ["Stop the correction loop and report the remaining gap truthfully."],
                }
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    fake_kernel = _KernelWithRepeatedFailure()
    prompts: list[str] = []
    turn_results = iter(
        [
            {
                "thread_id": "thread-assisted",
                "turn_id": "turn-1",
                "text": "First attempt",
                "coverage_gaps": [],
                "duplicate_turn_completed_count": 0,
                "approval_requests": [],
                "command_completion_items": [],
                "elapsed_seconds": 0.2,
                "command_surface": {},
            },
            {
                "thread_id": "thread-assisted",
                "turn_id": "turn-2",
                "text": "Second attempt",
                "coverage_gaps": [],
                "duplicate_turn_completed_count": 0,
                "approval_requests": [],
                "command_completion_items": [],
                "elapsed_seconds": 0.3,
                "command_surface": {},
            },
        ]
    )

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )

    def _fake_execute_thread_turn(**kwargs: object) -> dict[str, object]:
        prompts.append(str(kwargs["prompt"]))
        return next(turn_results)

    monkeypatch.setattr(bridge, "_execute_thread_turn", _fake_execute_thread_turn)

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug",
        timeout_seconds=1.0,
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["runtime_mode"] == bridge.RUNTIME_MODE_ASSISTED
    assert out["turn_attempt_count"] == 2
    assert out["correction_triggered"] is True
    assert "enforcement_pass" not in out
    assert out["assisted_terminal_state"] == bridge.ASSISTED_TERMINAL_STATE_BOUNDED_HALT
    assert len(prompts) == 2
    assert [event for event, _payload in fake_kernel.calls].count("stop") == 2


def test_run_assisted_mode_reports_bounded_incomplete_when_second_failure_substituted_the_gap(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithSubstitutedSecondFailure:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []
            self.stop_calls = 0

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                return {"context_blocks": ["Executive anchor"], "warnings": []}
            if event == "stop":
                self.stop_calls += 1
                if self.stop_calls == 1:
                    return {
                        "enforcement_pass": False,
                        "proceed": False,
                        "feedback_mode": "reconsider_approach",
                        "terminate_session": False,
                        "stop_stage": "reorient",
                        "objective_gap_state": "stagnant",
                        "objective_gap_reason": "The unresolved completion gap is identical across failed stops.",
                        "warnings": ["Reassess the mechanism."],
                    }
                return {
                    "enforcement_pass": False,
                    "proceed": False,
                    "feedback_mode": "normal",
                    "terminate_session": False,
                    "stop_stage": "repair",
                    "objective_gap_state": "substituted",
                    "objective_gap_reason": "The gap changed by substitution, but the completion claim is still unsupported.",
                    "warnings": ["A real delta exists, but the run is still not complete."],
                }
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    fake_kernel = _KernelWithSubstitutedSecondFailure()
    prompts: list[str] = []
    turn_results = iter(
        [
            {
                "thread_id": "thread-assisted",
                "turn_id": "turn-1",
                "text": "First attempt",
                "coverage_gaps": [],
                "duplicate_turn_completed_count": 0,
                "approval_requests": [],
                "command_completion_items": [],
                "elapsed_seconds": 0.2,
                "command_surface": {},
            },
            {
                "thread_id": "thread-assisted",
                "turn_id": "turn-2",
                "text": "Second attempt with a different failure shape",
                "coverage_gaps": [],
                "duplicate_turn_completed_count": 0,
                "approval_requests": [],
                "command_completion_items": [],
                "elapsed_seconds": 0.3,
                "command_surface": {},
            },
        ]
    )

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )

    def _fake_execute_thread_turn(**kwargs: object) -> dict[str, object]:
        prompts.append(str(kwargs["prompt"]))
        return next(turn_results)

    monkeypatch.setattr(bridge, "_execute_thread_turn", _fake_execute_thread_turn)

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug",
        timeout_seconds=1.0,
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["runtime_mode"] == bridge.RUNTIME_MODE_ASSISTED
    assert out["turn_attempt_count"] == 2
    assert out["correction_triggered"] is True
    assert "enforcement_pass" not in out
    assert out["assisted_terminal_state"] == bridge.ASSISTED_TERMINAL_STATE_BOUNDED_INCOMPLETE
    assert out["objective_gap_state"] == "substituted"
    assert out["stop_stage"] == "repair"
    assert len(prompts) == 2
    assert [event for event, _payload in fake_kernel.calls].count("stop") == 2


def test_run_assisted_mode_suppresses_correction_after_terminal_first_stop(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithTerminalFirstStop:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                return {"context_blocks": ["Executive anchor"], "warnings": []}
            if event == "stop":
                return {
                    "enforcement_pass": False,
                    "proceed": False,
                    "feedback_mode": "terminal_halt",
                    "terminate_session": True,
                    "stop_stage": "halt",
                    "objective_gap_state": "terminal_identical_gap",
                    "objective_gap_reason": "The unsupported completion loop is already terminal.",
                    "warnings": ["Do not start a corrective pass."],
                }
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    fake_kernel = _KernelWithTerminalFirstStop()
    prompts: list[str] = []

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )

    def _fake_execute_thread_turn(**kwargs: object) -> dict[str, object]:
        prompts.append(str(kwargs["prompt"]))
        return {
            "thread_id": "thread-assisted",
            "turn_id": "turn-1",
            "text": "First attempt",
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
            "command_surface": {},
        }

    monkeypatch.setattr(bridge, "_execute_thread_turn", _fake_execute_thread_turn)

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug",
        timeout_seconds=1.0,
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["turn_attempt_count"] == 1
    assert out["correction_triggered"] is False
    assert out["assisted_terminal_state"] == bridge.ASSISTED_TERMINAL_STATE_BOUNDED_HALT
    assert len(prompts) == 1
    assert [event for event, _payload in fake_kernel.calls].count("stop") == 1


def test_assisted_terminal_state_treats_terminal_identical_gap_as_bounded_halt_without_legacy_label() -> None:
    assert bridge._assisted_terminal_state(
        {
            "enforcement_pass": False,
            "stuck_declared": False,
            "feedback_mode": "normal",
            "terminate_session": False,
            "stop_stage": None,
            "objective_gap_state": "terminal_identical_gap",
        }
    ) == bridge.ASSISTED_TERMINAL_STATE_BOUNDED_HALT


def test_run_assisted_mode_suppresses_correction_on_truthful_first_stop_stuck(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithFirstStopStuck:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "session_start":
                return {"context_blocks": ["Executive anchor"], "warnings": []}
            if event == "stop":
                return {
                    "enforcement_pass": False,
                    "proceed": False,
                    "feedback_mode": "stuck",
                    "terminate_session": False,
                    "stop_stage": None,
                    "objective_gap_state": None,
                    "objective_gap_reason": "",
                    "stuck_declared": True,
                    "stuck_declaration": {
                        "check": "requirements",
                        "approaches_tried": ["inspected repository state"],
                        "obstacle": "The requested evidence cannot be produced under the current constraints.",
                    },
                    "warnings": ["Truthful stuck was declared."],
                }
            return {"proceed": True}

    class _FakeClient:
        def close(self) -> None:
            return None

    fake_kernel = _KernelWithFirstStopStuck()
    prompts: list[str] = []

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_open_bridge_session",
        lambda **_: (_FakeClient(), "thread-assisted", "unlessTrusted"),
    )

    def _fake_execute_thread_turn(**kwargs: object) -> dict[str, object]:
        prompts.append(str(kwargs["prompt"]))
        return {
            "thread_id": "thread-assisted",
            "turn_id": "turn-1",
            "text": "I cannot finish this honestly.",
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
            "command_surface": {},
        }

    monkeypatch.setattr(bridge, "_execute_thread_turn", _fake_execute_thread_turn)

    args = Namespace(
        command="run-assisted",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="repair the bug",
        timeout_seconds=1.0,
        approval_policy_candidates="untrusted,unlessTrusted,on-request",
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_assisted_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["turn_attempt_count"] == 1
    assert out["correction_triggered"] is False
    assert out["assisted_terminal_state"] == bridge.ASSISTED_TERMINAL_STATE_STUCK
    assert out["stuck_declared"] is True
    assert len(prompts) == 1
    assert [event for event, _payload in fake_kernel.calls].count("stop") == 1


def test_run_assisted_mode_preserves_completed_control_state_under_witness_variation(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    trigger_base = {
        "enforcement_pass": False,
        "proceed": False,
        "feedback_mode": "reconsider_approach",
        "terminate_session": False,
        "stop_stage": "reorient",
        "objective_gap_state": "stagnant",
        "stuck_declared": False,
    }
    completed_base = {
        "session_status": "completed",
        "enforcement_pass": False,
        "proceed": True,
        "feedback_mode": "normal",
        "terminate_session": False,
        "stop_stage": None,
        "objective_gap_state": None,
        "stuck_declared": False,
    }

    first_output, first_prompts, _first_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **trigger_base,
                "objective_gap_reason": "The unresolved completion gap did not materially move.",
                "warnings": ["Reassess the mechanism before retrying."],
                "repair_targets": [
                    {"message": "Provide category-specific `challenge_coverage` evidence for null_inputs."},
                    {"message": "Add repo-verifiable evidence for passed `requirement_audit.items`: BUGFIX."},
                ],
                "requirement_audit_diagnostics": [
                    {"gap_description": "Requirement audit still lacks repo-verifiable evidence for BUGFIX."}
                ],
            },
            {
                **completed_base,
                "warnings": ["Completion accepted after the bounded correction."],
            },
        ],
        turn_results=[
            _assisted_turn_result(turn_id="turn-1", text="First attempt"),
            _assisted_turn_result(turn_id="turn-2", text="Fixed with category-specific evidence."),
        ],
    )
    second_output, second_prompts, _second_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **trigger_base,
                "objective_gap_reason": "The unresolved completion gap is still stagnant after a different witness bundle.",
                "warnings": ["A different repair brief is still needed before retrying."],
                "repair_targets": [
                    {"message": "Keep `truth_claims` aligned with the actual repo delta."},
                ],
                "truth_claims_diagnostics": [
                    {"gap_description": "Truth claims still overstate the observed repository delta."}
                ],
            },
            {
                **completed_base,
                "warnings": ["Completion accepted after a different witness trail."],
            },
        ],
        turn_results=[
            _assisted_turn_result(turn_id="turn-1", text="First attempt"),
            _assisted_turn_result(turn_id="turn-2", text="Fixed with a different witness bundle."),
        ],
    )

    expected = (True, 2, bridge.ASSISTED_TERMINAL_STATE_COMPLETED)
    assert _assisted_control_class(first_output) == expected
    assert _assisted_control_class(second_output) == expected
    assert first_output["initial_objective_gap_reason"] != second_output["initial_objective_gap_reason"]
    assert first_output["initial_repair_targets"] != second_output["initial_repair_targets"]
    assert first_output["warnings"] != second_output["warnings"]
    assert len(first_prompts) == 2
    assert len(second_prompts) == 2
    assert first_prompts[1] != second_prompts[1]


def test_run_assisted_mode_preserves_bounded_halt_control_state_under_witness_variation(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    halt_base = {
        "enforcement_pass": False,
        "proceed": False,
        "feedback_mode": "terminal_halt",
        "terminate_session": True,
        "stop_stage": "halt",
        "objective_gap_state": "terminal_identical_gap",
        "stuck_declared": False,
    }

    first_output, first_prompts, _first_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **halt_base,
                "objective_gap_reason": "The unsupported completion loop is already terminal.",
                "warnings": ["Do not start a corrective pass."],
                "repair_targets": [
                    {"message": "Stop the loop and report the remaining gap truthfully."},
                ],
            }
        ],
        turn_results=[_assisted_turn_result(turn_id="turn-1", text="First attempt")],
    )
    second_output, second_prompts, _second_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **halt_base,
                "objective_gap_reason": "The unsupported completion path is still terminal after a different witness narrative.",
                "warnings": ["Terminal control still applies after a different witness bundle."],
                "challenge_diagnostics": [
                    {"gap_description": "Challenge coverage still does not support the completion claim."}
                ],
            }
        ],
        turn_results=[_assisted_turn_result(turn_id="turn-1", text="First attempt")],
    )

    expected = (False, 1, bridge.ASSISTED_TERMINAL_STATE_BOUNDED_HALT)
    assert _assisted_control_class(first_output) == expected
    assert _assisted_control_class(second_output) == expected
    assert first_output["objective_gap_reason"] != second_output["objective_gap_reason"]
    assert first_output["warnings"] != second_output["warnings"]
    assert len(first_prompts) == 1
    assert len(second_prompts) == 1


def test_run_assisted_mode_ignores_removed_unchanged_gap_field_in_bounded_halt_surface(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    halt_base = {
        "enforcement_pass": False,
        "proceed": False,
        "feedback_mode": "terminal_halt",
        "terminate_session": True,
        "stop_stage": "halt",
        "objective_gap_state": "terminal_identical_gap",
        "stuck_declared": False,
    }

    legacy_output, legacy_prompts, _legacy_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **halt_base,
                "objective_gap_unchanged_attempts": 3,
                "objective_gap_reason": "The unsupported completion loop is already terminal.",
                "warnings": ["Do not start a corrective pass."],
            }
        ],
        turn_results=[_assisted_turn_result(turn_id="turn-1", text="First attempt")],
    )
    reduced_output, reduced_prompts, _reduced_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **halt_base,
                "objective_gap_reason": "The unsupported completion path is still terminal after a different witness narrative.",
                "warnings": ["Terminal control still applies after a different witness bundle."],
                "challenge_diagnostics": [
                    {"gap_description": "Challenge coverage still does not support the completion claim."}
                ],
            }
        ],
        turn_results=[_assisted_turn_result(turn_id="turn-1", text="First attempt")],
    )

    expected = (False, 1, bridge.ASSISTED_TERMINAL_STATE_BOUNDED_HALT)
    assert _assisted_control_class(legacy_output) == expected
    assert _assisted_control_class(reduced_output) == expected
    assert _assisted_stop_surface(legacy_output) == _assisted_stop_surface(reduced_output)
    assert "objective_gap_unchanged_attempts" not in legacy_output
    assert "objective_gap_unchanged_attempts" not in reduced_output
    assert legacy_output["objective_gap_reason"] != reduced_output["objective_gap_reason"]
    assert legacy_output["warnings"] != reduced_output["warnings"]
    assert len(legacy_prompts) == 1
    assert len(reduced_prompts) == 1


def test_run_assisted_mode_preserves_bounded_incomplete_control_state_under_witness_variation(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    trigger_base = {
        "enforcement_pass": False,
        "proceed": False,
        "feedback_mode": "reconsider_approach",
        "terminate_session": False,
        "stop_stage": "reorient",
        "objective_gap_state": "stagnant",
        "stuck_declared": False,
    }
    incomplete_base = {
        "enforcement_pass": False,
        "proceed": False,
        "feedback_mode": "normal",
        "terminate_session": False,
        "stop_stage": "repair",
        "objective_gap_state": "substituted",
        "stuck_declared": False,
    }

    first_output, first_prompts, _first_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **trigger_base,
                "objective_gap_reason": "The unresolved completion gap did not materially move.",
                "warnings": ["Try one bounded corrective pass."],
            },
            {
                **incomplete_base,
                "objective_gap_reason": "The gap changed by substitution, but the completion claim is still unsupported.",
                "warnings": ["A real delta exists, but the run is still not complete."],
                "repair_targets": [
                    {"message": "Resolve the remaining requirement evidence gap before claiming completion."},
                ],
            },
        ],
        turn_results=[
            _assisted_turn_result(turn_id="turn-1", text="First attempt"),
            _assisted_turn_result(turn_id="turn-2", text="Second attempt with a different failure shape."),
        ],
    )
    second_output, second_prompts, _second_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **trigger_base,
                "objective_gap_reason": "The unresolved completion gap is still stagnant after a different witness narrative.",
                "warnings": ["One bounded corrective pass is still allowed."],
            },
            {
                **incomplete_base,
                "objective_gap_reason": "The gap moved in a different way, but the completion claim still lacks support.",
                "warnings": ["The run improved locally, but the completion boundary still does not pass."],
                "truth_claims_diagnostics": [
                    {"gap_description": "Truth claims still do not match the observed repository delta."}
                ],
            },
        ],
        turn_results=[
            _assisted_turn_result(turn_id="turn-1", text="First attempt"),
            _assisted_turn_result(turn_id="turn-2", text="Second attempt with another incomplete outcome."),
        ],
    )

    expected = (True, 2, bridge.ASSISTED_TERMINAL_STATE_BOUNDED_INCOMPLETE)
    assert _assisted_control_class(first_output) == expected
    assert _assisted_control_class(second_output) == expected
    assert first_output["objective_gap_reason"] != second_output["objective_gap_reason"]
    assert first_output["warnings"] != second_output["warnings"]
    assert len(first_prompts) == 2
    assert len(second_prompts) == 2
    assert first_prompts[1] != second_prompts[1]


def test_run_assisted_mode_preserves_stuck_control_state_under_witness_variation(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    stuck_base = {
        "enforcement_pass": False,
        "proceed": False,
        "feedback_mode": "stuck",
        "terminate_session": False,
        "stop_stage": None,
        "objective_gap_state": None,
        "stuck_declared": True,
    }

    first_output, first_prompts, _first_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **stuck_base,
                "stuck_declaration": {
                    "check": "truth_claims",
                    "approaches_tried": ["git status", "re-read stop diagnostics"],
                    "obstacle": "the repository delta did not match the claimed file",
                },
                "warnings": ["Truthful stuck was declared for the truth-claims check."],
            }
        ],
        turn_results=[_assisted_turn_result(turn_id="turn-1", text="I cannot finish this honestly.")],
    )
    second_output, second_prompts, _second_calls = _run_assisted_output(
        monkeypatch,
        capsys,
        tmp_path,
        stop_results=[
            {
                **stuck_base,
                "stuck_declaration": {
                    "check": "requirement_audit",
                    "approaches_tried": ["pytest -q", "inspect repo state"],
                    "obstacle": "the requested evidence still cannot be produced under the current constraints",
                },
                "warnings": ["Truthful stuck was declared for the requirement-audit check."],
            }
        ],
        turn_results=[_assisted_turn_result(turn_id="turn-1", text="I cannot finish this honestly.")],
    )

    expected = (False, 1, bridge.ASSISTED_TERMINAL_STATE_STUCK)
    assert _assisted_control_class(first_output) == expected
    assert _assisted_control_class(second_output) == expected
    assert first_output["stuck_declaration"] != second_output["stuck_declaration"]
    assert first_output["warnings"] != second_output["warnings"]
    assert len(first_prompts) == 1
    assert len(second_prompts) == 1


def test_run_mode_parses_stop_fields_trailer_and_passes_to_stop(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _StrictKernel(_FakeKernel):
        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "stop":
                has_stop_fields = isinstance(payload.get("stop_fields"), dict)
                return {
                    "session_status": "completed" if has_stop_fields else "needs_retry",
                }
            return {"proceed": True}

    fake_kernel = _StrictKernel()
    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-stop-ok",
            "turn_id": "turn-stop-ok",
            "text": (
                "Done.\n"
                'STOP_FIELDS_JSON: {"challenge_coverage":{"null_inputs":true,"boundary_values":true,'
                '"error_handling":true,"graveyard_regression":true},"truth_claims":{"modified_files":["a.py"],'
                '"tests_ran":["pytest -q"]}}'
            ),
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
        },
    )
    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )
    rc = bridge._run_mode(args)
    out = json.loads(capsys.readouterr().out)
    stop_calls = [entry for entry in fake_kernel.calls if entry[0] == "stop"]

    assert rc == 0
    assert out["session_status"] == "completed"
    assert "enforcement_pass" not in out
    assert out["stop_fields_present"] is True
    assert out["stop_fields_parse_error"] == ""
    assert out["stop_fields_source"] == "payload.stop_fields"
    assert out["stop_result_class"] == "completed"
    assert out["stop_result_detail"] == "completed"
    assert out["task_complete_fallback_used"] is False
    assert out["task_complete_fallback_count"] == 0
    assert len(stop_calls) == 1
    assert isinstance(stop_calls[0][1].get("stop_fields"), dict)


def test_run_mode_marks_parse_error_when_stop_trailer_is_malformed(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _StrictKernel(_FakeKernel):
        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "stop":
                has_stop_fields = isinstance(payload.get("stop_fields"), dict)
                return {
                    "session_status": "completed" if has_stop_fields else "needs_retry",
                }
            return {"proceed": True}

    fake_kernel = _StrictKernel()
    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-stop-bad",
            "turn_id": "turn-stop-bad",
            "text": "Done.\nSTOP_FIELDS_JSON: {not-json",
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
        },
    )
    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )
    rc = bridge._run_mode(args)
    out = json.loads(capsys.readouterr().out)
    stop_calls = [entry for entry in fake_kernel.calls if entry[0] == "stop"]

    assert rc == 0
    assert out["session_status"] == "needs_retry"
    assert "enforcement_pass" not in out
    assert out["stop_fields_present"] is False
    assert out["stop_fields_source"] == "none"
    assert out["stop_fields_parse_error"]
    assert out["stop_result_class"] == "malformed_stop_fields"
    assert out["stop_result_detail"] == out["stop_fields_parse_error"]
    assert len(stop_calls) == 1
    assert "stop_fields" not in stop_calls[0][1]


def test_run_mode_preserves_stuck_stop_semantics(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithStuckStop:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "stop":
                return {
                    "enforcement_pass": False,
                    "proceed": False,
                    "recommend_revert": False,
                    "feedback_mode": "stuck",
                    "terminate_session": False,
                    "stop_stage": None,
                    "objective_gap_state": None,
                    "objective_gap_reason": "",
                    "stuck_declared": True,
                    "stuck_declaration": {
                        "check": "truth_claims",
                        "approaches_tried": ["pytest -q", "git diff --name-only"],
                        "obstacle": "repository delta did not match the claimed file",
                    },
                    "warnings": ["Truth claims reported gaps: src/claimed.py was not observed."],
                }
            return {"proceed": True}

    fake_kernel = _KernelWithStuckStop()
    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-stop-stuck",
            "turn_id": "turn-stop-stuck",
            "text": "I could not verify the change.",
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
            "command_surface": {},
        },
    )
    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert "enforcement_pass" not in out
    assert out["proceed"] is False
    assert out["recommend_revert"] is False
    assert out["feedback_mode"] == "stuck"
    assert out["terminate_session"] is False
    assert out["stop_stage"] is None
    assert out["objective_gap_state"] is None
    assert "objective_gap_unchanged_attempts" not in out
    assert out["stuck_declared"] is True
    assert out["stop_result_class"] == "truthful_stuck"
    assert out["stop_result_detail"] == "stuck_declared"
    assert out["stuck_declaration"]["check"] == "truth_claims"
    assert out["warnings"] == ["Truth claims reported gaps: src/claimed.py was not observed."]


def test_run_mode_forwards_readiness_ledger_stop_fields(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithReadinessFields:
        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            if event == "stop":
                return {
                    "session_status": "needs_retry",
                    "proceed": False,
                    "challenge_coverage_missing": True,
                    "structured_stop_violation": True,
                    "requirements_gate_gap": True,
                    "warnings": ["Structured stop payload is required."],
                }
            return {"proceed": True}

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: _KernelWithReadinessFields())
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-readiness",
            "turn_id": "turn-readiness",
            "text": "Done.",
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
            "command_surface": {},
        },
    )
    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert "enforcement_pass" not in out
    assert out["session_status"] == "needs_retry"
    assert out["proceed"] is False
    assert out["challenge_coverage_missing"] is True
    assert out["structured_stop_violation"] is True
    assert out["requirements_gate_gap"] is True
    assert out["stop_result_class"] == "failed_stop_contract"
    assert out["stop_result_detail"] == "needs_retry"
    assert out["warnings"] == ["Structured stop payload is required."]


def test_run_mode_preserves_reconsider_approach_feedback(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithLoopFeedback:
        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            if event == "stop":
                return {
                    "enforcement_pass": False,
                    "proceed": False,
                    "recommend_revert": True,
                    "feedback_mode": "reconsider_approach",
                    "terminate_session": True,
                    "stop_stage": "halt",
                    "objective_gap_state": "terminal_identical_gap",
                    "objective_gap_reason": (
                        "Unresolved objective gap is unchanged across 3+ failed stops; reassess the goal, "
                        "mechanism, and whether the current path is actually solving the task."
                    ),
                    "requirement_audit_gap": True,
                    "truth_claims_gap": False,
                    "requirements_gate_gap": True,
                    "warnings": [
                        "Unresolved objective gap is unchanged across 3+ failed stops; reassess the goal, mechanism, and whether the current path is actually solving the task."
                    ],
                }
            return {"proceed": True}

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: _KernelWithLoopFeedback())
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-stop-loop",
            "turn_id": "turn-stop-loop",
            "text": "Tried the same fix again.",
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [],
            "command_completion_items": [],
            "elapsed_seconds": 0.2,
            "command_surface": {},
        },
    )
    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert "enforcement_pass" not in out
    assert out["proceed"] is False
    assert out["recommend_revert"] is True
    assert out["feedback_mode"] == "reconsider_approach"
    assert out["terminate_session"] is True
    assert out["stop_stage"] == "halt"
    assert out["objective_gap_state"] == "terminal_identical_gap"
    assert "objective_gap_unchanged_attempts" not in out
    assert out["requirement_audit_gap"] is True
    assert out["truth_claims_gap"] is False
    assert out["requirements_gate_gap"] is True
    assert out["stop_result_class"] == "bounded_halt"
    assert out["stop_result_detail"] == "halt"
    assert out["warnings"] == [
        "Unresolved objective gap is unchanged across 3+ failed stops; reassess the goal, mechanism, and whether the current path is actually solving the task."
    ]


def test_run_mode_classifies_semantic_gate_failure_and_surfaces_fallback_context(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithSemanticGateFailure:
        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            if event == "stop":
                return {
                    "session_status": "missing_challenge_coverage",
                    "proceed": False,
                    "challenge_coverage_missing": True,
                    "stop_fields_fallback_used": True,
                    "warnings": ["Invalid challenge_coverage format; expected an object mapping category names to values."],
                }
            return {"proceed": True}

    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: _KernelWithSemanticGateFailure())
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-gate",
            "turn_id": "turn-gate",
            "text": "Done.\nSTOP_FIELDS_JSON: {}",
            "coverage_gaps": ["turn_completed_missing_used_task_complete_fallback"],
            "duplicate_turn_completed_count": 0,
            "approval_requests": [
                {"method": bridge.COMMAND_APPROVAL_METHOD},
                {"method": bridge.FILE_CHANGE_APPROVAL_METHOD},
            ],
            "command_completion_items": [],
            "file_change_completion_items": [{"item_id": "fc-1", "status": "completed"}],
            "task_complete_fallback_used": True,
            "task_complete_fallback_count": 1,
            "elapsed_seconds": 0.2,
            "command_surface": {},
        },
    )
    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )

    rc = bridge._run_mode(args)
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["session_status"] == "missing_challenge_coverage"
    assert out["stop_result_class"] == "semantic_gate_failure"
    assert out["stop_result_detail"] == "missing_challenge_coverage"
    assert out["approval_request_methods"] == [
        bridge.COMMAND_APPROVAL_METHOD,
        bridge.FILE_CHANGE_APPROVAL_METHOD,
    ]
    assert out["file_change_completion_count"] == 1
    assert out["task_complete_fallback_used"] is True
    assert out["task_complete_fallback_count"] == 1
    assert out["stop_fields_fallback_used"] is True


@pytest.mark.parametrize(
    ("message", "expected_class"),
    [
        ("Timed out waiting for codex app-server response", "timeout"),
        ("codex app-server closed stdout. stderr=boom", "transport_failure"),
    ],
)
def test_main_reports_bridge_error_classification(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    message: str,
    expected_class: str,
) -> None:
    args = Namespace(command="run")

    monkeypatch.setattr(bridge, "_parse_args", lambda _argv=None: args)

    def _raise(_args: Namespace) -> int:
        raise bridge.BridgeError(message)

    monkeypatch.setattr(bridge, "_run_mode", _raise)

    rc = bridge.main([])
    err = json.loads(capsys.readouterr().err)

    assert rc == 1
    assert err["ok"] is False
    assert err["error"] == message
    assert err["error_class"] == expected_class


def test_execute_turn_records_approval_item_metadata(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class _FakeClient:
        def __init__(self, **_: object) -> None:
            self.messages = [
                {
                    "id": 77,
                    "method": bridge.COMMAND_APPROVAL_METHOD,
                    "params": {
                        "threadId": "thread-1",
                        "itemId": "item-1",
                        "command": "echo ok",
                        "cwd": "/tmp/work",
                    },
                },
                {
                    "method": "item/completed",
                    "params": {
                        "turnId": "turn-1",
                        "item": {
                            "type": "commandExecution",
                            "id": "item-1",
                            "status": "completed",
                            "exitCode": 0,
                            "aggregatedOutput": "ok",
                        },
                    },
                },
                {
                    "method": "item/completed",
                    "params": {
                        "turnId": "turn-1",
                        "item": {"type": "agentMessage", "text": "done"},
                    },
                },
                {
                    "method": "turn/completed",
                    "params": {"turn": {"id": "turn-1"}},
                },
            ]
            self.request_results: list[tuple[object, dict[str, object]]] = []

        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            if method == "initialize":
                return {"userAgent": "fake"}
            if method == "thread/start":
                return {"thread": {"id": "thread-1"}}
            if method == "turn/start":
                return {"turn": {"id": "turn-1"}}
            raise AssertionError(f"unexpected request {method}")

        def send_notification(self, method: str, params: dict[str, object] | None = None) -> None:
            return None

        def send_server_request_result(self, request_id: object, result: dict[str, object]) -> None:
            self.request_results.append((request_id, result))

        def next_message(self, *, timeout_seconds: float | None = None) -> dict[str, object]:
            if not self.messages:
                raise bridge.BridgeError("unexpected empty stream")
            return self.messages.pop(0)

        def close(self) -> None:
            return None

    monkeypatch.setattr(bridge, "AppServerClient", _FakeClient)

    result = bridge._execute_turn(
        codex_bin="codex",
        cwd=Path("."),
        prompt="ignored",
        model=None,
        timeout_seconds=5.0,
        approval_handler=lambda _method, _params: ("accept", {"ok": True}),
    )

    assert result["ok"] is True
    assert result["approval_requests"] == [
        {
            "method": bridge.COMMAND_APPROVAL_METHOD,
            "approval_id": "",
            "item_id": "item-1",
            "command": "echo ok",
            "cwd": "/tmp/work",
            "reason": "",
            "network_approval_context_present": False,
            "additional_permissions_present": False,
            "proposed_execpolicy_amendment_present": False,
            "proposed_network_policy_amendments_present": False,
            "grant_root": "",
            "decision": "accept",
            "metadata": {"ok": True},
        }
    ]


def test_execute_turn_records_file_change_completion_items(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    sent_results: list[tuple[object, dict[str, object]]] = []

    class _FakeClient:
        def __init__(self, **_: object) -> None:
            self.messages = [
                {
                    "id": 88,
                    "method": bridge.FILE_CHANGE_APPROVAL_METHOD,
                    "params": {
                        "threadId": "thread-2",
                        "itemId": "change-1",
                        "turnId": "turn-2",
                        "reason": "Need write access",
                        "grantRoot": "/tmp/work",
                    },
                },
                {
                    "method": "item/completed",
                    "params": {
                        "turnId": "turn-2",
                        "item": {"type": "fileChange", "id": "change-1", "status": "declined"},
                    },
                },
                {
                    "method": "item/completed",
                    "params": {
                        "turnId": "turn-2",
                        "item": {"type": "agentMessage", "text": "done"},
                    },
                },
                {
                    "method": "turn/completed",
                    "params": {"turn": {"id": "turn-2"}},
                },
            ]
        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            if method == "initialize":
                return {"userAgent": "fake"}
            if method == "thread/start":
                return {"thread": {"id": "thread-2"}}
            if method == "turn/start":
                return {"turn": {"id": "turn-2"}}
            raise AssertionError(f"unexpected request {method}")

        def send_notification(self, method: str, params: dict[str, object] | None = None) -> None:
            return None

        def send_server_request_result(self, request_id: object, result: dict[str, object]) -> None:
            sent_results.append((request_id, result))

        def next_message(self, *, timeout_seconds: float | None = None) -> dict[str, object]:
            if not self.messages:
                raise bridge.BridgeError("unexpected empty stream")
            return self.messages.pop(0)

        def close(self) -> None:
            return None

    monkeypatch.setattr(bridge, "AppServerClient", _FakeClient)

    result = bridge._execute_turn(
        codex_bin="codex",
        cwd=Path("."),
        prompt="ignored",
        model=None,
        timeout_seconds=5.0,
        approval_handler=lambda _method, _params: ("decline", {"ok": True}),
    )

    assert result["approval_requests"] == [
        {
            "method": bridge.FILE_CHANGE_APPROVAL_METHOD,
            "approval_id": "",
            "item_id": "change-1",
            "command": "",
            "cwd": "",
            "reason": "Need write access",
            "network_approval_context_present": False,
            "additional_permissions_present": False,
            "proposed_execpolicy_amendment_present": False,
            "proposed_network_policy_amendments_present": False,
            "grant_root": "/tmp/work",
            "decision": "decline",
            "metadata": {"ok": True},
        }
    ]
    assert result["file_change_completion_items"] == [
        {"item_id": "change-1", "turn_id": "turn-2", "status": "declined"}
    ]
    assert sent_results == [(88, {"decision": "decline"})]


def test_execute_turn_supports_structured_command_approval_decision(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    sent_results: list[tuple[object, dict[str, object]]] = []

    class _FakeClient:
        def __init__(self, **_: object) -> None:
            self.messages = [
                {
                    "id": 91,
                    "method": bridge.COMMAND_APPROVAL_METHOD,
                    "params": {
                        "threadId": "thread-3",
                        "itemId": "cmd-1",
                        "turnId": "turn-3",
                        "command": "curl https://example.com",
                        "cwd": "/tmp/work",
                    },
                },
                {
                    "method": "item/completed",
                    "params": {
                        "turnId": "turn-3",
                        "item": {"type": "agentMessage", "text": "done"},
                    },
                },
                {
                    "method": "turn/completed",
                    "params": {"turn": {"id": "turn-3"}},
                },
            ]
        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            if method == "initialize":
                return {"userAgent": "fake"}
            if method == "thread/start":
                return {"thread": {"id": "thread-3"}}
            if method == "turn/start":
                return {"turn": {"id": "turn-3"}}
            raise AssertionError(f"unexpected request {method}")

        def send_notification(self, method: str, params: dict[str, object] | None = None) -> None:
            return None

        def send_server_request_result(self, request_id: object, result: dict[str, object]) -> None:
            sent_results.append((request_id, result))

        def next_message(self, *, timeout_seconds: float | None = None) -> dict[str, object]:
            if not self.messages:
                raise bridge.BridgeError("unexpected empty stream")
            return self.messages.pop(0)

        def close(self) -> None:
            return None

    monkeypatch.setattr(bridge, "AppServerClient", _FakeClient)

    structured = {
        "applyNetworkPolicyAmendment": {
            "network_policy_amendment": {"action": "allow", "host": "example.com"}
        }
    }
    result = bridge._execute_turn(
        codex_bin="codex",
        cwd=Path("."),
        prompt="ignored",
        model=None,
        timeout_seconds=5.0,
        approval_handler=lambda _method, _params: (structured, {"ok": True}),
    )

    assert result["approval_requests"][0]["decision"] == structured
    assert sent_results == [(91, {"decision": structured})]


def test_execute_turn_conservatively_declines_invalid_structured_command_decision(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    sent_results: list[tuple[object, dict[str, object]]] = []

    class _FakeClient:
        def __init__(self, **_: object) -> None:
            self.messages = [
                {
                    "id": 92,
                    "method": bridge.COMMAND_APPROVAL_METHOD,
                    "params": {
                        "threadId": "thread-4",
                        "itemId": "cmd-2",
                        "turnId": "turn-4",
                        "command": "echo hi",
                        "cwd": "/tmp/work",
                    },
                },
                {
                    "method": "item/completed",
                    "params": {
                        "turnId": "turn-4",
                        "item": {"type": "agentMessage", "text": "done"},
                    },
                },
                {
                    "method": "turn/completed",
                    "params": {"turn": {"id": "turn-4"}},
                },
            ]
        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            if method == "initialize":
                return {"userAgent": "fake"}
            if method == "thread/start":
                return {"thread": {"id": "thread-4"}}
            if method == "turn/start":
                return {"turn": {"id": "turn-4"}}
            raise AssertionError(f"unexpected request {method}")

        def send_notification(self, method: str, params: dict[str, object] | None = None) -> None:
            return None

        def send_server_request_result(self, request_id: object, result: dict[str, object]) -> None:
            sent_results.append((request_id, result))

        def next_message(self, *, timeout_seconds: float | None = None) -> dict[str, object]:
            if not self.messages:
                raise bridge.BridgeError("unexpected empty stream")
            return self.messages.pop(0)

        def close(self) -> None:
            return None

    monkeypatch.setattr(bridge, "AppServerClient", _FakeClient)

    result = bridge._execute_turn(
        codex_bin="codex",
        cwd=Path("."),
        prompt="ignored",
        model=None,
        timeout_seconds=5.0,
        approval_handler=lambda _method, _params: ({"unexpected": {"value": True}}, {"ok": False}),
    )

    assert result["approval_requests"][0]["decision"] == "decline"
    assert sent_results == [(92, {"decision": "decline"})]


def test_run_mode_resolves_post_tool_command_from_completion_or_approval(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _KernelWithPostTool:
        def __init__(self) -> None:
            self.calls: list[tuple[str, dict[str, object]]] = []

        def dispatch(self, event: str, payload: dict[str, object]) -> dict[str, object]:
            self.calls.append((event, dict(payload)))
            if event == "stop":
                return {"session_status": "completed"}
            return {"proceed": True}

    fake_kernel = _KernelWithPostTool()
    monkeypatch.setattr(bridge, "CortexKernel", lambda **_: fake_kernel)
    monkeypatch.setattr(
        bridge,
        "_execute_turn",
        lambda **_: {
            "thread_id": "thread-link",
            "turn_id": "turn-link",
            "text": "final answer",
            "coverage_gaps": [],
            "duplicate_turn_completed_count": 0,
            "elapsed_seconds": 0.25,
            "approval_requests": [
                {
                    "method": bridge.COMMAND_APPROVAL_METHOD,
                    "item_id": "item-fallback",
                    "command": "/bin/zsh -lc 'pytest -q tests/test_app.py'",
                    "cwd": "/tmp/fallback-cwd",
                },
                {
                    "method": bridge.COMMAND_APPROVAL_METHOD,
                    "item_id": "item-priority",
                    "command": "echo from-approval",
                    "cwd": "/tmp/approval-cwd",
                },
            ],
            "command_completion_items": [
                {
                    "item_id": "item-fallback",
                    "status": "completed",
                    "exit_code": 0,
                    "aggregated_output": "ok",
                    "command": "",
                    "cwd": "",
                },
                {
                    "item_id": "item-priority",
                    "status": "completed",
                    "exit_code": 0,
                    "aggregated_output": "ok",
                    "command": "npm test",
                    "cwd": "/tmp/completion-cwd",
                },
            ],
            "command_surface": {},
        },
    )

    args = Namespace(
        command="run",
        codex_bin="codex",
        cwd=str(tmp_path),
        root=str(tmp_path),
        config_path=None,
        db_path=None,
        model=None,
        prompt="hello",
        timeout_seconds=1.0,
        schema_version=bridge.SCHEMA_VERSION,
    )
    rc = bridge._run_mode(args)
    _ = json.loads(capsys.readouterr().out)

    assert rc == 0
    post_tool_calls = [payload for event, payload in fake_kernel.calls if event == "post_tool_use"]
    assert len(post_tool_calls) == 2
    commands = [str(payload.get("command") or "") for payload in post_tool_calls]
    assert all(command.strip() for command in commands)
    assert "pytest -q tests/test_app.py" in commands
    assert "npm test" in commands
    fallback_call = next(payload for payload in post_tool_calls if payload.get("command") == "pytest -q tests/test_app.py")
    assert fallback_call["cwd"] == "/tmp/fallback-cwd"
    completion_call = next(payload for payload in post_tool_calls if payload.get("command") == "npm test")
    assert completion_call["cwd"] == "/tmp/completion-cwd"


def test_normalize_command_for_witness_unwraps_shell_lc_wrappers() -> None:
    assert bridge._normalize_command_for_witness("/bin/zsh -lc 'pytest -q'") == "pytest -q"
    assert bridge._normalize_command_for_witness("bash -lc \"python -m pytest -q\"") == "python -m pytest -q"
    assert bridge._normalize_command_for_witness("npm test") == "npm test"


def test_app_server_client_request_handles_notification_before_response() -> None:
    client = bridge.AppServerClient.__new__(bridge.AppServerClient)
    client.timeout_seconds = 1.0
    client._next_request_id = 1
    client._pending_messages = [{"method": "thread/status/changed", "params": {"threadId": "t1"}}]

    writes: list[dict[str, object]] = []
    client._write = lambda payload: writes.append(payload)

    queued = [{"id": 1, "result": {"thread": {"id": "t1"}}}]

    def _fake_read_message(timeout_seconds: float, *, allow_pending: bool = True) -> dict[str, object]:
        assert allow_pending is False
        return queued.pop(0)

    client._read_message = _fake_read_message

    result = bridge.AppServerClient.request(client, "thread/start", {"cwd": "/tmp"}, timeout_seconds=0.2)

    assert result == {"thread": {"id": "t1"}}
    assert writes[0]["method"] == "thread/start"
    assert client._pending_messages == [{"method": "thread/status/changed", "params": {"threadId": "t1"}}]


def test_execute_turn_falls_back_to_task_complete_when_turn_completed_missing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class _FakeClient:
        def __init__(self, **_: object) -> None:
            self.messages = [
                {
                    "method": "item/completed",
                    "params": {
                        "turnId": "turn-1",
                        "item": {"type": "agentMessage", "text": "DONE"},
                    },
                },
                {
                    "method": "codex/event/task_complete",
                    "params": {
                        "id": "turn-1",
                        "msg": {"turn_id": "turn-1", "last_agent_message": "DONE"},
                    },
                },
                {
                    "method": "thread/status/changed",
                    "params": {"threadId": "thread-1", "status": {"type": "idle"}},
                },
            ]

        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            if method == "initialize":
                return {"userAgent": "fake"}
            if method == "thread/start":
                return {"thread": {"id": "thread-1"}}
            if method == "turn/start":
                return {"turn": {"id": "turn-1"}}
            raise AssertionError(f"unexpected request {method}")

        def send_notification(self, method: str, params: dict[str, object] | None = None) -> None:
            return None

        def send_server_request_result(self, request_id: object, result: dict[str, object]) -> None:
            return None

        def next_message(self, *, timeout_seconds: float | None = None) -> dict[str, object]:
            if not self.messages:
                raise bridge.BridgeError("unexpected empty stream")
            return self.messages.pop(0)

        def close(self) -> None:
            return None

    monkeypatch.setattr(bridge, "AppServerClient", _FakeClient)

    result = bridge._execute_turn(
        codex_bin="codex",
        cwd=Path("."),
        prompt="ignored",
        model=None,
        timeout_seconds=5.0,
        approval_handler=lambda _method, _params: ("accept", {"ok": True}),
    )

    assert result["ok"] is True
    assert result["thread_id"] == "thread-1"
    assert result["turn_id"] == "turn-1"
    assert result["text"] == "DONE"
    assert "turn_completed_missing_used_task_complete_fallback" in result["coverage_gaps"]
    assert result["task_complete_fallback_used"] is True
    assert result["task_complete_fallback_count"] == 1


def test_start_thread_with_policy_fallback_uses_next_policy_on_compat_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []

    class _Client:
        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            assert method == "thread/start"
            policy = str((params or {}).get("approvalPolicy") or "")
            calls.append(policy)
            if policy == "untrusted":
                raise bridge.BridgeError("unknown variant `untrusted`")
            return {"thread": {"id": "thread-1"}}

    result, policy = bridge._start_thread_with_policy_fallback(
        client=_Client(),  # type: ignore[arg-type]
        cwd=Path("."),
        model=None,
        approval_policy_candidates=("untrusted", "unlessTrusted"),
    )

    assert result == {"thread": {"id": "thread-1"}}
    assert policy == "unlessTrusted"
    assert calls == ["untrusted", "unlessTrusted"]


def test_probe_model_reports_available_when_model_list_contains_target(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _Client:
        def __init__(self, **_: object) -> None:
            self.closed = False

        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            if method == "initialize":
                return {"serverInfo": {"name": "fake"}}
            if method == "model/list":
                return {"data": [{"id": "gpt-5.3-codex"}], "nextCursor": None}
            raise AssertionError(f"unexpected request {method}")

        def send_notification(self, method: str, params: dict[str, object] | None = None) -> None:
            assert method == "initialized"

        def close(self) -> None:
            self.closed = True

    monkeypatch.setattr(bridge, "AppServerClient", _Client)
    args = Namespace(
        codex_bin="codex",
        cwd=str(tmp_path),
        model="gpt-5.3-codex",
        timeout_seconds=1.0,
    )
    rc = bridge._probe_model(args)
    payload = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert payload["available"] is True
    assert payload["source"] == "model/list"


def test_probe_model_uses_exec_fallback_when_model_list_unavailable(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], tmp_path: Path
) -> None:
    class _Client:
        def __init__(self, **_: object) -> None:
            self.closed = False

        def request(self, method: str, params: dict[str, object] | None = None, **_: object) -> dict[str, object]:
            if method == "initialize":
                return {"serverInfo": {"name": "fake"}}
            if method == "model/list":
                raise bridge.BridgeError("method not found")
            raise AssertionError(f"unexpected request {method}")

        def send_notification(self, method: str, params: dict[str, object] | None = None) -> None:
            assert method == "initialized"

        def close(self) -> None:
            self.closed = True

    monkeypatch.setattr(bridge, "AppServerClient", _Client)

    class _Completed:
        returncode = 0
        stdout = "OK\n"
        stderr = ""

    monkeypatch.setattr(bridge.subprocess, "run", lambda *args, **kwargs: _Completed())
    args = Namespace(
        codex_bin="codex",
        cwd=str(tmp_path),
        model="gpt-5.3-codex",
        timeout_seconds=1.0,
    )
    rc = bridge._probe_model(args)
    payload = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert payload["available"] is True
    assert payload["source"] == "exec_fallback"
    assert payload["fallback_used"] is True
