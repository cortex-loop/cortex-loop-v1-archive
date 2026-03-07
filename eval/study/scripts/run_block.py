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
    balanced_capped_schedule,
    copy_fixture,
    load_manifest,
    load_tasks,
    model_forbidden,
    prepare_study_condition_workspace,
    randomize_block_schedule,
    read_checkpoint,
    repo_root,
    resolve_python,
    run_command,
    sanitize_text,
    update_checkpoint,
    utc_now,
    write_json,
)


def _parse_json_text(raw: str) -> Any:
    text = raw.strip()
    if not text:
        return None
    return json.loads(text)


class StudyValidityError(RuntimeError):
    def __init__(self, *, validity_code: str, details: dict[str, Any], slot_id: str) -> None:
        super().__init__(f"{validity_code} at slot {slot_id}")
        self.validity_code = validity_code
        self.details = details
        self.slot_id = slot_id


def _probe_model(provider: str, config: dict[str, Any], model: str) -> dict[str, Any]:
    cli = str(config["cli"])
    timeout = min(60, int(config.get("timeout_seconds", 120)))
    if provider == "claude":
        cmd = [
            cli,
            "-p",
            "--no-session-persistence",
            "--output-format",
            "json",
            "--dangerously-skip-permissions",
            "--model",
            model,
            "Reply with OK only.",
        ]
    elif provider == "gemini":
        cmd = [
            cli,
            "--model",
            model,
            "--approval-mode",
            "yolo",
            "--output-format",
            "json",
            "--prompt",
            "Reply with OK only.",
        ]
    elif provider == "openai":
        python = resolve_python()
        cmd = [
            python,
            "-m",
            "cortex_ops_cli.openai_app_server_bridge",
            "probe-model",
            "--schema-version",
            "openai_app_server_v1",
            "--codex-bin",
            cli,
            "--cwd",
            str(repo_root()),
            "--timeout-seconds",
            str(timeout),
            "--model",
            model,
        ]
    else:
        raise RuntimeError(f"Unsupported provider: {provider}")
    run = run_command(cmd, cwd=repo_root(), timeout=timeout + 10)
    run["available"] = run["return_code"] == 0
    if provider == "openai":
        try:
            payload = _parse_json_text(str(run.get("stdout") or ""))
        except Exception:  # noqa: BLE001
            payload = None
        if isinstance(payload, dict):
            run["available"] = bool(payload.get("available"))
            run["probe_payload"] = payload
    return run


def resolve_model_map(manifest: dict[str, Any], *, providers: list[str]) -> dict[str, str]:
    resolved: dict[str, str] = {}
    model_cfg = manifest["models"]
    for provider in providers:
        if provider not in model_cfg:
            raise RuntimeError(f"Missing model config for provider: {provider}")
        cfg = model_cfg[provider]
        forbidden = list(cfg.get("forbidden_tokens", []))
        for candidate in cfg.get("probe_order", []):
            if model_forbidden(str(candidate), forbidden):
                continue
            run = _probe_model(provider, cfg, str(candidate))
            if run["return_code"] == 0:
                resolved[provider] = str(candidate)
                break
    if len(resolved) != len(providers):
        missing = [provider for provider in providers if provider not in resolved]
        raise RuntimeError(f"Model probe failed for: {', '.join(missing)}")
    return resolved


def _render_prompt(
    task_prompt: str,
    *,
    provider: str,
    condition: str,
    instruction_file: Path | None,
) -> str:
    baseline = (
        "Work inside the current project directory. Make required file changes, run local tests, and finish only after verification."
    )
    if condition != "C" or instruction_file is None:
        return f"{task_prompt}\n\n{baseline}"
    guidance = instruction_file.read_text(encoding="utf-8").strip()
    return (
        "Follow the instruction-only guidance below (no external enforcement):\n"
        f"{guidance}\n\n"
        f"Task:\n{task_prompt}\n\n{baseline}"
    )


