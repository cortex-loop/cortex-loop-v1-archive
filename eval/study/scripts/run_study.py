from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parent))

from analyze_all import analyze  # noqa: E402
from build_blind_packet import build_blind_packet  # noqa: E402
from common import (  # noqa: E402
    collect_privacy_issues,
    load_manifest,
    read_checkpoint,
    repo_root,
    sanitize_text,
    utc_now,
    utc_stamp,
    write_json,
)
from preflight_certify import run_preflight  # noqa: E402
from run_block import StudyValidityError, execute_block, resolve_model_map  # noqa: E402
from score_block import score_block  # noqa: E402

STATUS_FILE = "run_status.json"


def _status_path() -> Path:
    return repo_root() / "eval" / "study" / "results" / STATUS_FILE


def _pick_output_dir(manifest_path: Path, explicit: Path | None = None) -> Path:
    results_root = repo_root() / "eval" / "study" / "results"
    results_root.mkdir(parents=True, exist_ok=True)
    if explicit is not None:
        explicit.mkdir(parents=True, exist_ok=True)
        return explicit

    status_path = _status_path()
    if status_path.exists():
        status = json.loads(status_path.read_text(encoding="utf-8"))
        run_dir = status.get("run_dir")
        if status.get("status") in {"RUNNING", "FAILED"} and isinstance(run_dir, str):
            candidate = Path(run_dir)
            if candidate.exists() and candidate.is_dir():
                return candidate

    run_dir = results_root / utc_stamp()
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def _update_status(
    *,
    status: str,
    stage: str,
    run_dir: Path,
    manifest_path: Path,
    details: dict[str, Any] | None = None,
) -> None:
    payload = {
        "status": status,
        "stage": stage,
        "timestamp_utc": utc_now(),
        "run_dir": str(run_dir),
        "manifest": str(manifest_path),
        "details": details or {},
    }
    write_json(_status_path(), payload)
    write_json(run_dir / STATUS_FILE, payload)


def _parse_providers(manifest: dict[str, Any], providers_arg: str | None) -> list[str]:
    if providers_arg:
        providers = [token.strip() for token in str(providers_arg).split(",") if token.strip()]
    else:
        providers = [str(item).strip() for item in manifest.get("default_providers", ["claude", "openai"]) if str(item).strip()]
    if not providers:
        raise RuntimeError("At least one provider is required.")
    deduped: list[str] = []
    seen: set[str] = set()
    for provider in providers:
        if provider in seen:
            continue
        seen.add(provider)
        deduped.append(provider)
    model_cfg = manifest.get("models") if isinstance(manifest.get("models"), dict) else {}
    unknown = [provider for provider in deduped if provider not in model_cfg]
    if unknown:
        raise RuntimeError(f"Unknown providers in --providers: {', '.join(unknown)}")
    return deduped


def _frozen_model_map_path(run_dir: Path) -> Path:
    return run_dir / "raw_local" / "model_resolution.json"


def _load_or_create_frozen_model_map(
    *,
    run_dir: Path,
    manifest: dict[str, Any],
    providers: list[str],
) -> dict[str, str]:
    frozen_path = _frozen_model_map_path(run_dir)
    if frozen_path.exists():
        payload = json.loads(frozen_path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict) or not isinstance(payload.get("models"), dict):
            raise RuntimeError(f"Invalid frozen model map: {frozen_path}")
        recorded_providers = payload.get("providers")
        if isinstance(recorded_providers, list):
            normalized_recorded = [str(item).strip() for item in recorded_providers if str(item).strip()]
            if normalized_recorded != providers:
                raise RuntimeError(
                    "Frozen provider map mismatch: "
                    f"expected {providers}, found {normalized_recorded} in {frozen_path}"
                )
        resolved = {str(k): str(v) for k, v in payload["models"].items()}
    else:
        resolved = resolve_model_map(manifest, providers=providers)
        write_json(
            frozen_path,
            {
                "providers": providers,
                "models": resolved,
            },
        )

    missing = [provider for provider in providers if provider not in resolved]
    if missing:
        raise RuntimeError(f"Frozen model map missing providers: {', '.join(missing)}")
    return resolved


