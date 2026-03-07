from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from tests.status_doc_fixtures import seed_status_consistent_docs, write_doc

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "status_consistency_check.py"
REPO_ROOT = Path(__file__).resolve().parents[1]


def _run(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


def _run_closeout(
    root: Path,
    *,
    snapshot_file: Path | None = None,
    required_from_packet: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    args = [sys.executable, str(SCRIPT), "--root", str(root), "--closeout-profile", "pr7"]
    if snapshot_file is not None:
        args.extend(["--snapshot-file", str(snapshot_file)])
    if required_from_packet is not None:
        args.extend(["--required-from-packet", str(required_from_packet)])
    return subprocess.run(
        args,
        capture_output=True,
        text=True,
        check=False,
    )


def _write_snapshot(path: Path, *, reliability_pass_rate: float, latest_conclusion: str) -> None:
    payload = {
        "policy_id": "PR7-SLO-SNAPSHOT-V1",
        "reliability": {
            "ci_run_count": 20,
            "ci_success_count": 19 if reliability_pass_rate >= 95.0 else 10,
            "ci_pass_rate_pct": reliability_pass_rate,
            "latest_ci_conclusion": latest_conclusion,
            "window_coverage_days": 30,
        },
        "performance": {
            "repomap_median_ms": 486.0,
            "repomap_p95_ms": 1368.0,
            "parity_packet_age_days": 2,
        },
        "onboarding": {
            "bootstrap_verified": False,
            "external_merged_pr_count": 0,
        },
        "security_process": {
            "open_issue_count": 0,
            "stale_issue_count": 0,
            "open_advisory_count": 0,
            "stale_advisory_count": 0,
        },
    }
    path.write_text(json.dumps(payload), encoding="utf-8")


def test_status_consistency_check_passes_when_docs_are_consistent(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    result = _run(tmp_path)
    assert result.returncode == 0
    assert "status consistency check passed" in result.stdout


def test_status_consistency_check_closeout_passes_with_offline_snapshot(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(snapshot_path, reliability_pass_rate=75.0, latest_conclusion="failure")
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-slo-program-status.md"
    result = _run_closeout(
        tmp_path,
        snapshot_file=snapshot_path,
        required_from_packet=packet_path,
    )
    assert result.returncode == 0
    assert "status consistency check passed" in result.stdout


def test_status_consistency_check_closeout_requires_packet_path(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(snapshot_path, reliability_pass_rate=75.0, latest_conclusion="failure")
    result = _run_closeout(tmp_path, snapshot_file=snapshot_path)
    assert result.returncode == 1
    assert "closeout:pr7: --required-from-packet is required" in result.stdout


def test_status_consistency_check_closeout_fails_on_required_reliability(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-slo-program-status.md"
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        packet_path.read_text(encoding="utf-8").replace(
            "PR7-SLO-State: reliability=open",
            "PR7-SLO-State: reliability=pass",
        ),
    )
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(snapshot_path, reliability_pass_rate=75.0, latest_conclusion="failure")
    result = _run_closeout(
        tmp_path,
        snapshot_file=snapshot_path,
        required_from_packet=packet_path,
    )
    assert result.returncode == 1
    assert "closeout:pr7: required SLO key(s) failing: reliability" in result.stdout


def test_status_consistency_check_closeout_uses_pr7_default_thresholds(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-slo-program-status.md"
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        packet_path.read_text(encoding="utf-8").replace(
            "PR7-SLO-State: reliability=open",
            "PR7-SLO-State: reliability=pass",
        ),
    )
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(snapshot_path, reliability_pass_rate=94.0, latest_conclusion="success")
    result = _run_closeout(
        tmp_path,
        snapshot_file=snapshot_path,
        required_from_packet=packet_path,
    )
    assert result.returncode == 1
    assert "threshold=95.00" in result.stdout


def test_status_consistency_check_closeout_surfaces_truth_mismatch(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [ ] Reliability SLO:",
            "- [x] Reliability SLO:",
        ),
    )
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(snapshot_path, reliability_pass_rate=75.0, latest_conclusion="failure")
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-slo-program-status.md"
    result = _run_closeout(
        tmp_path,
        snapshot_file=snapshot_path,
        required_from_packet=packet_path,
    )
    assert result.returncode == 1
    assert "closeout:truth:pr7-slo-state-consistency: checkbox mismatch for 'Reliability SLO:'" in result.stdout


def test_status_consistency_check_closeout_surfaces_todos_contract_failure(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- `todos.md` size:",
            "- `todos.md` volume:",
        ),
    )
    snapshot_path = tmp_path / "snapshot.json"
    _write_snapshot(snapshot_path, reliability_pass_rate=75.0, latest_conclusion="failure")
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-slo-program-status.md"
    result = _run_closeout(
        tmp_path,
        snapshot_file=snapshot_path,
        required_from_packet=packet_path,
    )
    assert result.returncode == 1
    assert "closeout:todos:baseline-missing: todos.md size claim not found" in result.stdout


def test_status_consistency_check_fails_on_aider_status_drift(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "README.md",
        "| Aider graft | Working |\n| Full external pack ecosystem (`PK-*`) | Not complete |",
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "aider_workflow_parity_complete" in result.stdout


def test_status_consistency_check_fails_when_release_anchor_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/RELEASE_CHECKLIST.md",
        "\n".join(
            [
                "- [ ] `README.md` status is current.",
                "- [ ] `docs/SHARE_STATUS.md` is current.",
                "- [ ] `todos.md` status is current.",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "release_checklist_status_anchors" in result.stdout


def test_status_consistency_check_fails_when_start_here_parity_drifts(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "START_HERE.md",
        "\n".join(
            [
                "## What is not claimed yet",
                "- Aider repo-map parity is not complete.",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "start_here_parity_consistency" in result.stdout


def test_status_consistency_check_fails_when_kernel_map_authority_drifts(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/KERNEL_MAP.md",
        "\n".join(
            [
                "# Cortex Kernel Map",
                "TODO fill later",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "kernel_map_authority_consistency" in result.stdout


def test_status_consistency_check_fails_when_pr7_observability_drift_returns(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
        "\n".join(
            [
                "Status: PARTIAL",
                "Policy-ID: PR7-OBSERVABILITY-SLO-V2",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr7_observability_slo_instrumented" in result.stdout


def test_status_consistency_check_fails_when_pr7_checkbox_reopens(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [x] version drift across projects is detectable automatically",
            "- [ ] version drift across projects is detectable automatically",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr7_observability_slo_instrumented" in result.stdout


def test_status_consistency_check_fails_when_nq8b_packet_reintroduces_numeric_totals(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8b-pr7-slo-instrumentation.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: NQ8B-PR7-SLO-INSTRUMENTATION-V1",
                "Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.",
                "420 passed",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr7_observability_slo_instrumented" in result.stdout


def test_status_consistency_check_fails_when_pr7_slo_convergence_drifts(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-STATE-V1",
                "PR7-SLO-State: reliability=done",
                "PR7-SLO-State: performance=pass",
                "PR7-SLO-State: onboarding_bootstrap=open",
                "PR7-SLO-State: onboarding_external_pr=open",
                "PR7-SLO-State: security_process=pass",
                "PR7-SLO-State: observability=pass",
                "PASS_1_BUILDER",
                "PASS_3_DESTRUCTION",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr7_slo_convergence_consistency" in result.stdout


def test_status_consistency_check_fails_when_ci_pr7_packet_gate_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    ci_path = tmp_path / ".github/workflows/ci.yml"
    write_doc(
        tmp_path,
        ".github/workflows/ci.yml",
        ci_path.read_text(encoding="utf-8").replace(
            "--required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md",
            "--require performance --require security_process",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr7_slo_convergence_consistency" in result.stdout


def test_status_consistency_check_fails_when_pr7_onboarding_bootstrap_packet_missing(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-onboarding-bootstrap.md"
    packet_path.unlink()
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "missing-file: docs/evidence/public-ready/pr7-onboarding-bootstrap.md" in result.stdout


def test_status_consistency_check_fails_when_pr7_external_packet_state_token_missing(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-external-contributor-proof.md"
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-external-contributor-proof.md",
        packet_path.read_text(encoding="utf-8").replace(
            "External-PR-Proof-State: open",
            "",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr7_slo_convergence_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_claim_drifts(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: NQ8G-GOVERNANCE-CONSOLIDATION-V1",
                "dual-run cut is complete in this pass",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_has_open_child(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [x] `NQ-8g-4` queue `NQ-8h` to remove legacy duplicate CI step after parity proof.",
            "- [ ] `NQ-8g-4` queue `NQ-8h` to remove legacy duplicate CI step after parity proof.",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8h_followup_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [x] `NQ-8h` legacy-check cutover (remove duplicate legacy CI step after dual-run parity proof).",
            "",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8h_legacy_ci_step_returns(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    ci_path = tmp_path / ".github/workflows/ci.yml"
    write_doc(
        tmp_path,
        ".github/workflows/ci.yml",
        ci_path.read_text(encoding="utf-8")
        + "\n"
        + "      - run: python3 tools/pr7_slo_check.py snapshot --repo example-org/cortex-loop --out /tmp/pr7-slo-snapshot.json\n",
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8h_closeout_cutover_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8h_todo_reopens(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [x] `NQ-8h` legacy-check cutover (remove duplicate legacy CI step after dual-run parity proof).",
            "- [ ] `NQ-8h` legacy-check cutover (remove duplicate legacy CI step after dual-run parity proof).",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8h_closeout_cutover_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8h_legacy_evaluate_command_reappears_in_todos(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8")
        + "\n"
        + "- `python3 tools/pr7_slo_check.py evaluate --snapshot /tmp/pr7-slo-snapshot.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md --json`\n",
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8h_closeout_cutover_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_baseline_addendum_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/kernel-magic/nq8g-governance-consolidation.md"
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        packet_path.read_text(encoding="utf-8").replace(
            "## NQ-8gR Baseline Lock Addendum\n",
            "",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_slice_reconciliation_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/kernel-magic/nq8g-governance-consolidation.md"
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        packet_path.read_text(encoding="utf-8").replace(
            "## Commit Slice Reconciliation (NQ-8gR)\n",
            "",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_addendum_intent_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/kernel-magic/nq8g-governance-consolidation.md"
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        packet_path.read_text(encoding="utf-8").replace(
            "Addendum intent:\n",
            "",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_executed_commits_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/kernel-magic/nq8g-governance-consolidation.md"
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        packet_path.read_text(encoding="utf-8").replace(
            "Executed commits:\n",
            "",
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_addendum_intent_moved_outside_section(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/kernel-magic/nq8g-governance-consolidation.md"
    original = packet_path.read_text(encoding="utf-8")
    moved = original.replace("Addendum intent:\n", "")
    moved = moved.replace(
        "## Orchestration Path\n",
        "Addendum intent:\n## Orchestration Path\n",
    )
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        moved,
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8g_commit_hash_moved_outside_section(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/kernel-magic/nq8g-governance-consolidation.md"
    original = packet_path.read_text(encoding="utf-8")
    moved = original.replace(
        "- `71524b9` `tools(closeout): remove PR-7 threshold/parser duplication in closeout path`\n",
        "",
    )
    moved = moved.replace("`71524b9`\n", "")
    moved = moved.replace(
        "## Rollback\n",
        "`71524b9`\n## Rollback\n",
    )
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        moved,
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8g_governance_consolidation_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq3b_reintroduces_decision_heading(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md",
        "\n".join(
            [
                "Authority-Ref: NQ3-CANONICAL-KM0",
                "### Keep (load-bearing, mission-fit)",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq3_authority_single_source" in result.stdout


def test_status_consistency_check_fails_when_pr5_reintroduces_copied_metrics(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr5-critique-publication-packet.md",
        "\n".join(
            [
                "Policy-ID: PR5-LINK-FIRST-V1",
                "Policy: Linkage-only packet. Numeric metrics remain authoritative in referenced KM packets.",
                "docs/evidence/kernel-magic/km3-stop-source-robustness.md",
                "docs/evidence/kernel-magic/km4-secure-defaults.md",
                "docs/evidence/kernel-magic/km5-sqlite-envelope.md",
                "docs/evidence/kernel-magic/km6-foundation-resilience.md",
                "docs/evidence/kernel-magic/km7-graveyard-quality.md",
                "write latency: median 0.3ms",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr5_publication_link_only" in result.stdout


def test_status_consistency_check_fails_when_release_checklist_km_link_missing(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/RELEASE_CHECKLIST.md",
        "\n".join(
            [
                "- [ ] `README.md` status is current.",
                "- [ ] `docs/SHARE_STATUS.md` is current.",
                "- [ ] `todos.md` status is current.",
                "- [ ] Repo-map parity claims map to `docs/REPOMAP_PARITY_CRITERIA.md`.",
                "- [ ] `KM-1` packet linked: `docs/evidence/kernel-magic/km1-context-budget.md`.",
                "- [ ] `KM-2` packet linked: `docs/evidence/kernel-magic/km2-retry-atomicity.md`.",
                "- [ ] `KM-3` packet linked: `docs/evidence/kernel-magic/km3-stop-source-robustness.md`.",
                "- [ ] `KM-4` packet linked: `docs/evidence/kernel-magic/km4-secure-defaults.md`.",
                "- [ ] `KM-5` packet linked: `docs/evidence/kernel-magic/km5-sqlite-envelope.md`.",
                "- [ ] `KM-6` packet linked: `docs/evidence/kernel-magic/km6-foundation-resilience.md`.",
                "- [ ] `KM-7` packet linked: `docs/evidence/kernel-magic/km7-graveyard-quality.md`.",
                "- [ ] `KM-8` packet linked: `docs/evidence/kernel-magic/km8-truth-automation.md`.",
                "- [ ] If release claims kernel compression/hardening extraction, `KM-0` authority packet linked: `docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md`.",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "release_checklist_km_packet_links" in result.stdout


def test_status_consistency_check_fails_when_nq8e_s_tier_policy_token_missing(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
        "\n".join(
            [
                "Status: IN-PROGRESS",
                "Execution-State: PRE-TAG",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8e_s_tier_closeout_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq8e_anti_theatre_marker_missing(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: NQ8E-FIRST-ALPHA-EXECUTION-V1",
                "Execution-State: TAG-EXECUTED",
                "Tag: v0.1.0-alpha.1",
                "Tag-Target-Commit: 680fd1e66247d8b8789bb55432bc950fd4838975",
                "## Scope Reconciliation",
                "PASS_1_BUILDER",
                "BREATHER",
                "PASS_2_SENIOR",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq8e_s_tier_closeout_consistency" in result.stdout


def test_status_consistency_check_fails_when_km0_anchor_or_nq6_closure_drifts(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt",
        "not-a-sha\n",
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "km0_anchor_and_nq6_closure_consistency" in result.stdout


def test_status_consistency_check_fails_when_nq7_packet_reintroduces_numeric_counts(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq7-s-tier-closure.md",
        "\n".join(
            [
                "Policy-ID: NQ7-S-TIER-CLOSEOUT-V1",
                "Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.",
                "- Full `pytest`: 381 passed",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq7_evidence_nonvolatile" in result.stdout


def test_status_consistency_check_fails_when_nq7b_reconciliation_drifts(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
        "\n".join(
            [
                "Policy-ID: NQ7B-MAINLINE-CONVERGENCE-V1",
                "Policy-Reconciliation-ID: NQ7B-SCOPE-RECONCILED-V1",
                "## Scope Reconciliation (Post-Rebase Required Fixes)",
                "safety branch (`codex/safety-repo-state-2026-03-02`) is preservation-only and is not merged in this cycle",
                "381 passed",
            ]
        ),
    )
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "nq7b_reconciliation_consistency" in result.stdout


def test_status_consistency_check_passes_for_current_repo() -> None:
    result = _run(REPO_ROOT)
    assert result.returncode == 0
    assert "status consistency check passed" in result.stdout
