from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    root_scripts = Path(__file__).resolve().parents[2] / "scripts"
    local_scripts = Path(__file__).resolve().parent
    sys.path.append(str(root_scripts))
    sys.path.append(str(local_scripts))

from analyze_mini_openai_ab import analyze_mini_openai_ab  # noqa: E402
from build_blind_packet import build_blind_packet  # noqa: E402
from common import load_manifest, repo_root, resolve_python, run_command, write_json  # noqa: E402
from preflight_certify import run_preflight  # noqa: E402
from run_block import StudyValidityError, execute_block  # noqa: E402
from score_block import score_block  # noqa: E402

MIN_CODEX_VERSION = (0, 110, 0)
MIN_CODEX_VERSION_LABEL = "0.110.0"


def _parse_semver_tuple(text: str) -> tuple[int, int, int] | None:
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", str(text))
    if not match:
        return None
    return (int(match.group(1)), int(match.group(2)), int(match.group(3)))


def _codex_baseline(codex_bin: str) -> dict[str, Any]:
    resolved = shutil.which(codex_bin)
    result: dict[str, Any] = {
        "codex_bin": codex_bin,
        "codex_bin_on_path": resolved is not None,
        "codex_version_parsed": False,
        "codex_version": "",
        "codex_version_meets_minimum": False,
        "minimum_version_label": MIN_CODEX_VERSION_LABEL,
        "minimum_version": list(MIN_CODEX_VERSION),
    }
    if resolved is None:
        return result

    try:
        run = subprocess.run(
            [codex_bin, "--version"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except Exception as exc:  # noqa: BLE001
        result["version_error"] = str(exc)
        return result

    version_text = f"{run.stdout}\n{run.stderr}".strip()
    result["version_raw"] = version_text
    version_tuple = _parse_semver_tuple(version_text)
    if version_tuple is None:
        return result

    result["codex_version_parsed"] = True
    result["codex_version_tuple"] = list(version_tuple)
    result["codex_version"] = f"{version_tuple[0]}.{version_tuple[1]}.{version_tuple[2]}"
    result["codex_version_meets_minimum"] = version_tuple >= MIN_CODEX_VERSION
    return result


def _probe_model_availability(*, manifest: dict[str, Any], model_name: str) -> dict[str, Any]:
    python = resolve_python()
    model_cfg = manifest.get("models", {}).get("openai", {}) if isinstance(manifest.get("models"), dict) else {}
    codex_bin = str(model_cfg.get("cli") or "codex")
    timeout_seconds = min(60, int(model_cfg.get("timeout_seconds", 180)))
    cmd = [
        python,
        "-m",
        "cortex_ops_cli.openai_app_server_bridge",
        "probe-model",
        "--schema-version",
        "openai_app_server_v1",
        "--codex-bin",
        codex_bin,
        "--cwd",
        str(repo_root()),
        "--timeout-seconds",
        str(timeout_seconds),
        "--model",
        model_name,
    ]
    run = run_command(cmd, cwd=repo_root(), timeout=timeout_seconds + 5)
    available = False
    payload: dict[str, Any] = {}
    if run["return_code"] in {0, 2}:
        try:
            parsed = json.loads(str(run.get("stdout") or "").strip())
            if isinstance(parsed, dict):
                payload = parsed
                available = bool(parsed.get("available"))
        except Exception:  # noqa: BLE001
            payload = {}
            available = False

    return {
        "command": cmd,
        "run": run,
        "payload": payload,
        "available": available,
    }


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="eval/study/mini_openai_ab/manifest.json")
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--model")
    parser.add_argument("--with-blind-packet", action="store_true")
    parser.add_argument("--fail-on-incomplete", action="store_true")
    return parser.parse_args(argv)


def run(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    manifest_path = Path(args.manifest).resolve()
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "raw_local").mkdir(parents=True, exist_ok=True)
    (output_dir / "reports").mkdir(parents=True, exist_ok=True)

    try:
        manifest = load_manifest(manifest_path)
        runtime_manifest = dict(manifest)
        seed = int(args.seed if args.seed is not None else runtime_manifest.get("seed", 20260305))
        runtime_manifest["seed"] = seed

        runtime_manifest_path = output_dir / "raw_local" / "manifest_runtime.json"
        write_json(runtime_manifest_path, runtime_manifest)

        model_cfg = runtime_manifest.get("models", {}).get("openai", {})
        codex_bin = str(model_cfg.get("cli") or "codex")

        codex_baseline = _codex_baseline(codex_bin)
        codex_baseline_path = output_dir / "raw_local" / "codex_baseline.json"
        write_json(codex_baseline_path, codex_baseline)

        if not codex_baseline.get("codex_bin_on_path"):
            raise RuntimeError(f"Missing dependency: '{codex_bin}' is not on PATH")

        resolved_models: dict[str, str] | None = None
        if args.model:
            model_name = str(args.model).strip()
            if not model_name:
                raise RuntimeError("--model was provided but empty after trimming")
            probe = _probe_model_availability(manifest=runtime_manifest, model_name=model_name)
            write_json(output_dir / "raw_local" / "model_override_probe.json", probe)
            if not probe["available"]:
                raise RuntimeError(f"Requested model unavailable: {model_name}")
            resolved_models = {"openai": model_name}

        preflight = run_preflight(
            runtime_manifest_path,
            output_dir / "raw_local" / "preflight",
            providers=["openai"],
        )
        if not preflight.get("ok"):
            raise RuntimeError(f"Preflight failed: {preflight.get('failures', [])}")

        ab_exec = execute_block(
            runtime_manifest_path,
            "ab",
            output_dir,
            providers=["openai"],
            resolved_models=resolved_models,
            task_set="mini_openai_ab",
        )
        ab_score = score_block(output_dir, "ab")

        blind_report: dict[str, Any] | None = None
        if args.with_blind_packet:
            blind_report = build_blind_packet(output_dir, sample_size=12, min_tokens=20, seed=seed)

        model_resolved = str(ab_exec.get("models", {}).get("openai") or (args.model or ""))
        result = analyze_mini_openai_ab(
            output_dir=output_dir,
            preflight_report=preflight,
            codex_baseline=codex_baseline,
            seed=seed,
            model_resolved=model_resolved,
        )

        run_summary = {
            "status": "DONE",
            "run_dir": str(output_dir),
            "seed": seed,
            "manifest": str(runtime_manifest_path),
            "ab": {
                "exec": ab_exec,
                "score": ab_score,
            },
            "blind": blind_report,
            "mini_result": {
                "verdict": result["verdict"],
                "failed_gates": result["failed_gates"],
            },
        }
        write_json(output_dir / "reports" / "mini_run_summary.json", run_summary)

        print(json.dumps({
            "status": "DONE",
            "verdict": result["verdict"],
            "failed_gates": result["failed_gates"],
            "output_dir": str(output_dir),
        }, sort_keys=True))

        if args.fail_on_incomplete and result["verdict"] == "INCOMPLETE":
            return 1
        return 0

    except StudyValidityError as exc:
        payload = {
            "status": "FAILED_VALIDITY",
            "error": str(exc),
            "validity_code": exc.validity_code,
            "slot_id": exc.slot_id,
            "details": exc.details,
        }
        write_json(output_dir / "reports" / "mini_run_error.json", payload)
        print(json.dumps(payload, sort_keys=True), file=sys.stderr)
        return 2
    except Exception as exc:  # noqa: BLE001
        payload = {
            "status": "FAILED",
            "error": str(exc),
        }
        write_json(output_dir / "reports" / "mini_run_error.json", payload)
        print(json.dumps(payload, sort_keys=True), file=sys.stderr)
        return 2


def main(argv: list[str] | None = None) -> int:
    return run(argv)


if __name__ == "__main__":
    raise SystemExit(main())
