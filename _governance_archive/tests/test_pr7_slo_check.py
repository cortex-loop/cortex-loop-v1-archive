from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "pr7_slo_check.py"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _write_parity_packet(root: Path, *, date_text: str, median: str, p95: str) -> None:
    _write(
        root / "docs/evidence/parity/parity-exit-report.md",
        "\n".join(
            [
                "# Repo-Map Parity Exit Report",
                f"Date: `{date_text}`",
                f"- Median runtime: `{median}`",
                f"- p95 runtime: `{p95}`",
            ]
        )
        + "\n",
    )


def _write_mock_gh(tmp_path: Path) -> None:
    mock = tmp_path / "gh"
    mock.write_text(
        """#!/usr/bin/env python3
import os
import sys
from pathlib import Path

count_path = os.environ.get("MOCK_GH_COUNT_PATH")
if count_path:
    path = Path(count_path)
    current = int(path.read_text(encoding="utf-8")) if path.exists() else 0
    current += 1
    path.write_text(str(current), encoding="utf-8")
    fail_until = int(os.environ.get("MOCK_GH_FAIL_UNTIL", "0"))
    if current <= fail_until:
        print("temporary gh failure", file=sys.stderr)
        raise SystemExit(1)

args = sys.argv[1:]
if args[:2] == ["run", "list"]:
    print(os.environ["MOCK_GH_RUN_LIST"])
    raise SystemExit(0)
if args[:2] == ["issue", "list"]:
    print(os.environ["MOCK_GH_ISSUE_LIST"])
    raise SystemExit(0)
if args[:1] == ["api"]:
    print(os.environ["MOCK_GH_ADVISORIES"])
    raise SystemExit(0)
if args[:2] == ["pr", "list"]:
    print(os.environ["MOCK_GH_PR_LIST"])
    raise SystemExit(0)
print(f"unexpected gh args: {args}", file=sys.stderr)
raise SystemExit(2)
""",
        encoding="utf-8",
    )
    mock.chmod(0o755)


def _run(
    args: list[str], *, cwd: Path, env: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    effective_env = os.environ.copy()
    if env:
        effective_env.update(env)
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        check=False,
        cwd=str(cwd),
        env=effective_env,
    )


def _base_snapshot() -> dict[str, Any]:
    return {
        "policy_id": "PR7-SLO-SNAPSHOT-V1",
        "reliability": {
            "ci_run_count": 20,
            "ci_success_count": 20,
            "ci_pass_rate_pct": 100.0,
            "latest_ci_conclusion": "success",
            "window_coverage_days": 30,
        },
        "performance": {
            "repomap_median_ms": 1000.0,
            "repomap_p95_ms": 2000.0,
            "parity_packet_age_days": 1,
        },
        "onboarding": {
            "bootstrap_verified": False,
            "external_merged_pr_count": 0,
        },
        "security_process": {
            "open_issue_count": 0,
            "stale_issue_count": 0,
            "stale_issue_basis": "updated_at_business_days_gt_5",
            "open_advisory_count": 0,
            "stale_advisory_count": 0,
            "stale_advisory_basis": "created_at_hours_gt_48",
        },
    }


def _deep_update(base: dict[str, Any], patch: dict[str, Any]) -> dict[str, Any]:
    for key, value in patch.items():
        if (
            key in base
            and isinstance(base[key], dict)
            and isinstance(value, dict)
        ):
            _deep_update(base[key], value)
        else:
            base[key] = value
    return base


def _write_snapshot(path: Path, patch: dict[str, Any] | None = None) -> None:
    payload = copy.deepcopy(_base_snapshot())
    if patch:
        _deep_update(payload, patch)
    path.write_text(json.dumps(payload), encoding="utf-8")


def _write_packet_states(path: Path, **states: str) -> None:
    body = [
        "Status: PASS",
        "Policy-ID: PR7-SLO-PROGRAM-V1",
        "PR7-SLO-STATE-V1",
        *[f"PR7-SLO-State: {key}={value}" for key, value in states.items()],
    ]
    path.write_text("\n".join(body) + "\n", encoding="utf-8")


