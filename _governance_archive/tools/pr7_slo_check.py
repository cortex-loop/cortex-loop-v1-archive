#!/usr/bin/env python3
"""Deterministic PR-7 SLO snapshot and evaluation tooling."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from pr7_slo_state import parse_pr7_state_block

SNAPSHOT_POLICY_ID = "PR7-SLO-SNAPSHOT-V1"
EVALUATION_POLICY_ID = "PR7-SLO-EVALUATION-V1"
DEFAULT_MIN_CI_PASS_RATE = 95.0
DEFAULT_MIN_CI_COMPLETED_RUNS = 20
DEFAULT_MIN_CI_WINDOW_COVERAGE_DAYS = 14
DEFAULT_MAX_REPOMAP_MEDIAN_MS = 2000.0
DEFAULT_MAX_REPOMAP_P95_MS = 5000.0
DEFAULT_MAX_PARITY_PACKET_AGE_DAYS = 14
PARITY_PACKET_REL = "docs/evidence/parity/parity-exit-report.md"
ONBOARDING_BOOTSTRAP_PACKET_REL = "docs/evidence/public-ready/pr7-onboarding-bootstrap.md"
STALE_ISSUE_BASIS = "updated_at_business_days_gt_5"
STALE_ADVISORY_BASIS = "created_at_hours_gt_48"
VALID_SLO_KEYS = (
    "reliability",
    "performance",
    "onboarding_bootstrap",
    "onboarding_external_pr",
    "security_process",
)
GH_MAX_ATTEMPTS = 3
GH_BACKOFF_SECONDS = (0.25, 0.75)

DATE_RE = re.compile(r"^Date:\s*`(?P<value>\d{4}-\d{2}-\d{2})`\s*$", flags=re.MULTILINE)
MEDIAN_RE = re.compile(r"^-\s*Median runtime:\s*`(?P<value>[^`]+)`", flags=re.MULTILINE)
P95_RE = re.compile(r"^-\s*p95 runtime:\s*`(?P<value>[^`]+)`", flags=re.MULTILINE)
DURATION_RE = re.compile(r"^(?P<num>\d+(?:\.\d+)?)\s*(?P<unit>ms|s)$", flags=re.IGNORECASE)
BOOTSTRAP_STATUS_RE = re.compile(r"^Status:\s*PASS\s*$", flags=re.MULTILINE)
BOOTSTRAP_MINUTES_RE = re.compile(
    r"^Onboarding-Minutes:\s*(?P<value>\d+(?:\.\d+)?)\s*$", flags=re.MULTILINE
)


class SloError(RuntimeError):
    """Raised when snapshot/evaluation inputs are invalid or unavailable."""


def _is_non_retryable_gh_error(message: str) -> bool:
    text = message.lower()
    return any(
        token in text
        for token in (
            "gh auth login",
            "not logged into any github hosts",
            "authentication failed",
            "http 401",
            "http 403",
        )
    )


def _run_gh_json(args: list[str]) -> Any:
    cmd = ["gh", *args]
    last_error = "gh command failed"
    attempts_used = 0
    for attempt in range(1, GH_MAX_ATTEMPTS + 1):
        attempts_used = attempt
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if result.returncode == 0:
            try:
                return json.loads(result.stdout)
            except json.JSONDecodeError:
                last_error = "gh returned invalid JSON"
        else:
            stderr = result.stderr.strip()
            last_error = stderr or f"gh command failed (exit={result.returncode})"
            if _is_non_retryable_gh_error(last_error):
                break
        if attempt < GH_MAX_ATTEMPTS:
            backoff_index = min(attempt - 1, len(GH_BACKOFF_SECONDS) - 1)
            time.sleep(GH_BACKOFF_SECONDS[backoff_index])
    raise SloError(f"gh {' '.join(args)} failed after {attempts_used} attempt(s): {last_error}")


def _parse_iso8601(value: str) -> datetime:
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError as exc:
        raise SloError(f"invalid ISO-8601 timestamp: {value}") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _business_days_elapsed(start: datetime, end: datetime) -> int:
    start_day = start.date()
    end_day = end.date()
    if end_day <= start_day:
        return 0
    days = 0
    cursor = start_day
    while cursor < end_day:
        if cursor.weekday() < 5:
            days += 1
        cursor += timedelta(days=1)
    return days


def _pick_timestamp(payload: dict[str, Any], *keys: str) -> datetime | None:
    for key in keys:
        value = payload.get(key)
        if isinstance(value, str):
            return _parse_iso8601(value)
    return None


def _collect_reliability(repo: str, window_days: int, now: datetime) -> dict[str, Any]:
    runs = _run_gh_json(
        [
            "run",
            "list",
            "--repo",
            repo,
            "--workflow",
            "CI",
            "--branch",
            "main",
            "--limit",
            "500",
            "--json",
            "conclusion,createdAt,status",
        ]
    )
    if not isinstance(runs, list):
        raise SloError("gh run list payload must be a list")

    window_start = now - timedelta(days=window_days)
    completed: list[dict[str, Any]] = []
    for run in runs:
        if not isinstance(run, dict):
            continue
        if run.get("status") != "completed":
            continue
        created_at = run.get("createdAt")
        if not isinstance(created_at, str):
            continue
        created_dt = _parse_iso8601(created_at)
        if created_dt < window_start:
            continue
        completed.append(run)

    completed.sort(
        key=lambda item: _parse_iso8601(str(item.get("createdAt", "1970-01-01T00:00:00Z"))),
        reverse=True,
    )
    ci_run_count = len(completed)
    ci_success_count = sum(1 for run in completed if run.get("conclusion") == "success")
    ci_pass_rate_pct = round((ci_success_count / ci_run_count) * 100.0, 2) if ci_run_count else 0.0
    latest_ci_conclusion = str(completed[0].get("conclusion")) if completed else "none"
    window_coverage_days = 0
    if completed:
        newest = _parse_iso8601(str(completed[0].get("createdAt")))
        oldest = _parse_iso8601(str(completed[-1].get("createdAt")))
        window_coverage_days = max((newest.date() - oldest.date()).days + 1, 1)

    return {
        "ci_run_count": ci_run_count,
        "ci_success_count": ci_success_count,
        "ci_pass_rate_pct": ci_pass_rate_pct,
        "latest_ci_conclusion": latest_ci_conclusion,
        "window_coverage_days": window_coverage_days,
    }


def _collect_security_process(repo: str, now: datetime) -> dict[str, Any]:
    issues = _run_gh_json(
        [
            "issue",
            "list",
            "--repo",
            repo,
            "--state",
            "open",
            "--limit",
            "500",
            "--json",
            "number,createdAt,updatedAt",
        ]
    )
    if not isinstance(issues, list):
        raise SloError("gh issue list payload must be a list")

    stale_issue_count = 0
    for issue in issues:
        if not isinstance(issue, dict):
            continue
        # Treat issue staleness as "no recent activity", not "old ticket age".
        activity_dt = _pick_timestamp(issue, "updatedAt", "createdAt")
        if activity_dt is None:
            continue
        if _business_days_elapsed(activity_dt, now) > 5:
            stale_issue_count += 1

    advisories = _run_gh_json(["api", f"repos/{repo}/security-advisories"])
    if not isinstance(advisories, list):
        raise SloError("security advisories payload must be a list")

    open_advisories: list[dict[str, Any]] = []
    for advisory in advisories:
        if not isinstance(advisory, dict):
            continue
        state = str(advisory.get("state", "")).strip().lower()
        if state in {"closed", "withdrawn", "resolved"}:
            continue
        open_advisories.append(advisory)

    stale_advisory_count = 0
    for advisory in open_advisories:
        created_at = advisory.get("created_at")
        if not isinstance(created_at, str):
            continue
        created_dt = _parse_iso8601(created_at)
        if (now - created_dt) > timedelta(hours=48):
            stale_advisory_count += 1

    return {
        "open_issue_count": len(issues),
        "stale_issue_count": stale_issue_count,
        "stale_issue_basis": STALE_ISSUE_BASIS,
        "open_advisory_count": len(open_advisories),
        "stale_advisory_count": stale_advisory_count,
        "stale_advisory_basis": STALE_ADVISORY_BASIS,
    }


def _duration_to_ms(value: str) -> float:
    match = DURATION_RE.fullmatch(value.strip())
    if match is None:
        raise SloError(f"unsupported duration format: {value}")
    number = float(match.group("num"))
    unit = match.group("unit").lower()
    if unit == "ms":
        return number
    return number * 1000.0


def _collect_performance(root: Path, now: datetime) -> dict[str, Any]:
    parity_packet = (root / PARITY_PACKET_REL).resolve()
    try:
        text = parity_packet.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise SloError(f"missing parity packet: {PARITY_PACKET_REL}") from exc

    date_match = DATE_RE.search(text)
    median_match = MEDIAN_RE.search(text)
    p95_match = P95_RE.search(text)
    if date_match is None:
        raise SloError("parity packet missing date line")
    if median_match is None:
        raise SloError("parity packet missing median runtime line")
    if p95_match is None:
        raise SloError("parity packet missing p95 runtime line")

    packet_date = date.fromisoformat(date_match.group("value"))
    packet_age_days = (now.date() - packet_date).days
    if packet_age_days < 0:
        packet_age_days = 0

    return {
        "parity_packet": PARITY_PACKET_REL,
        "parity_packet_date": packet_date.isoformat(),
        "parity_packet_age_days": packet_age_days,
        "repomap_median_ms": round(_duration_to_ms(median_match.group("value")), 3),
        "repomap_p95_ms": round(_duration_to_ms(p95_match.group("value")), 3),
    }


def _collect_onboarding(repo: str, root: Path) -> dict[str, Any]:
    pulls = _run_gh_json(
        [
            "pr",
            "list",
            "--repo",
            repo,
            "--state",
            "merged",
            "--limit",
            "500",
            "--json",
            "author",
        ]
    )
    if not isinstance(pulls, list):
        raise SloError("gh pr list payload must be a list")

    owner = repo.split("/", maxsplit=1)[0].lower()
    external_merged_pr_count = 0
    for pull in pulls:
        if not isinstance(pull, dict):
            continue
        author = pull.get("author")
        if not isinstance(author, dict):
            continue
        login = str(author.get("login", "")).strip().lower()
        if not login:
            continue
        if login == owner or login.endswith("[bot]"):
            continue
        external_merged_pr_count += 1

    bootstrap_path = root / ONBOARDING_BOOTSTRAP_PACKET_REL
    bootstrap_verified = False
    onboarding_minutes: float | None = None
    if bootstrap_path.exists():
        text = bootstrap_path.read_text(encoding="utf-8")
        status_ok = BOOTSTRAP_STATUS_RE.search(text) is not None
        minutes_match = BOOTSTRAP_MINUTES_RE.search(text)
        if minutes_match is not None:
            onboarding_minutes = float(minutes_match.group("value"))
        if status_ok and onboarding_minutes is not None and onboarding_minutes <= 10.0:
            bootstrap_verified = True

    result: dict[str, Any] = {
        "external_merged_pr_count": external_merged_pr_count,
        "bootstrap_verified": bootstrap_verified,
        "bootstrap_source": ONBOARDING_BOOTSTRAP_PACKET_REL,
    }
    if onboarding_minutes is not None:
        result["onboarding_minutes"] = onboarding_minutes
    return result


def build_snapshot(repo: str, window_days: int, root: Path, now: datetime | None = None) -> dict[str, Any]:
    current = now or datetime.now(timezone.utc)
    current = current.astimezone(timezone.utc)
    return {
        "policy_id": SNAPSHOT_POLICY_ID,
        "generated_at_utc": current.isoformat().replace("+00:00", "Z"),
        "repo": repo,
        "window_days": window_days,
        "reliability": _collect_reliability(repo=repo, window_days=window_days, now=current),
        "security_process": _collect_security_process(repo=repo, now=current),
        "performance": _collect_performance(root=root, now=current),
        "onboarding": _collect_onboarding(repo=repo, root=root),
    }


def load_snapshot(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SloError(f"snapshot file missing: {path}") from exc
    except json.JSONDecodeError as exc:
        raise SloError(f"snapshot file is not valid JSON: {path}") from exc
    if not isinstance(payload, dict):
        raise SloError("snapshot payload must be a JSON object")
    if payload.get("policy_id") != SNAPSHOT_POLICY_ID:
        raise SloError(
            f"snapshot policy_id mismatch: expected {SNAPSHOT_POLICY_ID}, got {payload.get('policy_id')!r}"
        )
    return payload


def _as_float(container: dict[str, Any], key: str) -> float:
    value = container.get(key)
    if isinstance(value, (int, float)):
        return float(value)
    raise SloError(f"snapshot missing numeric field: {key}")


def _as_int(container: dict[str, Any], key: str) -> int:
    value = container.get(key)
    if isinstance(value, bool):
        raise SloError(f"snapshot field {key} must be int, not bool")
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    raise SloError(f"snapshot missing integer field: {key}")


def _as_str(container: dict[str, Any], key: str) -> str:
    value = container.get(key)
    if isinstance(value, str):
        return value
    raise SloError(f"snapshot missing string field: {key}")


def required_keys_from_packet(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise SloError(f"required-from-packet file missing: {path}") from exc

    try:
        states = parse_pr7_state_block(text, source_label=str(path))
    except ValueError as exc:
        raise SloError(str(exc)) from exc
    return [key for key in VALID_SLO_KEYS if states[key] == "pass"]


def evaluate_snapshot(
    snapshot: dict[str, Any],
    *,
    min_ci_pass_rate: float,
    min_ci_completed_runs: int,
    min_ci_window_coverage_days: int,
    max_repomap_median_ms: float,
    max_repomap_p95_ms: float,
    max_parity_packet_age_days: int,
    required: list[str],
) -> dict[str, Any]:
    if required:
        unknown = sorted({name for name in required if name not in VALID_SLO_KEYS})
        if unknown:
            raise SloError(f"unknown required SLO key(s): {', '.join(unknown)}")

    reliability_raw = snapshot.get("reliability")
    performance_raw = snapshot.get("performance")
    onboarding_raw = snapshot.get("onboarding")
    security_raw = snapshot.get("security_process")
    for label, payload in (
        ("reliability", reliability_raw),
        ("performance", performance_raw),
        ("onboarding", onboarding_raw),
        ("security_process", security_raw),
    ):
        if not isinstance(payload, dict):
            raise SloError(f"snapshot missing object section: {label}")

    ci_run_count = _as_int(reliability_raw, "ci_run_count")
    ci_success_count = _as_int(reliability_raw, "ci_success_count")
    ci_pass_rate_pct = _as_float(reliability_raw, "ci_pass_rate_pct")
    latest_ci_conclusion = _as_str(reliability_raw, "latest_ci_conclusion")
    window_coverage_days = _as_int(reliability_raw, "window_coverage_days")

    reliability_ok = (
        ci_run_count >= min_ci_completed_runs
        and ci_pass_rate_pct >= min_ci_pass_rate
        and latest_ci_conclusion == "success"
        and window_coverage_days >= min_ci_window_coverage_days
    )
    reliability_reason = (
        f"ci_pass_rate_pct={ci_pass_rate_pct:.2f} (threshold={min_ci_pass_rate:.2f}); "
        f"latest_ci_conclusion={latest_ci_conclusion}; "
        f"ci_completed_runs={ci_run_count} (min={min_ci_completed_runs}); "
        f"window_coverage_days={window_coverage_days} (min={min_ci_window_coverage_days}); "
        f"ci_success_count={ci_success_count}/{ci_run_count}"
    )

    repomap_median_ms = _as_float(performance_raw, "repomap_median_ms")
    repomap_p95_ms = _as_float(performance_raw, "repomap_p95_ms")
    parity_packet_age_days = _as_int(performance_raw, "parity_packet_age_days")
    performance_ok = (
        repomap_median_ms <= max_repomap_median_ms
        and repomap_p95_ms <= max_repomap_p95_ms
        and parity_packet_age_days <= max_parity_packet_age_days
    )
    performance_reason = (
        f"median_ms={repomap_median_ms:.3f} (max={max_repomap_median_ms:.3f}); "
        f"p95_ms={repomap_p95_ms:.3f} (max={max_repomap_p95_ms:.3f}); "
        f"packet_age_days={parity_packet_age_days} (max={max_parity_packet_age_days})"
    )

    bootstrap_verified = bool(onboarding_raw.get("bootstrap_verified", False))
    onboarding_minutes = onboarding_raw.get("onboarding_minutes")
    onboarding_bootstrap_ok = bootstrap_verified is True
    onboarding_bootstrap_reason = (
        f"bootstrap_verified={bootstrap_verified}; onboarding_minutes={onboarding_minutes}"
    )

    external_merged_pr_count = _as_int(onboarding_raw, "external_merged_pr_count")
    onboarding_external_pr_ok = external_merged_pr_count >= 1
    onboarding_external_pr_reason = f"external_merged_pr_count={external_merged_pr_count} (min=1)"

    stale_issue_count = _as_int(security_raw, "stale_issue_count")
    stale_advisory_count = _as_int(security_raw, "stale_advisory_count")
    open_issue_count = _as_int(security_raw, "open_issue_count")
    open_advisory_count = _as_int(security_raw, "open_advisory_count")
    security_ok = stale_issue_count == 0 and stale_advisory_count == 0
    security_reason = (
        f"stale_issue_count={stale_issue_count}; stale_advisory_count={stale_advisory_count}; "
        f"open_issue_count={open_issue_count}; open_advisory_count={open_advisory_count}"
    )

    results = {
        "reliability": {
            "status": "pass" if reliability_ok else "fail",
            "reason": reliability_reason,
            "observed": {
                "ci_run_count": ci_run_count,
                "ci_success_count": ci_success_count,
                "ci_pass_rate_pct": ci_pass_rate_pct,
                "latest_ci_conclusion": latest_ci_conclusion,
                "window_coverage_days": window_coverage_days,
            },
        },
        "performance": {
            "status": "pass" if performance_ok else "fail",
            "reason": performance_reason,
            "observed": {
                "repomap_median_ms": repomap_median_ms,
                "repomap_p95_ms": repomap_p95_ms,
                "parity_packet_age_days": parity_packet_age_days,
            },
        },
        "onboarding_bootstrap": {
            "status": "pass" if onboarding_bootstrap_ok else "fail",
            "reason": onboarding_bootstrap_reason,
            "observed": {
                "bootstrap_verified": bootstrap_verified,
                "onboarding_minutes": onboarding_minutes,
            },
        },
        "onboarding_external_pr": {
            "status": "pass" if onboarding_external_pr_ok else "fail",
            "reason": onboarding_external_pr_reason,
            "observed": {"external_merged_pr_count": external_merged_pr_count},
        },
        "security_process": {
            "status": "pass" if security_ok else "fail",
            "reason": security_reason,
            "observed": {
                "open_issue_count": open_issue_count,
                "stale_issue_count": stale_issue_count,
                "open_advisory_count": open_advisory_count,
                "stale_advisory_count": stale_advisory_count,
            },
        },
    }

    required_keys = required[:]
    failing_required = [name for name in required_keys if results[name]["status"] != "pass"]
    overall = "pass" if not failing_required else "fail"

    return {
        "policy_id": EVALUATION_POLICY_ID,
        "snapshot_policy_id": SNAPSHOT_POLICY_ID,
        "required_keys": required_keys,
        "thresholds": {
            "min_ci_pass_rate": min_ci_pass_rate,
            "min_ci_completed_runs": min_ci_completed_runs,
            "min_ci_window_coverage_days": min_ci_window_coverage_days,
            "max_repomap_median_ms": max_repomap_median_ms,
            "max_repomap_p95_ms": max_repomap_p95_ms,
            "max_parity_packet_age_days": max_parity_packet_age_days,
        },
        "results": results,
        "overall": overall,
        "failing_required": failing_required,
    }


def _cmd_snapshot(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    out_path = Path(args.out).resolve()
    snapshot = build_snapshot(repo=args.repo, window_days=args.window_days, root=root)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(snapshot, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"pr7 slo snapshot written: {out_path}")
    return 0


def _cmd_evaluate(args: argparse.Namespace) -> int:
    snapshot = load_snapshot(Path(args.snapshot).resolve())
    required = (
        required_keys_from_packet(Path(args.required_from_packet).resolve())
        if args.required_from_packet
        else (args.require or [])
    )
    evaluation = evaluate_snapshot(
        snapshot,
        min_ci_pass_rate=args.min_ci_pass_rate,
        min_ci_completed_runs=args.min_ci_completed_runs,
        min_ci_window_coverage_days=args.min_ci_window_coverage_days,
        max_repomap_median_ms=args.max_repomap_median_ms,
        max_repomap_p95_ms=args.max_repomap_p95_ms,
        max_parity_packet_age_days=args.max_parity_packet_age_days,
        required=required,
    )
    if args.json:
        print(json.dumps(evaluation, indent=2, sort_keys=True))
    else:
        print(f"overall={evaluation['overall']}")
        for name in VALID_SLO_KEYS:
            info = evaluation["results"][name]
            print(f"{name}={info['status']} :: {info['reason']}")
    return 1 if evaluation["overall"] == "fail" else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="PR-7 SLO snapshot/evaluation helper")
    subparsers = parser.add_subparsers(dest="command", required=True)

    snapshot_parser = subparsers.add_parser("snapshot", help="collect a PR-7 SLO snapshot")
    snapshot_parser.add_argument("--repo", default="example-org/cortex-loop")
    snapshot_parser.add_argument("--out", required=True)
    snapshot_parser.add_argument("--window-days", type=int, default=30)
    snapshot_parser.add_argument("--root", default=".")
    snapshot_parser.set_defaults(func=_cmd_snapshot)

    eval_parser = subparsers.add_parser("evaluate", help="evaluate a saved PR-7 SLO snapshot")
    eval_parser.add_argument("--snapshot", required=True)
    eval_parser.add_argument("--min-ci-pass-rate", type=float, default=DEFAULT_MIN_CI_PASS_RATE)
    eval_parser.add_argument("--min-ci-completed-runs", type=int, default=DEFAULT_MIN_CI_COMPLETED_RUNS)
    eval_parser.add_argument(
        "--min-ci-window-coverage-days",
        type=int,
        default=DEFAULT_MIN_CI_WINDOW_COVERAGE_DAYS,
    )
    eval_parser.add_argument("--max-repomap-median-ms", type=float, default=DEFAULT_MAX_REPOMAP_MEDIAN_MS)
    eval_parser.add_argument("--max-repomap-p95-ms", type=float, default=DEFAULT_MAX_REPOMAP_P95_MS)
    eval_parser.add_argument(
        "--max-parity-packet-age-days",
        type=int,
        default=DEFAULT_MAX_PARITY_PACKET_AGE_DAYS,
    )
    required_group = eval_parser.add_mutually_exclusive_group()
    required_group.add_argument("--require", action="append", choices=VALID_SLO_KEYS)
    required_group.add_argument("--required-from-packet")
    eval_parser.add_argument("--json", action="store_true")
    eval_parser.set_defaults(func=_cmd_evaluate)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except SloError as exc:
        payload = {
            "policy_id": EVALUATION_POLICY_ID,
            "overall": "fail",
            "error": str(exc),
        }
        if getattr(args, "json", False):
            print(json.dumps(payload, indent=2, sort_keys=True))
        else:
            print(f"pr7 slo check failed: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
