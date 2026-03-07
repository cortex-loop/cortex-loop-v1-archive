from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2] / "scripts"))

from common import read_checkpoint, read_json, utc_now, write_json  # noqa: E402


HARD_COVERAGE_GAPS = {
    "pre_tool_use_nonblocking_approval",
    "bridge_output_unparseable",
}
LIMITATION_GAPS = {
    "pre_tool_use_partial_surface_trusted_commands",
}
DISALLOWED_QUARANTINE_REASONS = {
    "openai_probe_failed",
    "openai_model_probe_failed",
    "openai_probe_requires_three_consecutive_passes",
    "openai_approval_blocking_unproven",
    "pre_tool_use_nonblocking_approval",
}


def _load_ab_final_records(output_dir: Path) -> list[dict[str, Any]]:
    checkpoint = read_checkpoint(output_dir / "checkpoints" / "ab.json")
    records: list[dict[str, Any]] = []
    for slot in checkpoint.get("completed_slots", {}).values():
        run_id = str(slot.get("final_run_id") or "")
        if not run_id:
            continue
        path = output_dir / "raw_local" / "runs" / f"{run_id}.json"
        if path.exists():
            records.append(read_json(path))
    return records


def _int_field(payload: dict[str, Any], key: str) -> int:
    raw = payload.get(key)
    if isinstance(raw, bool):
        return int(raw)
    if isinstance(raw, int):
        return raw
    if isinstance(raw, float):
        return int(raw)
    if isinstance(raw, str):
        text = raw.strip()
        if text.isdigit():
            return int(text)
    return 0


def _parse_bridge_stdout(raw_stdout: str) -> dict[str, Any]:
    text = str(raw_stdout or "")
    if not text.strip():
        return {
            "bridge_parse_ok": False,
            "bridge_parse_error": "empty_stdout",
            "coverage_gaps": ["bridge_output_unparseable"],
            "approval_request_count": 0,
            "command_completion_count": 0,
            "duplicate_turn_completed_count": 0,
        }

    try:
        decoded = json.loads(text)
    except Exception:  # noqa: BLE001
        return {
            "bridge_parse_ok": False,
            "bridge_parse_error": "non_json_stdout",
            "coverage_gaps": ["bridge_output_unparseable"],
            "approval_request_count": 0,
            "command_completion_count": 0,
            "duplicate_turn_completed_count": 0,
        }

    if not isinstance(decoded, dict):
        return {
            "bridge_parse_ok": False,
            "bridge_parse_error": "json_not_object",
            "coverage_gaps": ["bridge_output_unparseable"],
            "approval_request_count": 0,
            "command_completion_count": 0,
            "duplicate_turn_completed_count": 0,
        }

    gaps = decoded.get("coverage_gaps") if isinstance(decoded.get("coverage_gaps"), list) else []
    normalized_gaps = sorted({str(item).strip() for item in gaps if str(item).strip()})
    return {
        "bridge_parse_ok": True,
        "bridge_parse_error": "",
        "coverage_gaps": normalized_gaps,
        "approval_request_count": _int_field(decoded, "approval_request_count"),
        "command_completion_count": _int_field(decoded, "command_completion_count"),
        "duplicate_turn_completed_count": _int_field(decoded, "duplicate_turn_completed_count"),
    }


def _arm_counts(records: list[dict[str, Any]], condition: str) -> dict[str, int]:
    subset = [record for record in records if str(record.get("condition")) == condition]
    return {
        "final_slot_count": len(subset),
        "infra_fail_count": sum(1 for item in subset if str(item.get("status")) == "infra_fail"),
        "response_present_count": sum(
            1 for item in subset if bool(item.get("metrics", {}).get("response_present"))
        ),
        "artifact_pass_count": sum(
            1 for item in subset if bool(item.get("metrics", {}).get("artifact_pass"))
        ),
        "enforcement_pass_count": sum(
            1 for item in subset if bool(item.get("metrics", {}).get("enforcement_pass"))
        ),
        "composite_pass_count": sum(
            1 for item in subset if bool(item.get("metrics", {}).get("composite_pass"))
        ),
    }


def _to_gate_result(passed: bool, *, actual: Any, expected: Any) -> dict[str, Any]:
    return {
        "pass": bool(passed),
        "actual": actual,
        "expected": expected,
    }


