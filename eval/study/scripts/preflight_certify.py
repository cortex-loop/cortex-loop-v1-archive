from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parent))

from common import (  # noqa: E402
    apply_overlay_toml,
    ensure_clean_dir,
    load_manifest,
    prepare_study_condition_workspace,
    resolve_python,
    run_command,
    run_pytest_subset,
    snapshot_environment,
    utc_now,
    write_json,
)

BASE_REQUIRED_TEST_PATHS = [
    "tests/test_adapters.py",
    "tests/test_stop_contract.py",
    "tests/test_hooks.py",
    "tests/test_runtime_latency_regression.py",
]

PROVIDER_TEST_PATHS = {
    "claude": [
        "tests/test_cli.py::test_runtime_install_creates_claude_profile_and_updates_adapter",
    ],
    "gemini": [
        "tests/test_gemini_hooks_bridge.py",
        "tests/replay/test_gemini_25_flash_replay.py",
        "tests/test_cli.py::test_runtime_install_creates_gemini_profile_and_updates_adapter",
    ],
    "openai": [
        "tests/test_openai_app_server_bridge.py",
        "tests/test_cli.py::test_runtime_install_creates_openai_profile_and_updates_adapter",
    ],
}

STUDY_INVARIANTS_MODE_MISMATCH = "study_invariants_mode_mismatch"


def _parse_json(stdout: str) -> dict[str, Any]:
    raw = stdout.strip()
    if not raw:
        raise ValueError("empty stdout")
    parsed = json.loads(raw)
    if not isinstance(parsed, dict):
        raise ValueError("stdout must be a JSON object")
    return parsed


def _parse_probe_stdout_payload(stdout: str) -> tuple[dict[str, Any], list[str]]:
    raw = str(stdout or "").strip()
    if not raw:
        return {}, ["openai_probe:stdout_empty"]
    try:
        parsed = json.loads(raw)
    except Exception:  # noqa: BLE001
        return {}, ["openai_probe:stdout_non_json"]
    if not isinstance(parsed, dict):
        return {}, ["openai_probe:stdout_non_json"]
    return parsed, []


def _classify_probe_stderr(stderr: str) -> list[str]:
    raw = str(stderr or "").strip()
    if not raw:
        return []
    try:
        parsed = json.loads(raw)
    except Exception:  # noqa: BLE001
        return []
    if not isinstance(parsed, dict):
        return []
    error_text = str(parsed.get("error") or "").strip().lower()
    if not error_text:
        return []
    if "timeout" in error_text or "timed out" in error_text:
        return ["openai_probe:bridge_error_timeout"]
    return []


def _parse_providers(manifest: dict[str, Any], providers: list[str] | None) -> list[str]:
    if providers:
        selected = [str(item).strip() for item in providers if str(item).strip()]
    else:
        selected = [str(item).strip() for item in manifest.get("default_providers", ["claude", "openai"]) if str(item).strip()]
    deduped: list[str] = []
    seen: set[str] = set()
    for provider in selected:
        if provider in seen:
            continue
        seen.add(provider)
        deduped.append(provider)
    if not deduped:
        raise RuntimeError("At least one provider is required for preflight.")
    unknown = [provider for provider in deduped if provider not in manifest.get("models", {})]
    if unknown:
        raise RuntimeError(f"Unknown providers for manifest model config: {', '.join(unknown)}")
    return deduped


def _required_test_paths(providers: list[str]) -> list[str]:
    paths = list(BASE_REQUIRED_TEST_PATHS)
    for provider in providers:
        paths.extend(PROVIDER_TEST_PATHS.get(provider, []))
    deduped: list[str] = []
    seen: set[str] = set()
    for path in paths:
        if path in seen:
            continue
        seen.add(path)
        deduped.append(path)
    return deduped


def _profile_check(root: Path, profile: str, manifest: dict[str, Any]) -> dict[str, Any]:
    ensure_clean_dir(root)
    prep = prepare_study_condition_workspace(
        condition="B",
        provider=profile,
        workspace=root,
        manifest=manifest,
    )
    errors: list[str] = []
    if not prep.get("ok", True):
        validity_code = str(prep.get("validity_code") or "").strip()
        if validity_code:
            errors.append(validity_code)
        else:
            errors.append("runtime_prepare_failed")
    return {
        "profile": profile,
        "root": str(root),
        "prep": prep,
        "study_invariants_mode": prep.get("study_invariants_mode"),
        "ok": not errors,
        "errors": errors,
    }