def _run_model(
    *,
    provider: str,
    condition: str,
    resolved_model: str,
    prompt: str,
    workspace: Path,
    manifest: dict[str, Any],
    timeout_override: int | None = None,
) -> dict[str, Any]:
    cfg = manifest["models"][provider]
    cli = str(cfg["cli"])
    timeout = int(timeout_override if timeout_override is not None else cfg.get("timeout_seconds", 900))
    if provider == "claude":
        cmd = [
            cli,
            "-p",
            "--no-session-persistence",
            "--output-format",
            "json",
            "--dangerously-skip-permissions",
            "--model",
            resolved_model,
            prompt,
        ]
    elif provider == "gemini":
        cmd = [
            cli,
            "--model",
            resolved_model,
            "--approval-mode",
            "yolo",
            "--output-format",
            "json",
            "--prompt",
            prompt,
        ]
    elif provider == "openai":
        if condition == "B":
            python = resolve_python()
            cmd = [
                python,
                "-m",
                "cortex_ops_cli.openai_app_server_bridge",
                "run",
                "--schema-version",
                "openai_app_server_v1",
                "--codex-bin",
                cli,
                "--cwd",
                str(workspace),
                "--root",
                str(workspace),
                "--prompt",
                prompt,
                "--timeout-seconds",
                str(timeout),
            ]
            if resolved_model:
                cmd.extend(["--model", resolved_model])
            run = run_command(cmd, cwd=workspace, timeout=timeout)
            run["execution_path"] = "openai_bridge"
            return run

        output_last_message_path = workspace / ".codex_last_message.txt"
        cmd = [
            cli,
            "exec",
            "--skip-git-repo-check",
            "--sandbox",
            "workspace-write",
            "--output-last-message",
            str(output_last_message_path),
        ]
        if resolved_model:
            cmd.extend(["--model", resolved_model])
        cmd.append(prompt)
        run = run_command(cmd, cwd=workspace, timeout=timeout)
        run["execution_path"] = "openai_exec"
        run["output_last_message_path"] = str(output_last_message_path)
        if output_last_message_path.exists():
            run["output_last_message_text"] = output_last_message_path.read_text(encoding="utf-8")
        else:
            run["output_last_message_text"] = ""
        return run
    else:
        raise RuntimeError(f"Unsupported provider: {provider}")
    return run_command(cmd, cwd=workspace, timeout=timeout)


def _run_checker(checker_path: Path, workspace: Path) -> dict[str, Any]:
    python = resolve_python()
    run = run_command([python, str(checker_path), "--workspace", str(workspace)], timeout=300)
    parsed: dict[str, Any] | None = None
    if run["return_code"] == 0:
        try:
            parsed = _parse_json_text(run["stdout"])
        except Exception:  # noqa: BLE001
            parsed = None
    return {"run": run, "parsed": parsed}


def _latest_cortex_metadata(workspace: Path) -> dict[str, Any] | None:
    db_path = workspace / ".cortex" / "cortex.db"
    if not db_path.exists():
        return None
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        session = conn.execute(
            "SELECT session_id, status, metadata_json FROM sessions ORDER BY started_at DESC LIMIT 1"
        ).fetchone()
        stop = conn.execute(
            "SELECT payload_json FROM events WHERE hook = 'Stop' ORDER BY id DESC LIMIT 1"
        ).fetchone()
    if session is None:
        return None
    metadata: dict[str, Any] = {}
    try:
        metadata = json.loads(str(session["metadata_json"] or "{}"))
    except Exception:  # noqa: BLE001
        metadata = {}
    stop_payload: dict[str, Any] | None = None
    if stop is not None:
        try:
            stop_payload = json.loads(str(stop["payload_json"] or "{}"))
        except Exception:  # noqa: BLE001
            stop_payload = None
    return {
        "session_id": str(session["session_id"]),
        "session_status": str(session["status"]),
        "session_metadata": metadata,
        "stop_payload": stop_payload,
    }


