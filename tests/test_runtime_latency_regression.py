from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from cortex import cli as cortex_cli
from cortex.adapters import GenericAdapter
from cortex.core import CortexKernel
from cortex_ops_cli._adapter_validation import HARNESS_TEST_COMMAND


def _percentile(values_ms: list[float], fraction: float) -> float:
    ordered = sorted(values_ms)
    index = max(0, min(len(ordered) - 1, int(len(ordered) * fraction) - 1))
    return ordered[index]


def _latency_stats(values_ms: list[float]) -> tuple[float, float, float]:
    return _percentile(values_ms, 0.50), _percentile(values_ms, 0.95), _percentile(values_ms, 0.99)


def _print_latency(label: str, values_ms: list[float]) -> tuple[float, float, float]:
    p50, p95, p99 = _latency_stats(values_ms)
    print(f"\n  {label}: p50={p50:.1f}ms p95={p95:.1f}ms p99={p99:.1f}ms")
    return p50, p95, p99


def _assert_confirmed_p95_envelope(
    run_once: Any,
    *,
    thresholds_ms: dict[str, float],
    confirmation_runs: int = 2,
) -> None:
    last_failures: dict[str, tuple[float, float]] = {}
    for attempt in range(1, confirmation_runs + 1):
        stats = run_once()
        last_failures = {
            label: (p95, thresholds_ms[label])
            for label, (_p50, p95, _p99) in stats.items()
            if p95 > thresholds_ms[label]
        }
        if not last_failures:
            return
        if attempt < confirmation_runs:
            summary = ", ".join(
                f"{label} p95={p95:.1f}ms>{limit:.1f}ms"
                for label, (p95, limit) in sorted(last_failures.items())
            )
            print(
                "\n  latency confirmation retry "
                f"{attempt}/{confirmation_runs - 1} after host-sensitive failure: {summary}"
            )

    failures = ", ".join(
        f"{label} p95={p95:.1f}ms>{limit:.1f}ms"
        for label, (p95, limit) in sorted(last_failures.items())
    )
    raise AssertionError(f"confirmed latency envelope failure: {failures}")


def _measure(samples: int, fn: Any) -> list[float]:
    values_ms: list[float] = []
    for idx in range(samples):
        start = time.perf_counter()
        fn(idx)
        values_ms.append((time.perf_counter() - start) * 1000.0)
    return values_ms


def _init_gemini_runtime(root: Path, capsys: Any) -> None:
    assert cortex_cli.main(["init", "--root", str(root)]) == 0
    _ = capsys.readouterr()
    assert cortex_cli.main(["runtime", "install", "--profile", "gemini", "--root", str(root)]) == 0
    _ = capsys.readouterr()