def _probe_claude_hooks(root: Path) -> dict[str, Any]:
    python = resolve_python()
    apply_overlay_toml(root / "cortex.toml", {"invariants": {"run_on_stop": False}})
    payloads = [
        (
            "cortex.hooks.session_start",
            {"session_id": "preflight-claude", "source": "preflight"},
            "session_start",
        ),
        (
            "cortex.hooks.pre_tool_use",
            {
                "session_id": "preflight-claude",
                "tool_name": "Bash",
                "tool_input": {"command": "echo preflight"},
            },
            "pre_tool_use",
        ),
        (
            "cortex.hooks.post_tool_use",
            {
                "session_id": "preflight-claude",
                "tool_name": "Bash",
                "tool_input": {"command": "echo preflight"},
                "tool_response": {"stdout": "preflight", "stderr": "", "exit_code": 0},
            },
            "post_tool_use",
        ),
        (
            "cortex.hooks.stop",
            {
                "session_id": "preflight-claude",
                "run_invariants": False,
                "stop_fields": {
                    "summary": "preflight stop",
                    "challenge_coverage": {
                        "null_inputs": True,
                        "boundary_values": True,
                        "error_handling": True,
                        "graveyard_regression": True,
                    },
                    "requirement_audit": {
                        "items": [
                            {
                                "id": "preflight_contract",
                                "status": "pass",
                                "evidence": ["cortex.toml"],
                            }
                        ],
                        "completeness_verdict": "pass",
                    },
                },
            },
            "stop",
        ),
    ]

    results: list[dict[str, Any]] = []
    errors: list[str] = []
    for module_name, payload, event in payloads:
        run = run_command(
            [
                python,
                "-m",
                module_name,
                "--root",
                str(root),
                "--schema-version",
                "claude_native_v1",
            ],
            cwd=root,
            stdin_text=json.dumps(payload),
            timeout=120,
        )
        parsed: dict[str, Any] | None = None
        if run["return_code"] != 0:
            errors.append(f"{module_name}:return_code_{run['return_code']}")
        try:
            parsed = _parse_json(run["stdout"])
            if event == "session_start" and not parsed.get("ok"):
                errors.append(f"{module_name}:invalid_session_start_response")
            if event == "pre_tool_use":
                hs = parsed.get("hookSpecificOutput")
                if not isinstance(hs, dict) or hs.get("permissionDecision") not in {"allow", "deny"}:
                    errors.append(f"{module_name}:invalid_permission_decision")
            if event in {"post_tool_use", "stop"} and parsed.get("decision") == "block":
                errors.append(f"{module_name}:unexpected_block")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{module_name}:json_parse_error:{exc}")
        results.append({"module": module_name, "run": run, "parsed": parsed})

    event_counts: dict[str, int] = {}
    db_path = root / ".cortex" / "cortex.db"
    if db_path.exists():
        with sqlite3.connect(db_path) as conn:
            rows = conn.execute("SELECT hook, COUNT(*) FROM events GROUP BY hook").fetchall()
        event_counts = {str(row[0]): int(row[1]) for row in rows}
    for hook in ("SessionStart", "PreToolUse", "PostToolUse", "Stop"):
        if event_counts.get(hook, 0) < 1:
            errors.append(f"missing_event_row:{hook}")

    return {
        "profile": "claude",
        "results": results,
        "event_counts": event_counts,
        "ok": not errors,
        "errors": errors,
        "warnings": [],
    }