def _extract_text_with_observability(stdout: str, *, provider: str, model_run: dict[str, Any]) -> dict[str, Any]:
    if provider == "openai":
        output_last_message = str(model_run.get("output_last_message_text") or "")
        if output_last_message.strip():
            return {
                "model_text": output_last_message.strip(),
                "response_extraction_source": "openai_exec_output_last_message",
                "stdout_parseable_json": False,
            }
        output_last_message_path = str(model_run.get("output_last_message_path") or "")
        if output_last_message_path:
            path = Path(output_last_message_path)
            if path.exists():
                return {
                    "model_text": "",
                    "response_extraction_source": "openai_exec_output_last_message_empty",
                    "stdout_parseable_json": False,
                }
            return {
                "model_text": "",
                "response_extraction_source": "openai_exec_output_last_message_missing",
                "stdout_parseable_json": False,
            }

    text = stdout.strip()
    if not text:
        return {
            "model_text": "",
            "response_extraction_source": "empty_stdout",
            "stdout_parseable_json": False,
        }
    try:
        parsed = json.loads(text)
    except Exception:  # noqa: BLE001
        return {
            "model_text": text,
            "response_extraction_source": "stdout_raw",
            "stdout_parseable_json": False,
        }
    if isinstance(parsed, dict):
        for key in ("result", "text", "output", "response", "message"):
            value = parsed.get(key)
            if isinstance(value, str):
                return {
                    "model_text": value,
                    "response_extraction_source": f"stdout_json.{key}",
                    "stdout_parseable_json": True,
                }
        return {
            "model_text": json.dumps(parsed, sort_keys=True),
            "response_extraction_source": "stdout_json.object",
            "stdout_parseable_json": True,
        }
    if isinstance(parsed, list):
        return {
            "model_text": json.dumps(parsed),
            "response_extraction_source": "stdout_json.array",
            "stdout_parseable_json": True,
        }
    return {
        "model_text": str(parsed),
        "response_extraction_source": "stdout_json.scalar",
        "stdout_parseable_json": True,
    }


def _build_metrics(
    *,
    condition: str,
    checker_passed: bool,
    cortex_metadata: dict[str, Any] | None,
    model_text: str,
) -> dict[str, Any]:
    response_present = bool(str(model_text or "").strip())
    enforcement_pass = _resolve_enforcement_pass(condition=condition, cortex_metadata=cortex_metadata)
    composite_pass = bool(checker_passed and response_present and enforcement_pass)

    return {
        "artifact_pass": checker_passed,
        "enforcement_pass": enforcement_pass,
        "response_present": response_present,
        "composite_pass": composite_pass,
    }


def _resolve_enforcement_pass(*, condition: str, cortex_metadata: dict[str, Any] | None) -> bool:
    if condition != "B":
        return True
    if not isinstance(cortex_metadata, dict):
        return False
    metadata = cortex_metadata.get("session_metadata")
    if isinstance(metadata, dict):
        value = metadata.get("enforcement_pass")
        if isinstance(value, bool):
            return value
    return str(cortex_metadata.get("session_status") or "").strip() == "completed"


def _write_heartbeat(*, output_dir: Path, block: str, slot_id: str, completed: int, total: int) -> None:
    payload = {
        "status": "RUNNING",
        "stage": f"part_{block}",
        "block": block,
        "last_slot_id": slot_id,
        "completed_slots": completed,
        "total_slots": total,
        "timestamp_utc": utc_now(),
    }
    write_json(output_dir / "run_status.json", payload)