def _run_bridge(*, root: Path, event: str, payload: dict[str, object]) -> tuple[float, dict[str, object], str]:
    start = time.perf_counter()
    proc = subprocess.run(
        [sys.executable, "-m", "cortex_ops_cli.gemini_hooks", event, "--root", str(root)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=False,
    )
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    raw_stdout = proc.stdout.strip()
    assert proc.returncode == 0, f"{event} failed: stderr={proc.stderr!r}"
    assert raw_stdout.startswith("{") and raw_stdout.endswith("}")
    parsed = json.loads(raw_stdout)
    assert isinstance(parsed, dict)
    return elapsed_ms, parsed, raw_stdout


def test_kernel_dispatch_latency_envelope_inproc(tmp_path: Path, capsys: Any) -> None:
    def _run_once() -> dict[str, tuple[float, float, float]]:
        root = tmp_path / "kernel-latency-inproc"
        assert cortex_cli.main(["init", "--root", str(root)]) == 0
        _ = capsys.readouterr()
        kernel = CortexKernel(
            root=root,
            config_path=root / "cortex.toml",
            db_path=root / ".cortex" / "cortex.db",
            adapter=GenericAdapter(),
        )

        kernel.dispatch("session_start", {"session_id": "perf-inproc-warmup", "objective": "warmup"})
        kernel.dispatch(
            "pre_tool_use",
            {"session_id": "perf-inproc", "tool_name": "Read", "tool_input": {"path": "README.md"}},
        )
        kernel.dispatch(
            "post_tool_use",
            {
                "session_id": "perf-inproc",
                "tool_name": "Read",
                "tool_input": {"path": "README.md"},
                "tool_response": {"ok": True},
                "status": "ok",
            },
        )
        kernel.dispatch(
            "stop",
            {
                "session_id": "perf-inproc-stop-warmup",
                "run_invariants": False,
                "stop_fields": {
                    "challenge_coverage": {
                        "null_inputs": True,
                        "boundary_values": True,
                        "error_handling": True,
                        "graveyard_regression": True,
                    }
                },
            },
        )

        pre_samples = _measure(
            150,
            lambda _: kernel.dispatch(
                "pre_tool_use",
                {"session_id": "perf-inproc", "tool_name": "Read", "tool_input": {"path": "README.md"}},
            ),
        )
        post_samples = _measure(
            150,
            lambda _: kernel.dispatch(
                "post_tool_use",
                {
                    "session_id": "perf-inproc",
                    "tool_name": "Read",
                    "tool_input": {"path": "README.md"},
                    "tool_response": {"ok": True},
                    "status": "ok",
                },
            ),
        )
        stop_samples = _measure(
            150,
            lambda idx: kernel.dispatch(
                "stop",
                {
                    "session_id": f"perf-inproc-stop-{idx}",
                    "run_invariants": False,
                    "stop_fields": {
                        "challenge_coverage": {
                            "null_inputs": True,
                            "boundary_values": True,
                            "error_handling": True,
                            "graveyard_regression": True,
                        }
                    },
                },
            ),
        )

        return {
            "kernel.pre_tool_use": _print_latency("kernel.pre_tool_use", pre_samples),
            "kernel.post_tool_use": _print_latency("kernel.post_tool_use", post_samples),
            "kernel.stop": _print_latency("kernel.stop", stop_samples),
        }

    _assert_confirmed_p95_envelope(
        _run_once,
        thresholds_ms={
            "kernel.pre_tool_use": 15.0,
            "kernel.post_tool_use": 15.0,
            "kernel.stop": 35.0,
        },
    )


def test_gemini_bridge_latency_envelope_subprocess(tmp_path: Path, capsys: Any) -> None:
    def _run_once() -> dict[str, tuple[float, float, float]]:
        root = tmp_path / "bridge-latency-subprocess"
        _init_gemini_runtime(root, capsys)

        _run_bridge(
            root=root,
            event="SessionStart",
            payload={
                "session_id": "perf-bridge-warmup",
                "hook_event_name": "SessionStart",
                "cwd": str(root),
                "timestamp": "2026-03-05T00:00:00Z",
            },
        )

        session_start_samples = _measure(
            30,
            lambda idx: _run_bridge(
                root=root,
                event="SessionStart",
                payload={
                    "session_id": f"perf-ss-{idx}",
                    "hook_event_name": "SessionStart",
                    "cwd": str(root),
                    "timestamp": "2026-03-05T00:00:00Z",
                },
            ),
        )
        before_tool_samples = _measure(
            30,
            lambda idx: _run_bridge(
                root=root,
                event="BeforeTool",
                payload={
                    "session_id": "perf-tools",
                    "hook_event_name": "BeforeTool",
                    "tool_name": "Bash",
                    "tool_input": {"command": HARNESS_TEST_COMMAND, "attempt": idx},
                },
            ),
        )
        after_tool_samples = _measure(
            30,
            lambda idx: _run_bridge(
                root=root,
                event="AfterTool",
                payload={
                    "session_id": "perf-tools",
                    "hook_event_name": "AfterTool",
                    "tool_name": "Bash",
                    "tool_input": {"command": HARNESS_TEST_COMMAND, "attempt": idx},
                    "tool_response": {"ok": True, "stdout": ".", "stderr": "", "exit_code": 0},
                    "status": "ok",
                },
            ),
        )
        before_agent_samples = _measure(
            30,
            lambda idx: _run_bridge(
                root=root,
                event="BeforeAgent",
                payload={
                    "session_id": "perf-agent",
                    "hook_event_name": "BeforeAgent",
                    "prompt": f"turn {idx}",
                },
            ),
        )
        after_agent_samples = _measure(
            30,
            lambda idx: _run_bridge(
                root=root,
                event="AfterAgent",
                payload={
                    "session_id": f"perf-stop-pass-{idx}",
                    "hook_event_name": "AfterAgent",
                    "prompt_response": (
                        "Done.\nSTOP_FIELDS_JSON: "
                        '{"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]},'
                        '"boundary_values":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]},'
                        '"error_handling":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]},'
                        '"graveyard_regression":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]}},'
                        '"requirement_audit":{"items":[{"id":"BUGFIX","status":"pass","evidence":["tests/invariants/example_invariant_test.py"]}],'
                        '"completeness_verdict":"pass"},'
                        '"truth_claims":{"tests_ran":["python -m pytest -q tests/test_normalize_port.py"]}}'
                    ),
                },
            ),
        )

        return {
            "bridge.SessionStart": _print_latency("bridge.SessionStart", session_start_samples),
            "bridge.BeforeTool": _print_latency("bridge.BeforeTool", before_tool_samples),
            "bridge.AfterTool": _print_latency("bridge.AfterTool", after_tool_samples),
            "bridge.BeforeAgent": _print_latency("bridge.BeforeAgent", before_agent_samples),
            "bridge.AfterAgent(shared_harness)": _print_latency(
                "bridge.AfterAgent(shared_harness)", after_agent_samples
            ),
        }

    _assert_confirmed_p95_envelope(
        _run_once,
        thresholds_ms={
            "bridge.SessionStart": 250.0,
            "bridge.BeforeTool": 220.0,
            "bridge.AfterTool": 220.0,
            "bridge.BeforeAgent": 220.0,
            "bridge.AfterAgent(shared_harness)": 400.0,
        },
    )


def test_bridge_stdout_contract_under_latency_sampling(tmp_path: Path, capsys: Any) -> None:
    root = tmp_path / "bridge-stdout-contract"
    _init_gemini_runtime(root, capsys)

    samples = [
        (
            "SessionStart",
            {
                "session_id": "stdout-session",
                "hook_event_name": "SessionStart",
                "cwd": str(root),
                "timestamp": "2026-03-05T00:00:00Z",
            },
        ),
        (
            "BeforeTool",
            {
                "session_id": "stdout-session",
                "hook_event_name": "BeforeTool",
                "tool_name": "Bash",
                "tool_input": {"command": HARNESS_TEST_COMMAND},
            },
        ),
        (
            "AfterTool",
            {
                "session_id": "stdout-session",
                "hook_event_name": "AfterTool",
                "tool_name": "Bash",
                "tool_input": {"command": HARNESS_TEST_COMMAND},
                "tool_response": {"ok": True, "stdout": ".", "stderr": "", "exit_code": 0},
                "status": "ok",
            },
        ),
        (
            "BeforeAgent",
            {
                "session_id": "stdout-session",
                "hook_event_name": "BeforeAgent",
                "prompt": "Continue.",
            },
        ),
        (
            "AfterAgent",
            {
                "session_id": "stdout-session-pass",
                "hook_event_name": "AfterAgent",
                "prompt_response": (
                    "Done.\nSTOP_FIELDS_JSON: "
                    '{"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]},'
                    '"boundary_values":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]},'
                    '"error_handling":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]},'
                    '"graveyard_regression":{"covered":true,"evidence":["tests/invariants/example_invariant_test.py"]}},'
                    '"truth_claims":{"tests_ran":["python -m pytest -q tests/test_normalize_port.py"]}}'
                ),
            },
        ),
    ]
    for event, payload in samples:
        _elapsed, parsed, raw_stdout = _run_bridge(root=root, event=event, payload=payload)
        assert isinstance(parsed, dict)
        assert "Traceback" not in raw_stdout
        assert raw_stdout.count("{") >= 1