def _probe_gemini_hooks(root: Path) -> dict[str, Any]:
    python = resolve_python()
    apply_overlay_toml(root / "cortex.toml", {"invariants": {"run_on_stop": False}})
    base = {
        "session_id": "preflight-gemini",
        "hook_event_name": "SessionStart",
        "timestamp": utc_now(),
        "cwd": str(root),
        "transcript_path": str(root / ".gemini" / "transcript.json"),
        "source": "preflight",
    }
    stop_fields = {
        "summary": "completed with checks",
        "challenge_coverage": {
            "null_inputs": "covered",
            "boundary_values": "covered",
            "error_handling": "covered",
            "graveyard_regression": "covered",
        },
    }

    cases = [
        ("SessionStart", {**base, "hook_event_name": "SessionStart"}, "json"),
        (
            "BeforeTool",
            {
                **base,
                "hook_event_name": "BeforeTool",
                "tool_name": "Bash",
                "tool_input": {"command": "echo preflight"},
            },
            "json",
        ),
        (
            "AfterTool",
            {
                **base,
                "hook_event_name": "AfterTool",
                "tool_name": "Bash",
                "tool_input": {"command": "echo preflight"},
                "tool_response": {"stdout": "preflight", "stderr": "", "exit_code": 0},
            },
            "json",
        ),
        (
            "BeforeAgent",
            {
                **base,
                "hook_event_name": "BeforeAgent",
                "prompt": "preflight prompt",
            },
            "json",
        ),
        (
            "AfterAgent",
            {
                **base,
                "hook_event_name": "AfterAgent",
                "prompt": "preflight prompt",
                "prompt_response": "Done.\nSTOP_FIELDS_JSON: " + json.dumps(stop_fields, sort_keys=True),
                "stop_hook_active": False,
            },
            "pass",
        ),
        (
            "AfterAgent",
            {
                **base,
                "hook_event_name": "AfterAgent",
                "prompt": "preflight prompt",
                "prompt_response": "Done without markers.",
                "stop_hook_active": False,
            },
            "deny",
        ),
        (
            "AfterAgent",
            {
                **base,
                "hook_event_name": "AfterAgent",
                "prompt": "preflight prompt",
                "prompt_response": "Done without markers.",
                "stop_hook_active": True,
            },
            "halt",
        ),
    ]

    results: list[dict[str, Any]] = []
    errors: list[str] = []
    for event, payload, expectation in cases:
        run = run_command(
            [python, "-m", "cortex_ops_cli.gemini_hooks", event, "--root", str(root)],
            cwd=root,
            stdin_text=json.dumps(payload),
            timeout=120,
        )
        parsed: dict[str, Any] | None = None
        if run["return_code"] != 0:
            errors.append(f"{event}:{expectation}:return_code_{run['return_code']}")
        try:
            parsed = _parse_json(run["stdout"])
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{event}:{expectation}:json_parse_error:{exc}")
            parsed = {}

        if isinstance(parsed, dict):
            hs = parsed.get("hookSpecificOutput")
            if isinstance(hs, dict) and hs.get("clearContext") is True:
                errors.append(f"{event}:{expectation}:clear_context_set")

            if expectation == "deny" and parsed.get("decision") != "deny":
                errors.append("after_agent_deny_case_not_denied")
            if expectation == "halt" and parsed.get("continue") is not False:
                errors.append("after_agent_retry_case_not_halted")
            if expectation == "pass":
                bad = parsed.get("decision") == "deny" or parsed.get("continue") is False
                if bad:
                    errors.append("after_agent_pass_case_blocked")

        results.append(
            {
                "event": event,
                "expectation": expectation,
                "run": run,
                "parsed": parsed,
            }
        )

    return {
        "profile": "gemini",
        "results": results,
        "ok": not errors,
        "errors": errors,
        "warnings": [],
    }


