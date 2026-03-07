from __future__ import annotations

import re
from pathlib import Path

from tests.status_doc_fixtures import seed_status_consistent_docs, write_doc
from tools.status_contract import (
    REQUIRED_STATUS_DOCS,
    STATUS_CLAIM_RULES,
    evaluate_status_claims,
    read_required_docs,
)


def test_read_required_docs_reports_missing_files(tmp_path: Path) -> None:
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert docs["todos.md"] == ""
    assert docs["README.md"] == ""
    assert len(errors) == len(REQUIRED_STATUS_DOCS)
    assert "missing-file: todos.md" in errors


def test_evaluate_status_claims_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert claim_errors == []


def test_evaluate_status_claims_reports_drift(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(tmp_path, "README.md", "| Aider graft | Working |\n")
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert claim_errors
    assert any("aider_workflow_parity_complete" in err for err in claim_errors)


def test_evaluate_status_claims_rejects_section_mode_without_heading() -> None:
    docs = {"sample.md": "## Target\nvalue\n"}
    rules = (
        (
            "sample_section_shape_claim",
            (
                (
                    "must_match_in_section",
                    "sample.md",
                    r"value",
                ),
            ),
        ),
    )
    claim_errors = evaluate_status_claims(docs, rules)
    assert any("requires section heading" in err for err in claim_errors)


def test_evaluate_status_claims_rejects_global_mode_with_section_tuple() -> None:
    docs = {"sample.md": "## Target\nvalue\n"}
    rules = (
        (
            "sample_section_shape_claim",
            (
                (
                    "must_match",
                    "sample.md",
                    "Target",
                    r"value",
                ),
            ),
        ),
    )
    claim_errors = evaluate_status_claims(docs, rules)
    assert any("invalid section check mode" in err for err in claim_errors)


def test_start_here_parity_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("start_here_parity_consistency" in err for err in claim_errors)


def test_start_here_parity_claim_fails_when_stale_phrase_returns(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("start_here_parity_consistency" in err for err in claim_errors)


def test_kernel_map_authority_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("kernel_map_authority_consistency" in err for err in claim_errors)


def test_kernel_map_authority_claim_fails_when_inventory_header_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/KERNEL_MAP.md",
        "\n".join(
            [
                "# Cortex Kernel Map",
                "This file is the canonical runtime module map for the Cortex kernel.",
                "| `cortex/core.py` | `hard_gate` |",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("kernel_map_authority_consistency" in err for err in claim_errors)


def test_pr7_observability_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("pr7_observability_slo_instrumented" in err for err in claim_errors)


def test_pr7_observability_claim_fails_when_fleet_command_path_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(tmp_path, "docs/FLEET_OPERATIONS.md", "## Version drift detection")
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr7_observability_slo_instrumented" in err for err in claim_errors)


def test_pr7_observability_claim_fails_when_packet_is_partial(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
        "\n".join(
            [
                "Status: PARTIAL",
                "Policy-ID: PR7-OBSERVABILITY-SLO-V2",
                "python3 tools/fleet_slo_check.py --fleet-json /tmp/cortex-fleet-status.json --min-projects 2",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr7_observability_slo_instrumented" in err for err in claim_errors)


def test_pr7_observability_claim_fails_when_checkbox_is_open(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr7_observability_slo_instrumented" in err for err in claim_errors)


def test_pr7_observability_claim_fails_when_nq8b_packet_has_numeric_totals(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr7_observability_slo_instrumented" in err for err in claim_errors)


def test_pr7_slo_convergence_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("pr7_slo_convergence_consistency" in err for err in claim_errors)


def test_pr7_slo_convergence_claim_allows_future_state_progression(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-slo-program-status.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8")
        .replace("- [ ] Reliability SLO:", "- [x] Reliability SLO:")
        .replace("- [ ] Onboarding SLO:", "- [x] Onboarding SLO:"),
    )
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        packet_path.read_text(encoding="utf-8")
        .replace("PR7-SLO-State: reliability=open", "PR7-SLO-State: reliability=pass")
        .replace("PR7-SLO-State: onboarding_bootstrap=open", "PR7-SLO-State: onboarding_bootstrap=pass")
        .replace("PR7-SLO-State: onboarding_external_pr=open", "PR7-SLO-State: onboarding_external_pr=pass")
        .replace("Reliability: open", "Reliability: pass")
        .replace("Onboarding bootstrap: open", "Onboarding bootstrap: pass")
        .replace("Onboarding external PR: open", "Onboarding external PR: pass"),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("pr7_slo_convergence_consistency" in err for err in claim_errors)


def test_pr7_slo_convergence_claim_fails_when_policy_token_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        "\n".join(
            [
                "Status: PASS",
                "Reliability: open (ci_pass_rate_30d=75.00%; target>=95.00%)",
                "Onboarding external PR: open (external_merged_pr_count=0)",
                "Security/process: pass (stale_issue_count=0, stale_advisory_count=0)",
                "PASS_1_BUILDER",
                "PASS_3_DESTRUCTION",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr7_slo_convergence_consistency" in err for err in claim_errors)


def test_pr7_slo_convergence_claim_fails_when_ci_packet_check_missing(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr7_slo_convergence_consistency" in err for err in claim_errors)


def test_pr7_slo_convergence_claim_fails_when_onboarding_bootstrap_packet_missing(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    packet_path = tmp_path / "docs/evidence/public-ready/pr7-onboarding-bootstrap.md"
    packet_path.unlink()
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert "missing-file: docs/evidence/public-ready/pr7-onboarding-bootstrap.md" in errors


def test_pr7_slo_convergence_claim_fails_when_external_packet_state_token_missing(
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr7_slo_convergence_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_ci_closeout_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    ci_path = tmp_path / ".github/workflows/ci.yml"
    write_doc(
        tmp_path,
        ".github/workflows/ci.yml",
        ci_path.read_text(encoding="utf-8").replace(
            "python3 tools/status_consistency_check.py --root . --closeout-profile pr7 --repo example-org/cortex-loop --window-days 30 --snapshot-out /tmp/pr7-closeout-snapshot.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md",
            "python3 tools/status_consistency_check.py --root .",
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_open_child_exists(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_nq8h_missing(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8h_closeout_cutover_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("nq8h_closeout_cutover_consistency" in err for err in claim_errors)


def test_nq8h_closeout_cutover_claim_fails_when_legacy_ci_step_returns(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    ci_path = tmp_path / ".github/workflows/ci.yml"
    write_doc(
        tmp_path,
        ".github/workflows/ci.yml",
        ci_path.read_text(encoding="utf-8")
        + "\n"
        + "      - run: python3 tools/pr7_slo_check.py snapshot --repo example-org/cortex-loop --out /tmp/pr7-slo-snapshot.json\n",
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8h_closeout_cutover_consistency" in err for err in claim_errors)


def test_nq8h_closeout_cutover_claim_fails_when_todo_reopens(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8h_closeout_cutover_consistency" in err for err in claim_errors)


def test_nq8h_closeout_cutover_claim_fails_when_legacy_snapshot_command_reappears_in_todos(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8")
        + "\n"
        + "- `python3 tools/pr7_slo_check.py snapshot --repo example-org/cortex-loop --out /tmp/pr7-slo-snapshot.json`\n",
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8h_closeout_cutover_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_baseline_addendum_missing(
    tmp_path: Path,
) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_slice_reconciliation_missing(
    tmp_path: Path,
) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_addendum_intent_missing(
    tmp_path: Path,
) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_executed_commits_missing(
    tmp_path: Path,
) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_addendum_intent_moved_outside_section(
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_nq8g_governance_consolidation_claim_fails_when_commit_hash_moved_outside_section(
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8g_governance_consolidation_consistency" in err for err in claim_errors)


def test_evaluate_status_claims_section_mode_reports_missing_section(tmp_path: Path) -> None:
    docs = {
        "sample.md": "## Other\nvalue\n",
    }
    rules = (
        (
            "sample_section_claim",
            (
                (
                    "must_match_in_section",
                    "sample.md",
                    "Target",
                    r"value",
                ),
            ),
        ),
    )
    claim_errors = evaluate_status_claims(docs, rules)
    assert any("expected section missing" in err for err in claim_errors)


def test_evaluate_status_claims_section_mode_ignores_h2_inside_tilde_fence() -> None:
    docs = {
        "sample.md": "\n".join(
            [
                "## Target",
                "~~~",
                "## NotASection",
                "~~~",
                "anchor",
                "## Next",
            ]
        )
    }
    rules = (
        (
            "sample_section_claim",
            (
                (
                    "must_match_in_section",
                    "sample.md",
                    "Target",
                    r"anchor",
                ),
                (
                    "must_not_match_in_section",
                    "sample.md",
                    "Target",
                    r"forbidden",
                ),
            ),
        ),
    )
    claim_errors = evaluate_status_claims(docs, rules)
    assert claim_errors == []


def test_nq3_authority_claim_fails_when_km0_marker_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(tmp_path, "docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md", "## Final Keep/Cut/Defer Table")
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq3_authority_single_source" in err for err in claim_errors)


def test_nq3_authority_claim_fails_when_nq3b_has_forbidden_keep_heading(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq3_authority_single_source" in err for err in claim_errors)


def test_nq3_authority_claim_fails_when_nq3a_has_removed_heading(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md",
        "\n".join(
            [
                "Authority-Ref: NQ3-CANONICAL-KM0",
                "## Deferred / Rejected Surfaces (By Design)",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq3_authority_single_source" in err for err in claim_errors)


def test_nq3_authority_claim_fails_when_authority_ref_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(tmp_path, "docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md", "## Inventory Matrix")
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq3_authority_single_source" in err for err in claim_errors)


def test_pr5_link_only_claim_passes_for_link_first_packet(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("pr5_publication_link_only" in err for err in claim_errors)


def test_pr5_link_only_claim_fails_when_required_km_link_missing(tmp_path: Path) -> None:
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
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr5_publication_link_only" in err for err in claim_errors)


def test_pr5_link_only_claim_fails_when_metric_text_is_reintroduced(tmp_path: Path) -> None:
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
                "strict fallback attempts: 2",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("pr5_publication_link_only" in err for err in claim_errors)


def test_km0_anchor_and_nq6_closure_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("km0_anchor_and_nq6_closure_consistency" in err for err in claim_errors)


def test_km0_anchor_and_nq6_closure_claim_fails_when_anchor_is_not_sha40(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(tmp_path, "docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt", "not-a-sha\n")
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("km0_anchor_and_nq6_closure_consistency" in err for err in claim_errors)


def test_km0_anchor_and_nq6_closure_claim_fails_when_workflow_uses_origin_main_ref(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        ".github/workflows/ci.yml",
        "python3 tools/change_gate.py --cumulative-base-ref \"origin/main\" --cumulative-runtime-cap 120",
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("km0_anchor_and_nq6_closure_consistency" in err for err in claim_errors)


def test_km0_anchor_and_nq6_closure_claim_fails_when_nq6_rollback_section_missing(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq6-kernel-compression-pass.md",
        "runtime_net = (23 + 12) - (86 + 18) = -69",
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("km0_anchor_and_nq6_closure_consistency" in err for err in claim_errors)


def test_nq7_evidence_nonvolatile_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("nq7_evidence_nonvolatile" in err for err in claim_errors)


def test_nq7_evidence_nonvolatile_claim_fails_when_numeric_passed_is_present(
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq7_evidence_nonvolatile" in err for err in claim_errors)


def test_nq7b_reconciliation_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("nq7b_reconciliation_consistency" in err for err in claim_errors)


def test_nq7b_reconciliation_claim_fails_when_token_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
        "\n".join(
            [
                "Policy-ID: NQ7B-MAINLINE-CONVERGENCE-V1",
                "## Scope Reconciliation (Post-Rebase Required Fixes)",
                "safety branch (`codex/safety-repo-state-2026-03-02`) is preservation-only and is not merged in this cycle",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq7b_reconciliation_consistency" in err for err in claim_errors)


def test_nq7b_reconciliation_claim_fails_when_section_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
        "\n".join(
            [
                "Policy-ID: NQ7B-MAINLINE-CONVERGENCE-V1",
                "Policy-Reconciliation-ID: NQ7B-SCOPE-RECONCILED-V1",
                "safety branch (`codex/safety-repo-state-2026-03-02`) is preservation-only and is not merged in this cycle",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq7b_reconciliation_consistency" in err for err in claim_errors)


def test_nq7b_reconciliation_claim_fails_when_numeric_passed_is_present(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq7b_reconciliation_consistency" in err for err in claim_errors)


def test_release_checklist_km_claim_fails_when_packet_link_missing(tmp_path: Path) -> None:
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("release_checklist_km_packet_links" in err for err in claim_errors)


def test_nq8e_s_tier_closeout_claim_passes_for_consistent_docs(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert not any("nq8e_s_tier_closeout_consistency" in err for err in claim_errors)


def test_nq8e_s_tier_closeout_claim_fails_when_pr3_tag_item_not_marked_complete(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [x] Add first tagged alpha release once CI + docs gates are green.",
            "- [ ] Add first tagged alpha release once CI + docs gates are green.",
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8e_s_tier_closeout_consistency" in err for err in claim_errors)


def test_nq8e_s_tier_closeout_claim_fails_when_pr8_tag_item_marked_complete(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [ ] Publish share-ready tag only when PR-1..PR-8 gates pass.",
            "- [x] Publish share-ready tag only when PR-1..PR-8 gates pass.",
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8e_s_tier_closeout_consistency" in err for err in claim_errors)


def test_nq8e_s_tier_closeout_claim_fails_when_policy_token_missing(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
        "\n".join(
            [
                "Status: PASS",
                "Execution-State: TAG-EXECUTED",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8e_s_tier_closeout_consistency" in err for err in claim_errors)


def test_nq8e_s_tier_closeout_claim_fails_when_packet_remains_pre_tag(tmp_path: Path) -> None:
    seed_status_consistent_docs(tmp_path)
    write_doc(
        tmp_path,
        "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
        "\n".join(
            [
                "Status: IN-PROGRESS",
                "Policy-ID: NQ8E-FIRST-ALPHA-EXECUTION-V1",
                "Execution-State: PRE-TAG",
            ]
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8e_s_tier_closeout_consistency" in err for err in claim_errors)


def test_nq8e_s_tier_closeout_claim_fails_when_required_precondition_unchecked(
    tmp_path: Path,
) -> None:
    seed_status_consistent_docs(tmp_path)
    todos_path = tmp_path / "todos.md"
    write_doc(
        tmp_path,
        "todos.md",
        todos_path.read_text(encoding="utf-8").replace(
            "- [x] Independent adversarial review recorded in evidence (reviewer + findings + resolution decision).",
            "- [ ] Independent adversarial review recorded in evidence (reviewer + findings + resolution decision).",
        ),
    )
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8e_s_tier_closeout_consistency" in err for err in claim_errors)


def test_nq8e_s_tier_closeout_claim_fails_when_anti_theatre_marker_missing(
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
    docs, errors = read_required_docs(tmp_path, REQUIRED_STATUS_DOCS)
    assert errors == []
    claim_errors = evaluate_status_claims(docs, STATUS_CLAIM_RULES)
    assert any("nq8e_s_tier_closeout_consistency" in err for err in claim_errors)


def test_status_rules_are_centralized_in_status_contract_module() -> None:
    root = Path(__file__).resolve().parents[1]
    truth_check = (root / "tools/truth_check.py").read_text(encoding="utf-8")
    status_check = (root / "tools/status_consistency_check.py").read_text(encoding="utf-8")
    assert not re.search(r"^STATUS_RULES\s*=", truth_check, flags=re.MULTILINE)
    assert not re.search(r"^CLAIM_RULES\s*=", status_check, flags=re.MULTILINE)
    assert "STATUS_CLAIM_RULES" in truth_check
    assert "STATUS_CLAIM_RULES" in status_check
