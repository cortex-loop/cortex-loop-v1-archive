from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parent))

from common import read_checkpoint, read_json, write_csv, write_json  # noqa: E402


def _load_final_records(output_dir: Path, block: str) -> list[dict[str, Any]]:
    checkpoint = read_checkpoint(output_dir / "checkpoints" / f"{block}.json")
    final_ids = [str(item["final_run_id"]) for item in checkpoint.get("completed_slots", {}).values()]
    records: list[dict[str, Any]] = []
    for run_id in sorted(set(final_ids)):
        record_path = output_dir / "raw_local" / "runs" / f"{run_id}.json"
        if record_path.exists():
            records.append(read_json(record_path))
    return records


def _rate(values: list[bool]) -> float:
    if not values:
        return 0.0
    return round(sum(1 for value in values if value) / len(values), 4)


def score_block(output_dir: Path, block: str) -> dict[str, Any]:
    records = _load_final_records(output_dir, block)

    run_rows: list[dict[str, Any]] = []
    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        metrics = record.get("metrics", {})
        row = {
            "run_id": record.get("run_id"),
            "slot_id": record.get("slot_id"),
            "block": record.get("block"),
            "task_id": record.get("task_id"),
            "model_provider": record.get("model_provider"),
            "model_name_resolved": record.get("model_name_resolved"),
            "condition": record.get("condition"),
            "status": record.get("status"),
            "artifact_pass": bool(metrics.get("artifact_pass")),
            "enforcement_pass": bool(metrics.get("enforcement_pass")),
            "response_present": bool(metrics.get("response_present")),
            "composite_pass": bool(metrics.get("composite_pass")),
            "response_extraction_source": record.get("response_extraction_source"),
            "stdout_len": record.get("stdout_len"),
            "stderr_len": record.get("stderr_len"),
            "stdout_parseable_json": record.get("stdout_parseable_json"),
            "return_code": record.get("return_code"),
            "checker_passed": bool(record.get("checker", {}).get("passed")),
        }
        run_rows.append(row)
        grouped[(str(record.get("condition")), str(record.get("model_provider")))].append(record)

    summary_rows: list[dict[str, Any]] = []
    quality_flags: list[str] = []

    for (condition, provider), rows in sorted(grouped.items()):
        artifact = [bool(item.get("metrics", {}).get("artifact_pass")) for item in rows]
        enforcement = [bool(item.get("metrics", {}).get("enforcement_pass")) for item in rows]
        response_present = [bool(item.get("metrics", {}).get("response_present")) for item in rows]
        composite = [bool(item.get("metrics", {}).get("composite_pass")) for item in rows]
        infra_fail = [item.get("status") == "infra_fail" for item in rows]
        checker_fail = [item.get("status") == "checker_fail" for item in rows]

        summary = {
            "block": block,
            "condition": condition,
            "model_provider": provider,
            "runs": len(rows),
            "artifact_pass_rate": _rate(artifact),
            "enforcement_pass_rate": _rate(enforcement),
            "response_present_rate": _rate(response_present),
            "composite_pass_rate": _rate(composite),
            "infra_fail_rate": _rate(infra_fail),
            "checker_fail_rate": _rate(checker_fail),
        }
        summary_rows.append(summary)

        if summary["infra_fail_rate"] > 0.2:
            quality_flags.append(
                f"high_infra_fail_rate:{block}:{condition}:{provider}:{summary['infra_fail_rate']}"
            )
        if summary["response_present_rate"] < 0.8:
            quality_flags.append(
                f"low_response_present_rate:{block}:{condition}:{provider}:{summary['response_present_rate']}"
            )

    run_csv_name = f"{block}_run_level.csv"
    summary_csv_name = f"{block}_summary.csv"
    flags_name = f"{block}_quality_flags.json"

    write_csv(
        output_dir / "reports" / run_csv_name,
        run_rows,
        [
            "run_id",
            "slot_id",
            "block",
            "task_id",
            "model_provider",
            "model_name_resolved",
            "condition",
            "status",
            "artifact_pass",
            "enforcement_pass",
            "response_present",
            "composite_pass",
            "response_extraction_source",
            "stdout_len",
            "stderr_len",
            "stdout_parseable_json",
            "return_code",
            "checker_passed",
        ],
    )
    write_csv(
        output_dir / "reports" / summary_csv_name,
        summary_rows,
        [
            "block",
            "condition",
            "model_provider",
            "runs",
            "artifact_pass_rate",
            "enforcement_pass_rate",
            "response_present_rate",
            "composite_pass_rate",
            "infra_fail_rate",
            "checker_fail_rate",
        ],
    )
    write_json(output_dir / "reports" / flags_name, {"flags": quality_flags})

    return {
        "block": block,
        "runs": len(run_rows),
        "summary_rows": len(summary_rows),
        "quality_flags": quality_flags,
        "artifacts": {
            "run_level": str(output_dir / "reports" / run_csv_name),
            "summary": str(output_dir / "reports" / summary_csv_name),
            "flags": str(output_dir / "reports" / flags_name),
        },
    }


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--block", choices=["ab", "bc"], required=True)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    summary = score_block(Path(args.output_dir).resolve(), args.block)
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