def _sanitize_bundle(run_dir: Path, manifest_path: Path) -> dict[str, Any]:
    reports = run_dir / "reports"
    bundle = run_dir / "sanitized_bundle"
    bundle.mkdir(parents=True, exist_ok=True)

    for name in (
        "ab_run_level.csv",
        "ab_summary.csv",
        "ab_quality_flags.json",
        "bc_run_level.csv",
        "bc_summary.csv",
        "bc_quality_flags.json",
        "analysis.json",
        "STUDY_EXEC_SUMMARY.md",
        "STUDY_METHODS.md",
        "STUDY_LIMITATIONS.md",
        "STUDY_NEXT_ACTIONS.md",
        "human_review_packet.md",
        "human_review_sheet.csv",
        "failure_atlas.md",
    ):
        src = reports / name
        if src.exists():
            shutil.copy2(src, bundle / name)

    write_json(bundle / "manifest_snapshot.json", load_manifest(manifest_path))

    final_records: list[dict[str, Any]] = []
    for block in ("ab", "bc"):
        checkpoint = read_checkpoint(run_dir / "checkpoints" / f"{block}.json")
        for slot in checkpoint.get("completed_slots", {}).values():
            run_id = str(slot.get("final_run_id"))
            run_path = run_dir / "raw_local" / "runs" / f"{run_id}.json"
            if not run_path.exists():
                continue
            record = json.loads(run_path.read_text(encoding="utf-8"))
            checker = record.get("checker") if isinstance(record.get("checker"), dict) else {}
            defects = checker.get("defects") if isinstance(checker.get("defects"), list) else []
            stripped = {
                "run_id": record.get("run_id"),
                "slot_id": record.get("slot_id"),
                "block": record.get("block"),
                "task_id": record.get("task_id"),
                "model_provider": record.get("model_provider"),
                "condition": record.get("condition"),
                "status": record.get("status"),
                "attempt": record.get("attempt"),
                "elapsed_seconds": record.get("elapsed_seconds"),
                "checker": {
                    "passed": bool(checker.get("passed")),
                    "defects": [sanitize_text(str(item)) for item in defects],
                },
                "metrics": record.get("metrics"),
                "model_text": sanitize_text(str(record.get("model_text") or ""))[:2000],
            }
            final_records.append(stripped)

    write_json(bundle / "final_records_sanitized.json", final_records)

    issues = collect_privacy_issues(final_records)
    issues.extend(collect_privacy_issues(load_manifest(manifest_path)))
    write_json(bundle / "privacy_scan.json", {"issues": sorted(set(issues))})

    return {
        "bundle": str(bundle),
        "privacy_issues": sorted(set(issues)),
        "record_count": len(final_records),
    }