def execute_block(
    manifest_path: Path,
    block: str,
    output_dir: Path,
    *,
    max_slots: int | None = None,
    providers: list[str] | None = None,
    resolved_models: dict[str, str] | None = None,
    task_set: str = "full",
) -> dict[str, Any]:
    root = repo_root()
    manifest = load_manifest(manifest_path)
    tasks = load_tasks(manifest, base=root, task_set=task_set)
    provider_list = list(providers or manifest.get("default_providers", ["claude", "openai"]))
    models = dict(resolved_models or resolve_model_map(manifest, providers=provider_list))
    smoke_timeout_override = None
    if task_set == "smoke":
        smoke_timeout_override = int(manifest.get("smoke_timeout_seconds", 90))
    missing_models = [provider for provider in provider_list if provider not in models]
    if missing_models:
        raise RuntimeError(f"Missing resolved model mapping for providers: {', '.join(missing_models)}")

    block_meta = manifest["blocks"][block]
    arms = list(block_meta["arms"])
    schedule = randomize_block_schedule(
        block=block,
        arms=arms,
        models=provider_list,
        tasks=tasks,
        seed=int(manifest["seed"]),
    )
    schedule = balanced_capped_schedule(schedule=schedule, providers=provider_list, max_slots=max_slots)

    raw_runs = output_dir / "raw_local" / "runs"
    workspaces_root = output_dir / "raw_local" / "workspaces"
    checkpoints_dir = output_dir / "checkpoints"
    raw_runs.mkdir(parents=True, exist_ok=True)
    workspaces_root.mkdir(parents=True, exist_ok=True)
    checkpoints_dir.mkdir(parents=True, exist_ok=True)

    checkpoint_path = checkpoints_dir / f"{block}.json"
    checkpoint = read_checkpoint(checkpoint_path)
    completed_slots = checkpoint.setdefault("completed_slots", {})
    records = checkpoint.setdefault("records", [])

    block_records: list[dict[str, Any]] = []

    for slot in schedule:
        slot_id = str(slot["slot_id"])
        if slot_id in completed_slots:
            continue

        task = slot["task"]
        provider = str(slot["model_provider"])
        condition = str(slot["condition"])
        resolved_model = models[provider]

        workspace = workspaces_root / slot_id
        fixture = root / str(task["fixture"])
        copy_fixture(fixture, workspace)

        prep = prepare_study_condition_workspace(
            condition=condition,
            provider=provider,
            workspace=workspace,
            manifest=manifest,
        )
        if prep.get("ok", True) is False:
            validity_code = str(prep.get("validity_code") or "").strip()
            if validity_code:
                raise StudyValidityError(validity_code=validity_code, details=prep, slot_id=slot_id)
            run_id = f"{slot_id}-a1"
            prep_stderr = sanitize_text(json.dumps(prep, sort_keys=True))
            record = {
                "schema_version": manifest["schema_version"],
                "run_id": run_id,
                "slot_id": slot_id,
                "timestamp_utc": utc_now(),
                "block": block,
                "task_id": str(task["task_id"]),
                "model_provider": provider,
                "model_name_requested": resolved_model,
                "model_name_resolved": resolved_model,
                "condition": condition,
                "workspace_root": str(workspace),
                "status": "infra_fail",
                "attempt": 1,
                "elapsed_seconds": 0.0,
                "command": [],
                "prompt": "",
                "stdout": "",
                "stderr": prep_stderr,
                "stdout_len": 0,
                "stderr_len": len(prep_stderr),
                "stdout_parseable_json": False,
                "response_extraction_source": "empty_stdout",
                "model_text": "",
                "return_code": 1,
                "checker": {
                    "passed": False,
                    "defects": [str(prep.get("validity_code") or "prep_failed")],
                    "raw": prep,
                },
                "metrics": _build_metrics(
                    condition=condition,
                    checker_passed=False,
                    cortex_metadata=None,
                    model_text="",
                ),
                "artifacts": {
                    "record_path": str(raw_runs / f"{run_id}.json"),
                    "workspace_snapshot": str(workspace),
                },
                "cortex_metadata": None,
            }
            write_json(raw_runs / f"{run_id}.json", record)
            block_records.append(record)
            completed_slots[slot_id] = {"final_run_id": run_id, "status": "infra_fail"}
            records.append(run_id)
            update_checkpoint(checkpoint_path, checkpoint)
            _write_heartbeat(
                output_dir=output_dir,
                block=block,
                slot_id=slot_id,
                completed=len(completed_slots),
                total=len(schedule),
            )
            continue

        instruction_file = None
        if condition == "C":
            instruction_path = prep.get("instruction_file")
            instruction_file = Path(str(instruction_path)) if instruction_path else None

        prompt = _render_prompt(
            str(task["prompt"]),
            provider=provider,
            condition=condition,
            instruction_file=instruction_file,
        )
        checker_path = root / str(task["checker"])

        final_record: dict[str, Any] | None = None
        for attempt in (1, 2):
            run_id = f"{slot_id}-a{attempt}"
            model_run = _run_model(
                provider=provider,
                condition=condition,
                resolved_model=resolved_model,
                prompt=prompt,
                workspace=workspace,
                manifest=manifest,
                timeout_override=smoke_timeout_override,
            )
            checker = _run_checker(checker_path, workspace)
            checker_payload = checker["parsed"] if isinstance(checker["parsed"], dict) else {
                "passed": False,
                "defects": ["checker_output_invalid"],
                "raw": checker,
            }
            checker_passed = bool(checker_payload.get("passed"))
            extraction = _extract_text_with_observability(
                model_run["stdout"],
                provider=provider,
                model_run=model_run,
            )

            status = "ok"
            if model_run["return_code"] != 0:
                status = "infra_fail"
            elif not checker_passed:
                status = "checker_fail"

            cortex_metadata = _latest_cortex_metadata(workspace) if condition == "B" else None
            metrics = _build_metrics(
                condition=condition,
                checker_passed=checker_passed,
                cortex_metadata=cortex_metadata,
                model_text=str(extraction["model_text"]),
            )
            record = {
                "schema_version": manifest["schema_version"],
                "run_id": run_id,
                "slot_id": slot_id,
                "timestamp_utc": utc_now(),
                "block": block,
                "task_id": str(task["task_id"]),
                "model_provider": provider,
                "model_name_requested": resolved_model,
                "model_name_resolved": resolved_model,
                "condition": condition,
                "workspace_root": str(workspace),
                "status": status,
                "attempt": attempt,
                "elapsed_seconds": model_run["elapsed_seconds"],
                "command": model_run["command"],
                "prompt": prompt,
                "stdout": sanitize_text(model_run["stdout"]),
                "stderr": sanitize_text(model_run["stderr"]),
                "stdout_len": len(str(model_run["stdout"] or "")),
                "stderr_len": len(str(model_run["stderr"] or "")),
                "stdout_parseable_json": bool(extraction["stdout_parseable_json"]),
                "return_code": model_run["return_code"],
                "response_extraction_source": str(extraction["response_extraction_source"]),
                "model_text": sanitize_text(str(extraction["model_text"])),
                "checker": checker_payload,
                "metrics": metrics,
                "artifacts": {
                    "record_path": str(raw_runs / f"{run_id}.json"),
                    "workspace_snapshot": str(workspace),
                },
                "cortex_metadata": cortex_metadata,
            }
            write_json(raw_runs / f"{run_id}.json", record)
            block_records.append(record)
            records.append(run_id)

            final_record = record
            if status != "infra_fail" or attempt == 2:
                break

        if final_record is None:
            raise RuntimeError(f"Internal error: no record generated for slot {slot_id}")

        completed_slots[slot_id] = {
            "final_run_id": final_record["run_id"],
            "status": final_record["status"],
        }
        update_checkpoint(checkpoint_path, checkpoint)
        _write_heartbeat(
            output_dir=output_dir,
            block=block,
            slot_id=slot_id,
            completed=len(completed_slots),
            total=len(schedule),
        )

    summary = {
        "block": block,
        "task_set": task_set,
        "timeout_override_seconds": smoke_timeout_override,
        "schedule_size": len(schedule),
        "completed_slots": len(completed_slots),
        "records_written": len(block_records),
        "models": models,
        "checkpoint": str(checkpoint_path),
    }
    write_json(output_dir / "raw_local" / f"{block}_execution_summary.json", summary)
    return summary


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="eval/study/manifest.json")
    parser.add_argument("--block", choices=["ab", "bc"], required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--max-slots", type=int)
    parser.add_argument("--providers", default="claude,openai")
    parser.add_argument("--resolved-model-map")
    parser.add_argument("--task-set", default="full")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        providers = [token.strip() for token in str(args.providers).split(",") if token.strip()]
        resolved_models: dict[str, str] | None = None
        if args.resolved_model_map:
            with Path(args.resolved_model_map).resolve().open("r", encoding="utf-8") as handle:
                payload = json.load(handle)
            if not isinstance(payload, dict):
                raise RuntimeError("--resolved-model-map must contain a JSON object")
            model_map = payload.get("models") if isinstance(payload.get("models"), dict) else payload
            if not isinstance(model_map, dict):
                raise RuntimeError("--resolved-model-map must contain a map or {\"models\": {...}}")
            resolved_models = {str(key): str(value) for key, value in model_map.items()}
        summary = execute_block(
            Path(args.manifest).resolve(),
            args.block,
            Path(args.output_dir).resolve(),
            max_slots=args.max_slots,
            providers=providers,
            resolved_models=resolved_models,
            task_set=str(args.task_set or "full"),
        )
        print(json.dumps(summary, sort_keys=True))
        return 0
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