def test_snapshot_parse_aggregates_ci_and_counts(tmp_path: Path) -> None:
    repo_root = tmp_path / "repo"
    repo_root.mkdir(parents=True)
    _write_mock_gh(tmp_path)

    now = datetime.now(timezone.utc)
    run_rows = [
        {
            "status": "completed",
            "conclusion": "success",
            "createdAt": (now - timedelta(days=1)).isoformat().replace("+00:00", "Z"),
        },
        {
            "status": "completed",
            "conclusion": "failure",
            "createdAt": (now - timedelta(days=2)).isoformat().replace("+00:00", "Z"),
        },
        {
            "status": "completed",
            "conclusion": "success",
            "createdAt": (now - timedelta(days=3)).isoformat().replace("+00:00", "Z"),
        },
    ]
    issue_rows = [
        {
            "number": 1,
            "createdAt": (now - timedelta(days=10)).isoformat().replace("+00:00", "Z"),
            "updatedAt": (now - timedelta(days=1)).isoformat().replace("+00:00", "Z"),
        },
        {
            "number": 2,
            "createdAt": (now - timedelta(days=2)).isoformat().replace("+00:00", "Z"),
            "updatedAt": (now - timedelta(days=12)).isoformat().replace("+00:00", "Z"),
        },
    ]
    advisory_rows = [
        {"state": "published", "created_at": (now - timedelta(days=3)).isoformat().replace("+00:00", "Z")}
    ]
    pr_rows = [
        {"author": {"login": "example-owner"}},
        {"author": {"login": "external-dev"}},
        {"author": {"login": "github-actions[bot]"}},
    ]

    _write_parity_packet(
        repo_root,
        date_text=(now.date() - timedelta(days=1)).isoformat(),
        median="900ms",
        p95="2.5s",
    )
    out_path = tmp_path / "snapshot.json"
    env = {
        "PATH": f"{tmp_path}:{os.environ.get('PATH', '')}",
        "MOCK_GH_RUN_LIST": json.dumps(run_rows),
        "MOCK_GH_ISSUE_LIST": json.dumps(issue_rows),
        "MOCK_GH_ADVISORIES": json.dumps(advisory_rows),
        "MOCK_GH_PR_LIST": json.dumps(pr_rows),
    }

    result = _run(
        [
            "snapshot",
            "--repo",
            "example-org/cortex-loop",
            "--out",
            str(out_path),
            "--window-days",
            "365",
            "--root",
            str(repo_root),
        ],
        cwd=repo_root,
        env=env,
    )
    assert result.returncode == 0
    snapshot = json.loads(out_path.read_text(encoding="utf-8"))
    assert snapshot["policy_id"] == "PR7-SLO-SNAPSHOT-V1"
    assert snapshot["reliability"]["ci_run_count"] == 3
    assert snapshot["reliability"]["ci_success_count"] == 2
    assert snapshot["reliability"]["ci_pass_rate_pct"] == 66.67
    assert snapshot["reliability"]["window_coverage_days"] == 3
    assert snapshot["security_process"]["open_issue_count"] == 2
    assert snapshot["security_process"]["stale_issue_count"] == 1
    assert snapshot["security_process"]["stale_issue_basis"] == "updated_at_business_days_gt_5"
    assert snapshot["security_process"]["stale_advisory_count"] == 1
    assert snapshot["security_process"]["stale_advisory_basis"] == "created_at_hours_gt_48"
    assert snapshot["performance"]["repomap_median_ms"] == 900.0
    assert snapshot["performance"]["repomap_p95_ms"] == 2500.0
    assert snapshot["onboarding"]["external_merged_pr_count"] == 1


def _run_retrying_snapshot(tmp_path: Path, fail_until: int) -> subprocess.CompletedProcess[str]:
    repo_root = tmp_path / "repo"
    repo_root.mkdir(parents=True)
    _write_mock_gh(tmp_path)
    count_path = tmp_path / "gh-count.txt"

    now = datetime.now(timezone.utc)
    _write_parity_packet(repo_root, date_text=now.date().isoformat(), median="400ms", p95="900ms")
    out_path = tmp_path / "snapshot.json"
    env = {
        "PATH": f"{tmp_path}:{os.environ.get('PATH', '')}",
        "MOCK_GH_COUNT_PATH": str(count_path),
        "MOCK_GH_FAIL_UNTIL": str(fail_until),
        "MOCK_GH_RUN_LIST": json.dumps(
            [{"status": "completed", "conclusion": "success", "createdAt": now.isoformat().replace("+00:00", "Z")}]
        ),
        "MOCK_GH_ISSUE_LIST": "[]",
        "MOCK_GH_ADVISORIES": "[]",
        "MOCK_GH_PR_LIST": "[]",
    }
    result = _run(["snapshot", "--out", str(out_path), "--root", str(repo_root)], cwd=repo_root, env=env)
    return result


def test_snapshot_retries_transient_gh_failures(tmp_path: Path) -> None:
    result = _run_retrying_snapshot(tmp_path, fail_until=1)
    assert result.returncode == 0


def test_snapshot_fails_deterministically_after_retry_budget(tmp_path: Path) -> None:
    result = _run_retrying_snapshot(tmp_path, fail_until=9)
    assert result.returncode == 1
    assert "failed after 3 attempt(s): temporary gh failure" in result.stdout


def test_load_snapshot_rejects_policy_id_mismatch(tmp_path: Path) -> None:
    import importlib

    bad = tmp_path / "bad.json"
    bad.write_text('{"policy_id":"WRONG"}', encoding="utf-8")
    sys.path.insert(0, str(SCRIPT.parent))
    with pytest.raises(RuntimeError, match="snapshot policy_id mismatch"):
        mod = importlib.import_module("pr7_slo_check")
        mod.load_snapshot(bad)
    sys.path.pop(0)