def analyze_mini_openai_ab(
    *,
    output_dir: Path,
    preflight_report: dict[str, Any],
    codex_baseline: dict[str, Any],
    seed: int,
    model_resolved: str,
) -> dict[str, Any]:
    records = _load_ab_final_records(output_dir)
    arm_a = _arm_counts(records, "A")
    arm_b = _arm_counts(records, "B")

    bridge_rows: list[dict[str, Any]] = []
    gap_counter: Counter[str] = Counter()
    hard_coverage_gap_count = 0
    limitation_gaps_seen: set[str] = set()

    for record in records:
        if str(record.get("condition")) != "B":
            continue
        parsed = _parse_bridge_stdout(str(record.get("stdout") or ""))
        gaps = [str(item) for item in parsed["coverage_gaps"]]
        for gap in gaps:
            gap_counter[gap] += 1
        hard_hit = any(gap in HARD_COVERAGE_GAPS for gap in gaps)
        if hard_hit:
            hard_coverage_gap_count += 1
        for gap in gaps:
            if gap in LIMITATION_GAPS:
                limitation_gaps_seen.add(gap)

        bridge_rows.append(
            {
                "run_id": str(record.get("run_id") or ""),
                "bridge_parse_ok": bool(parsed["bridge_parse_ok"]),
                "bridge_parse_error": str(parsed["bridge_parse_error"]),
                "coverage_gaps": gaps,
                "approval_request_count": int(parsed["approval_request_count"]),
                "command_completion_count": int(parsed["command_completion_count"]),
                "duplicate_turn_completed_count": int(parsed["duplicate_turn_completed_count"]),
            }
        )

    provider_capabilities = preflight_report.get("provider_capabilities")
    openai_cap = provider_capabilities.get("openai") if isinstance(provider_capabilities, dict) else {}
    if not isinstance(openai_cap, dict):
        openai_cap = {}

    openai_promotable = bool(openai_cap.get("promotable"))
    quarantine_reason = str(openai_cap.get("quarantine_reason") or "")
    preflight_cov_gaps = [
        str(item).strip()
        for item in openai_cap.get("coverage_gaps", [])
        if str(item).strip()
    ]

    gates: dict[str, dict[str, Any]] = {}
    gates["gate_a_codex_bin_on_path"] = _to_gate_result(
        bool(codex_baseline.get("codex_bin_on_path")),
        actual=bool(codex_baseline.get("codex_bin_on_path")),
        expected=True,
    )
    gates["gate_a_codex_version_parsed"] = _to_gate_result(
        bool(codex_baseline.get("codex_version_parsed")),
        actual=bool(codex_baseline.get("codex_version_parsed")),
        expected=True,
    )
    gates["gate_a_codex_version_minimum"] = _to_gate_result(
        bool(codex_baseline.get("codex_version_meets_minimum")),
        actual=codex_baseline.get("codex_version"),
        expected=f">={codex_baseline.get('minimum_version_label', '0.110.0')}",
    )
    gates["gate_a_openai_preflight_promotable"] = _to_gate_result(
        openai_promotable,
        actual=openai_promotable,
        expected=True,
    )
    gates["gate_a_openai_quarantine_reason_allowed"] = _to_gate_result(
        quarantine_reason not in DISALLOWED_QUARANTINE_REASONS,
        actual=quarantine_reason,
        expected="not_in_disallowed_reasons",
    )

    gates["gate_b_a_final_slot_count"] = _to_gate_result(
        arm_a["final_slot_count"] == 6,
        actual=arm_a["final_slot_count"],
        expected=6,
    )
    gates["gate_b_b_final_slot_count"] = _to_gate_result(
        arm_b["final_slot_count"] == 6,
        actual=arm_b["final_slot_count"],
        expected=6,
    )
    gates["gate_b_a_infra_fail_count"] = _to_gate_result(
        arm_a["infra_fail_count"] <= 1,
        actual=arm_a["infra_fail_count"],
        expected="<=1",
    )
    gates["gate_b_b_infra_fail_count"] = _to_gate_result(
        arm_b["infra_fail_count"] <= 1,
        actual=arm_b["infra_fail_count"],
        expected="<=1",
    )
    gates["gate_b_a_response_present_count"] = _to_gate_result(
        arm_a["response_present_count"] >= 5,
        actual=arm_a["response_present_count"],
        expected=">=5",
    )
    gates["gate_b_b_response_present_count"] = _to_gate_result(
        arm_b["response_present_count"] >= 5,
        actual=arm_b["response_present_count"],
        expected=">=5",
    )

    bridge_parse_ok_count = sum(1 for row in bridge_rows if row["bridge_parse_ok"])
    bridge_parse_fail_count = sum(1 for row in bridge_rows if not row["bridge_parse_ok"])

    gates["gate_c_b_enforcement_pass_count"] = _to_gate_result(
        arm_b["enforcement_pass_count"] >= 5,
        actual=arm_b["enforcement_pass_count"],
        expected=">=5",
    )
    gates["gate_c_b_bridge_parse_ok_count"] = _to_gate_result(
        bridge_parse_ok_count == 6,
        actual=bridge_parse_ok_count,
        expected=6,
    )
    gates["gate_c_b_hard_coverage_gap_count"] = _to_gate_result(
        hard_coverage_gap_count == 0,
        actual=hard_coverage_gap_count,
        expected=0,
    )

    gates["gate_d_b_artifact_vs_a"] = _to_gate_result(
        arm_b["artifact_pass_count"] >= (arm_a["artifact_pass_count"] - 1),
        actual={
            "b_artifact_pass_count": arm_b["artifact_pass_count"],
            "a_artifact_pass_count": arm_a["artifact_pass_count"],
        },
        expected="B>=A-1",
    )

    failed_gates = sorted([gate_id for gate_id, payload in gates.items() if not payload["pass"]])
    verdict = "COMPLETE" if not failed_gates else "INCOMPLETE"

    limitations = sorted(
        {
            *[gap for gap in preflight_cov_gaps if gap in LIMITATION_GAPS],
            *limitation_gaps_seen,
        }
    )

    bridge_summary = {
        "bridge_parse_ok_count": bridge_parse_ok_count,
        "bridge_parse_fail_count": bridge_parse_fail_count,
        "hard_coverage_gap_count": hard_coverage_gap_count,
        "coverage_gap_frequency": dict(sorted(gap_counter.items())),
        "rows": bridge_rows,
    }

    result = {
        "schema_version": "openai_adapter_mini_v1",
        "timestamp_utc": utc_now(),
        "seed": seed,
        "run_dir": str(output_dir),
        "model_resolved": model_resolved,
        "verdict": verdict,
        "failed_gates": failed_gates,
        "gate_results": gates,
        "preflight_snapshot": {
            "openai_preflight_promotable": openai_promotable,
            "openai_quarantine_reason": quarantine_reason,
            "openai_coverage_gaps": preflight_cov_gaps,
            "preflight_ok": bool(preflight_report.get("ok")),
            "preflight_failures": [str(item) for item in preflight_report.get("failures", [])],
        },
        "codex_baseline": codex_baseline,
        "arm_counts": {
            "A": arm_a,
            "B": arm_b,
        },
        "bridge_summary": bridge_summary,
        "limitations": limitations,
    }

    reports_dir = output_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    write_json(reports_dir / "mini_result.json", result)

    lines = [
        "# OpenAI Adapter Mini AB Summary",
        "",
        f"Verdict: **{verdict}**",
        "",
        "## Failed Gates",
    ]
    if failed_gates:
        lines.extend([f"- {item}" for item in failed_gates])
    else:
        lines.append("- none")

    lines.extend(
        [
            "",
            "## Gate Results",
            "| Gate | Pass | Actual | Expected |",
            "| --- | --- | --- | --- |",
        ]
    )
    for gate_id in sorted(gates):
        payload = gates[gate_id]
        lines.append(
            f"| {gate_id} | {str(payload['pass']).lower()} | "
            f"{json.dumps(payload['actual'], sort_keys=True)} | {payload['expected']} |"
        )

    lines.extend(
        [
            "",
            "## Arm Counts",
            f"- A: {json.dumps(arm_a, sort_keys=True)}",
            f"- B: {json.dumps(arm_b, sort_keys=True)}",
            "",
            "## Bridge Summary",
            f"- parse_ok_count: {bridge_parse_ok_count}",
            f"- parse_fail_count: {bridge_parse_fail_count}",
            f"- hard_coverage_gap_count: {hard_coverage_gap_count}",
            f"- coverage_gap_frequency: {json.dumps(dict(sorted(gap_counter.items())), sort_keys=True)}",
            "",
            "## Limitations",
        ]
    )
    if limitations:
        lines.extend([f"- {item}" for item in limitations])
    else:
        lines.append("- none")

    (reports_dir / "OPENAI_ADAPTER_MINI_SUMMARY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return result


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--preflight-report", required=True)
    parser.add_argument("--codex-baseline", required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--model-resolved", required=True)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    result = analyze_mini_openai_ab(
        output_dir=Path(args.output_dir).resolve(),
        preflight_report=read_json(Path(args.preflight_report).resolve()),
        codex_baseline=read_json(Path(args.codex_baseline).resolve()),
        seed=int(args.seed),
        model_resolved=str(args.model_resolved),
    )
    print(json.dumps({"verdict": result["verdict"], "failed_gates": result["failed_gates"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
