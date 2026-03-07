#!/usr/bin/env python3
"""Mechanical cross-document status consistency checker."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pr7_slo_check
import todos_contract_check
import truth_check
from status_contract import REQUIRED_STATUS_DOCS, STATUS_CLAIM_RULES, evaluate_status_claims, read_required_docs


def run_checks(root: Path) -> list[str]:
    cache, errors = read_required_docs(root, REQUIRED_STATUS_DOCS)
    errors.extend(evaluate_status_claims(cache, STATUS_CLAIM_RULES))
    return errors


def _resolve_path(root: Path, value: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    return root / path


def _run_pr7_closeout(root: Path, args: argparse.Namespace) -> list[str]:
    errors: list[str] = []
    if not args.required_from_packet:
        return ["closeout:pr7: --required-from-packet is required when --closeout-profile is set"]

    packet_path = _resolve_path(root, args.required_from_packet).resolve()
    try:
        required_keys = pr7_slo_check.required_keys_from_packet(packet_path)
    except pr7_slo_check.SloError as exc:
        return [f"closeout:pr7: {exc}"]

    try:
        if args.snapshot_file:
            snapshot_path = _resolve_path(root, args.snapshot_file).resolve()
            snapshot = pr7_slo_check.load_snapshot(snapshot_path)
        else:
            snapshot = pr7_slo_check.build_snapshot(
                repo=args.repo,
                window_days=args.window_days,
                root=root,
            )
            if args.snapshot_out:
                out_path = _resolve_path(root, args.snapshot_out).resolve()
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_text(
                    json.dumps(snapshot, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8",
                )
        evaluation = pr7_slo_check.evaluate_snapshot(
            snapshot,
            min_ci_pass_rate=pr7_slo_check.DEFAULT_MIN_CI_PASS_RATE,
            min_ci_completed_runs=pr7_slo_check.DEFAULT_MIN_CI_COMPLETED_RUNS,
            min_ci_window_coverage_days=pr7_slo_check.DEFAULT_MIN_CI_WINDOW_COVERAGE_DAYS,
            max_repomap_median_ms=pr7_slo_check.DEFAULT_MAX_REPOMAP_MEDIAN_MS,
            max_repomap_p95_ms=pr7_slo_check.DEFAULT_MAX_REPOMAP_P95_MS,
            max_parity_packet_age_days=pr7_slo_check.DEFAULT_MAX_PARITY_PACKET_AGE_DAYS,
            required=required_keys,
        )
    except pr7_slo_check.SloError as exc:
        return [f"closeout:pr7: {exc}"]

    if evaluation["overall"] == "fail":
        failing_required = evaluation.get("failing_required", [])
        failing_label = ",".join(failing_required) if failing_required else "unknown"
        errors.append(f"closeout:pr7: required SLO key(s) failing: {failing_label}")
        results = evaluation.get("results", {})
        if isinstance(results, dict):
            for key in failing_required:
                result = results.get(key)
                if not isinstance(result, dict):
                    continue
                reason = result.get("reason")
                if isinstance(reason, str):
                    errors.append(f"closeout:pr7:{key}: {reason}")
    return errors


def run_closeout_profile(root: Path, args: argparse.Namespace) -> list[str]:
    errors: list[str] = []
    errors.extend(f"closeout:status:{error}" for error in run_checks(root))
    errors.extend(f"closeout:truth:{error}" for error in truth_check.run_checks(root))
    errors.extend(f"closeout:todos:{error}" for error in todos_contract_check.run_checks(root))
    errors.extend(_run_pr7_closeout(root, args))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cross-document status consistency checker")
    parser.add_argument("--root", default=".", help="repository root (default: current directory)")
    parser.add_argument("--closeout-profile", choices=("pr7",))
    parser.add_argument("--required-from-packet")
    parser.add_argument("--snapshot-file")
    parser.add_argument("--repo", default="example-org/cortex-loop")
    parser.add_argument("--window-days", type=int, default=30)
    parser.add_argument("--snapshot-out")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if args.closeout_profile == "pr7":
        errors = run_closeout_profile(root, args)
    else:
        errors = run_checks(root)

    if errors:
        print("status consistency check failed")
        for error in errors:
            print(f"- {error}")
        return 1
    print("status consistency check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