@pytest.mark.parametrize(
    ("required_key", "patch"),
    [
        (
            "reliability",
            {
                "reliability": {
                    "ci_success_count": 15,
                    "ci_pass_rate_pct": 75.0,
                }
            },
        ),
        (
            "performance",
            {
                "performance": {
                    "repomap_median_ms": 2100.0,
                    "repomap_p95_ms": 5100.0,
                    "parity_packet_age_days": 30,
                }
            },
        ),
        (
            "security_process",
            {
                "security_process": {
                    "open_issue_count": 2,
                    "stale_issue_count": 1,
                    "open_advisory_count": 1,
                    "stale_advisory_count": 1,
                }
            },
        ),
        (
            "onboarding_external_pr",
            {"onboarding": {"external_merged_pr_count": 0}},
        ),
    ],
)
def test_evaluate_required_key_failure(tmp_path: Path, required_key: str, patch: dict[str, Any]) -> None:
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(snapshot_path, patch)
    result = _run(
        ["evaluate", "--snapshot", str(snapshot_path), "--require", required_key, "--json"],
        cwd=tmp_path,
    )
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["results"][required_key]["status"] == "fail"


def test_evaluate_required_from_packet_derives_required_keys(tmp_path: Path) -> None:
    snapshot_path = tmp_path / "snapshot.json"
    packet_path = tmp_path / "packet.md"
    _write_snapshot(snapshot_path, {"reliability": {"latest_ci_conclusion": "failure", "ci_pass_rate_pct": 75.0}})
    _write_packet_states(
        packet_path,
        reliability="pass",
        performance="pass",
        onboarding_bootstrap="open",
        onboarding_external_pr="open",
        security_process="pass",
        observability="pass",
    )
    result = _run(
        ["evaluate", "--snapshot", str(snapshot_path), "--required-from-packet", str(packet_path), "--json"],
        cwd=tmp_path,
    )
    payload = json.loads(result.stdout)
    assert result.returncode == 1
    assert payload["required_keys"] == ["reliability", "performance", "security_process"]
    assert payload["failing_required"] == ["reliability"]


def test_evaluate_reliability_fails_with_insufficient_completed_runs(tmp_path: Path) -> None:
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(
        snapshot_path,
        {
            "reliability": {
                "ci_run_count": 10,
                "ci_success_count": 10,
                "ci_pass_rate_pct": 100.0,
                "latest_ci_conclusion": "success",
                "window_coverage_days": 30,
            }
        },
    )
    result = _run(
        ["evaluate", "--snapshot", str(snapshot_path), "--require", "reliability", "--json"],
        cwd=tmp_path,
    )
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["results"]["reliability"]["status"] == "fail"
    assert "ci_completed_runs=10 (min=20)" in payload["results"]["reliability"]["reason"]


def test_evaluate_reliability_fails_with_insufficient_window_coverage(tmp_path: Path) -> None:
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(
        snapshot_path,
        {
            "reliability": {
                "ci_run_count": 20,
                "ci_success_count": 20,
                "ci_pass_rate_pct": 100.0,
                "latest_ci_conclusion": "success",
                "window_coverage_days": 7,
            }
        },
    )
    result = _run(
        ["evaluate", "--snapshot", str(snapshot_path), "--require", "reliability", "--json"],
        cwd=tmp_path,
    )
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["results"]["reliability"]["status"] == "fail"
    assert "window_coverage_days=7 (min=14)" in payload["results"]["reliability"]["reason"]


def test_evaluate_reliability_passes_when_all_hard_floors_are_met(tmp_path: Path) -> None:
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(
        snapshot_path,
        {
            "reliability": {
                "ci_run_count": 20,
                "ci_success_count": 20,
                "ci_pass_rate_pct": 100.0,
                "latest_ci_conclusion": "success",
                "window_coverage_days": 14,
            }
        },
    )
    result = _run(
        ["evaluate", "--snapshot", str(snapshot_path), "--require", "reliability", "--json"],
        cwd=tmp_path,
    )
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["results"]["reliability"]["status"] == "pass"


@pytest.mark.parametrize(
    ("packet_text", "error_snippet"),
    [
        ("PR7-SLO-State: reliability=pass\n", "PR7-SLO-STATE-V1 token must appear exactly once"),
        (
            "PR7-SLO-STATE-V1\nPR7-SLO-State: reliability=pass\nPR7-SLO-State: reliability=open\n",
            "duplicate state key: reliability",
        ),
        ("PR7-SLO-STATE-V1\nPR7-SLO-State: reliability_ci=pass\n", "unknown state key: reliability_ci"),
        ("PR7-SLO-STATE-V1\nPR7-SLO-State: reliability=done\n", "invalid state value for reliability: done"),
    ],
)
def test_evaluate_required_from_packet_rejects_malformed_packet(
    tmp_path: Path, packet_text: str, error_snippet: str
) -> None:
    snapshot_path = tmp_path / "snapshot.json"
    packet_path = tmp_path / "packet.md"
    _write_snapshot(snapshot_path)
    packet_path.write_text(packet_text, encoding="utf-8")
    result = _run(
        ["evaluate", "--snapshot", str(snapshot_path), "--required-from-packet", str(packet_path), "--json"],
        cwd=tmp_path,
    )
    assert result.returncode == 1
    assert error_snippet in result.stdout