def _probe_openai_approval_blocking(root: Path, manifest: dict[str, Any]) -> dict[str, Any]:
    python = resolve_python()
    model_cfg = manifest.get("models", {}).get("openai", {}) if isinstance(manifest.get("models"), dict) else {}
    codex_bin = str(model_cfg.get("cli") or "codex")
    probe_order = model_cfg.get("probe_order") if isinstance(model_cfg.get("probe_order"), list) else []
    timeout_seconds = min(60, int(model_cfg.get("timeout_seconds", 420)))

    model_probe_attempts: list[dict[str, Any]] = []
    selected_model = ""
    for candidate in [str(item).strip() for item in probe_order if str(item).strip()]:
        probe_model_cmd = [
            python,
            "-m",
            "cortex_ops_cli.openai_app_server_bridge",
            "probe-model",
            "--schema-version",
            "openai_app_server_v1",
            "--codex-bin",
            codex_bin,
            "--cwd",
            str(root),
            "--timeout-seconds",
            str(timeout_seconds),
            "--model",
            candidate,
        ]
        probe_model_run = run_command(probe_model_cmd, cwd=root, timeout=timeout_seconds + 5)
        probe_model_payload: dict[str, Any] = {}
        probe_model_errors: list[str] = []
        if probe_model_run["return_code"] not in {0, 2}:
            probe_model_errors.append(f"openai_model_probe:return_code_{probe_model_run['return_code']}")
        try:
            probe_model_payload = _parse_json(probe_model_run["stdout"])
        except Exception as exc:  # noqa: BLE001
            probe_model_errors.append(f"openai_model_probe:json_parse_error:{exc}")

        available = bool(probe_model_payload.get("available")) if probe_model_payload else False
        attempt = {
            "candidate": candidate,
            "run": probe_model_run,
            "payload": probe_model_payload,
            "errors": probe_model_errors,
            "available": available,
        }
        model_probe_attempts.append(attempt)
        if available and not probe_model_errors:
            selected_model = candidate
            break

    cmd = [
        python,
        "-m",
        "cortex_ops_cli.openai_app_server_bridge",
        "probe-approval-blocking",
        "--schema-version",
        "openai_app_server_v1",
        "--codex-bin",
        codex_bin,
        "--cwd",
        str(root),
        "--timeout-seconds",
        str(timeout_seconds),
    ]
    if selected_model:
        cmd.extend(["--model", selected_model])

    attempts: list[dict[str, Any]] = []
    consecutive_passes = 0
    required_consecutive_passes = 3
    max_attempts = 9

    # probe-approval-blocking runs a three-case matrix; budget timeout across all cases.
    probe_case_count = 3
    probe_process_timeout = (timeout_seconds * probe_case_count) + 15

    for attempt in range(1, max_attempts + 1):
        run = run_command(cmd, cwd=root, timeout=probe_process_timeout)
        attempt_errors: list[str] = []
        if run["return_code"] != 0:
            attempt_errors.append(f"openai_probe:return_code_{run['return_code']}")
        payload, stdout_errors = _parse_probe_stdout_payload(str(run.get("stdout") or ""))
        attempt_errors.extend(stdout_errors)
        attempt_errors.extend(_classify_probe_stderr(str(run.get("stderr") or "")))

        coverage_gaps = payload.get("coverage_gaps") if isinstance(payload.get("coverage_gaps"), list) else []
        normalized_gaps = sorted({str(item) for item in coverage_gaps if str(item).strip()})
        hard_non_promotable_gap = "pre_tool_use_nonblocking_approval" in normalized_gaps
        approval_blocking_proven = bool(payload.get("blocked_decline_observed")) and "pre_tool_use_nonblocking_approval" not in normalized_gaps
        attempt_ok = not attempt_errors and approval_blocking_proven
        if attempt_ok:
            consecutive_passes += 1
        else:
            consecutive_passes = 0
        attempts.append(
            {
                "attempt": attempt,
                "run": run,
                "payload": payload,
                "errors": attempt_errors,
                "coverage_gaps": normalized_gaps,
                "approval_blocking_proven": approval_blocking_proven,
                "attempt_ok": attempt_ok,
                "consecutive_passes": consecutive_passes,
            }
        )
        if hard_non_promotable_gap:
            break
        if consecutive_passes >= required_consecutive_passes:
            break

    selected = attempts[-1]
    selected_errors = list(selected.get("errors", []))
    selected_payload = selected.get("payload") if isinstance(selected.get("payload"), dict) else {}
    normalized_gaps = [str(item) for item in selected.get("coverage_gaps", [])]
    aggregated_gaps = sorted(
        {
            str(item)
            for attempt in attempts
            for item in attempt.get("coverage_gaps", [])
            if str(item).strip()
        }
    )
    approval_blocking_proven = bool(selected.get("approval_blocking_proven"))

    warnings: list[str] = []
    if "pre_tool_use_nonblocking_approval" in aggregated_gaps:
        warnings.append("pre_tool_use_nonblocking_approval")
    if "pre_tool_use_partial_surface_trusted_commands" in aggregated_gaps:
        warnings.append("pre_tool_use_partial_surface_trusted_commands")

    model_probe_ok = bool(selected_model)
    if not model_probe_ok:
        selected_errors.append("openai_model_probe_failed")

    promotable = bool(
        not selected_errors
        and approval_blocking_proven
        and "pre_tool_use_nonblocking_approval" not in aggregated_gaps
        and consecutive_passes >= required_consecutive_passes
    )
    quarantine_reason = ""
    if not promotable:
        if not model_probe_ok:
            quarantine_reason = "openai_model_probe_failed"
        elif selected_errors:
            quarantine_reason = "openai_probe_failed"
        elif "pre_tool_use_nonblocking_approval" in aggregated_gaps:
            quarantine_reason = "pre_tool_use_nonblocking_approval"
        elif aggregated_gaps:
            quarantine_reason = aggregated_gaps[0]
        elif consecutive_passes < required_consecutive_passes:
            quarantine_reason = "openai_probe_requires_three_consecutive_passes"
        else:
            quarantine_reason = "openai_approval_blocking_unproven"

    return {
        "profile": "openai",
        "run": selected.get("run"),
        "attempts": attempts,
        "required_consecutive_passes": required_consecutive_passes,
        "max_attempts": max_attempts,
        "consecutive_passes": consecutive_passes,
        "payload": selected_payload,
        "ok": not selected_errors,
        "errors": selected_errors,
        "warnings": warnings,
        "model_probe": {
            "selected_model": selected_model,
            "attempts": model_probe_attempts,
            "ok": model_probe_ok,
        },
        "capability": {
            "approval_blocking_proven": approval_blocking_proven,
            "coverage_gaps": aggregated_gaps,
            "promotable": promotable,
            "quarantine_reason": quarantine_reason,
        },
    }