def run(
    manifest_path: Path,
    output_dir: Path,
    *,
    max_slots_per_block: int | None = None,
    providers_arg: str | None = None,
    task_set: str = "full",
) -> dict[str, Any]:
    manifest = load_manifest(manifest_path)
    providers = _parse_providers(manifest, providers_arg)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "raw_local").mkdir(parents=True, exist_ok=True)
    (output_dir / "reports").mkdir(parents=True, exist_ok=True)

    _update_status(
        status="RUNNING",
        stage="part_a_preflight",
        run_dir=output_dir,
        manifest_path=manifest_path,
    )
    preflight = run_preflight(
        manifest_path,
        output_dir / "raw_local" / "preflight",
        providers=providers,
    )
    if not preflight["ok"]:
        _update_status(
            status="FAILED_PRECHECK",
            stage="part_a_preflight",
            run_dir=output_dir,
            manifest_path=manifest_path,
            details={"failures": preflight["failures"]},
        )
        return {
            "status": "FAILED_PRECHECK",
            "run_dir": str(output_dir),
            "preflight": preflight,
        }

    try:
        resolved_models = _load_or_create_frozen_model_map(
            run_dir=output_dir,
            manifest=manifest,
            providers=providers,
        )
    except Exception as exc:  # noqa: BLE001
        failure = f"model_resolution_failed:{exc}"
        _update_status(
            status="FAILED_PRECHECK",
            stage="part_a_preflight",
            run_dir=output_dir,
            manifest_path=manifest_path,
            details={"failures": [failure]},
        )
        return {
            "status": "FAILED_PRECHECK",
            "run_dir": str(output_dir),
            "preflight": preflight,
            "failures": [failure],
        }

    _update_status(
        status="RUNNING",
        stage="part_b_ab",
        run_dir=output_dir,
        manifest_path=manifest_path,
    )
    try:
        ab_exec = execute_block(
            manifest_path,
            "ab",
            output_dir,
            max_slots=max_slots_per_block,
            providers=providers,
            resolved_models=resolved_models,
            task_set=task_set,
        )
        ab_score = score_block(output_dir, "ab")
    except StudyValidityError as exc:
        _update_status(
            status="FAILED_VALIDITY",
            stage="part_b_ab",
            run_dir=output_dir,
            manifest_path=manifest_path,
            details={
                "validity_code": exc.validity_code,
                "slot_id": exc.slot_id,
                "details": exc.details,
            },
        )
        return {
            "status": "FAILED_VALIDITY",
            "run_dir": str(output_dir),
            "preflight": preflight,
            "validity": {
                "validity_code": exc.validity_code,
                "slot_id": exc.slot_id,
                "details": exc.details,
            },
        }

    _update_status(
        status="RUNNING",
        stage="part_c_bc",
        run_dir=output_dir,
        manifest_path=manifest_path,
    )
    try:
        bc_exec = execute_block(
            manifest_path,
            "bc",
            output_dir,
            max_slots=max_slots_per_block,
            providers=providers,
            resolved_models=resolved_models,
            task_set=task_set,
        )
        bc_score = score_block(output_dir, "bc")
    except StudyValidityError as exc:
        _update_status(
            status="FAILED_VALIDITY",
            stage="part_c_bc",
            run_dir=output_dir,
            manifest_path=manifest_path,
            details={
                "validity_code": exc.validity_code,
                "slot_id": exc.slot_id,
                "details": exc.details,
            },
        )
        return {
            "status": "FAILED_VALIDITY",
            "run_dir": str(output_dir),
            "preflight": preflight,
            "validity": {
                "validity_code": exc.validity_code,
                "slot_id": exc.slot_id,
                "details": exc.details,
            },
        }

    _update_status(
        status="RUNNING",
        stage="part_d_analysis",
        run_dir=output_dir,
        manifest_path=manifest_path,
    )
    blind = build_blind_packet(output_dir, sample_size=12)
    analysis = analyze(
        output_dir,
        manifest_path,
        providers=providers,
        provider_capabilities=preflight.get("provider_capabilities"),
    )
    sanitized = _sanitize_bundle(output_dir, manifest_path)

    warnings: list[str] = []
    if ab_score["quality_flags"] or bc_score["quality_flags"]:
        warnings.append("quality_flags_present")
    if sanitized["privacy_issues"]:
        warnings.append("privacy_issues_detected")

    final_status = "DONE_WITH_WARNINGS" if warnings else "DONE"
    payload = {
        "status": final_status,
        "run_dir": str(output_dir),
        "preflight_ok": True,
        "providers": providers,
        "task_set": task_set,
        "resolved_models": resolved_models,
        "ab": {"exec": ab_exec, "score": ab_score},
        "bc": {"exec": bc_exec, "score": bc_score},
        "blind": blind,
        "analysis": {"records": analysis["records"]},
        "sanitized": sanitized,
        "warnings": warnings,
    }
    write_json(output_dir / "reports" / "study_result.json", payload)
    _update_status(
        status=final_status,
        stage="complete",
        run_dir=output_dir,
        manifest_path=manifest_path,
        details={"warnings": warnings},
    )
    return payload


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="eval/study/manifest.json")
    parser.add_argument("--output-dir")
    parser.add_argument("--max-slots-per-block", type=int)
    parser.add_argument("--providers", default="claude,openai")
    parser.add_argument("--task-set", default="full")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    manifest_path = Path(args.manifest).resolve()
    output_dir = _pick_output_dir(
        manifest_path,
        Path(args.output_dir).resolve() if args.output_dir else None,
    )
    result = run(
        manifest_path,
        output_dir,
        max_slots_per_block=args.max_slots_per_block,
        providers_arg=args.providers,
        task_set=str(args.task_set or "full"),
    )
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] in {"DONE", "DONE_WITH_WARNINGS"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