def _write_failure_markdown(path: Path, failures: list[str], warnings: list[str]) -> None:
    lines = ["# Preflight diagnostics", ""]
    lines.append("## Failures")
    if failures:
        for failure in failures:
            lines.append(f"- {failure}")
    else:
        lines.append("- none")
    lines.append("")
    lines.append("## Warnings")
    if warnings:
        for warning in warnings:
            lines.append(f"- {warning}")
    else:
        lines.append("- none")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_preflight(
    manifest_path: Path,
    output_dir: Path,
    *,
    providers: list[str] | None = None,
) -> dict[str, Any]:
    manifest = load_manifest(manifest_path)
    provider_list = _parse_providers(manifest, providers)
    output_dir.mkdir(parents=True, exist_ok=True)

    test_runs: list[dict[str, Any]] = []
    tests_ok = True
    for test_path in _required_test_paths(provider_list):
        attempts: list[dict[str, Any]] = []
        for _ in range(2):
            run = run_pytest_subset([test_path])
            attempts.append(run)
            if run["return_code"] == 0:
                break
        test_runs.append({"path": test_path, "attempts": attempts})
        if attempts[-1]["return_code"] != 0:
            tests_ok = False

    profiles_dir = output_dir / "preflight_roots"
    profile_checks: dict[str, Any] = {}
    probes: dict[str, Any] = {}

    for provider in provider_list:
        root = profiles_dir / provider
        profile_checks[provider] = _profile_check(root, provider, manifest)
        if provider == "claude":
            probes[provider] = _probe_claude_hooks(root)
        elif provider == "gemini":
            probes[provider] = _probe_gemini_hooks(root)
        elif provider == "openai":
            probes[provider] = _probe_openai_approval_blocking(root, manifest)

    failures: list[str] = []
    warnings: list[str] = []
    if not tests_ok:
        failures.append("test_subset_failed")

    for provider, report in profile_checks.items():
        if report.get("ok"):
            continue
        for error in report.get("errors", []):
            token = str(error)
            if token == STUDY_INVARIANTS_MODE_MISMATCH:
                failures.append(STUDY_INVARIANTS_MODE_MISMATCH)
            else:
                failures.append(f"{provider}:{token}")

    provider_capabilities: dict[str, Any] = {}
    for provider in provider_list:
        if provider == "gemini":
            provider_capabilities[provider] = {
                "promotable": False,
                "quarantine_reason": "gemini_quarantine_default",
                "coverage_gaps": [],
            }
        else:
            provider_capabilities[provider] = {
                "promotable": True,
                "quarantine_reason": "",
                "coverage_gaps": [],
            }

        probe = probes.get(provider)
        if not isinstance(probe, dict):
            continue
        probe_errors = [str(error) for error in probe.get("errors", [])]
        if provider == "openai":
            warnings.extend([f"{provider}:{error}" for error in probe_errors])
        else:
            failures.extend([f"{provider}:{error}" for error in probe_errors])
        for warning in probe.get("warnings", []):
            warnings.append(f"{provider}:{warning}")

        if provider == "openai":
            capability = probe.get("capability") if isinstance(probe.get("capability"), dict) else {}
            provider_capabilities[provider] = {
                "promotable": bool(capability.get("promotable")),
                "quarantine_reason": str(capability.get("quarantine_reason") or ""),
                "coverage_gaps": [str(item) for item in capability.get("coverage_gaps", [])],
                "approval_blocking_proven": bool(capability.get("approval_blocking_proven")),
            }

    preflight = {
        "manifest": str(manifest_path),
        "schema_version": manifest.get("schema_version"),
        "timestamp_utc": utc_now(),
        "environment": snapshot_environment(),
        "providers": provider_list,
        "tests": test_runs,
        "profiles": profile_checks,
        "probes": probes,
        "provider_capabilities": provider_capabilities,
        "ok": not failures,
        "failures": failures,
        "warnings": warnings,
    }
    write_json(output_dir / "preflight_report.json", preflight)
    if failures or warnings:
        _write_failure_markdown(output_dir / "preflight_failures.md", failures, warnings)
    return preflight


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="eval/study/manifest.json")
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--providers", default="claude,openai")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    providers = [token.strip() for token in str(args.providers).split(",") if token.strip()]
    preflight = run_preflight(
        Path(args.manifest).resolve(),
        Path(args.output_dir).resolve(),
        providers=providers,
    )
    print(json.dumps({"ok": preflight["ok"], "failures": preflight["failures"]}, sort_keys=True))
    return 0 if preflight["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
