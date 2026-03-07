from __future__ import annotations

from pathlib import Path


def write_doc(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _stamp_todos_snapshot(lines: list[str]) -> str:
    total = sum(line.count("[ ]") + line.count("[x]") + line.count("[X]") for line in lines)
    open_boxes = sum(line.count("[ ]") for line in lines)
    done_boxes = total - open_boxes
    stamped: list[str] = []
    for line in lines:
        if line.startswith("- `todos.md` size:"):
            stamped.append(f"- `todos.md` size: {len(lines)} lines.")
        elif line.startswith("- Checkbox counts:"):
            stamped.append(
                f"- Checkbox counts: {total} total / {open_boxes} open / {done_boxes} complete."
            )
        else:
            stamped.append(line)
    return "\n".join(stamped)


def seed_status_consistent_docs(root: Path) -> None:
    todos_lines = [
        "# TODOs — Roadmap and Status",
        "",
        "## 1) Core Reliability Program (Active)",
        "",
        "Current reality baseline (scripted snapshot, 2026-03-03):",
        "- `todos.md` size: 0 lines.",
        "- Checkbox counts: 0 total / 0 open / 0 complete.",
        "",
        "- [x] Non-repo-map Aider workflow parity.",
        "- [x] Repo-map parity on at least 3 real-world repo classes with evidence.",
        "- [x] `NQ-5` Complete `PR-3` remaining gate (release checklist links `KM-*` packets) and publish prepare-only alpha tag runbook (no tag mutation).",
        "- [x] `NQ-5a` Release checklist KM-packet gate and evidence packet complete (prepare-only tag policy).",
        "- [x] `NQ-5b` Prepare-only alpha tag instructions published; no tag mutation until explicit authorization.",
        "- [x] Independent adversarial review recorded in evidence (reviewer + findings + resolution decision).",
        "- [x] Idempotency path is documented and tested:",
        "- [x] Mainline race guard is active:",
        "- [x] Fresh-clone rehearsal from `origin/main` passes full release-truth checks before tag push.",
        "- [x] Rollback drill is executed and recorded (commands + observed outcomes), not just listed.",
        "- [x] `NQ-8e-1` Release-truth transition lock (pre-tag):",
        "- [x] `NQ-8e-2` Canonical first-alpha tag execution:",
        "- [x] `NQ-8e-3` Post-tag truth lock + documentation sync:",
        "- [x] Add first tagged alpha release once CI + docs gates are green.",
        "- [ ] Publish share-ready tag only when PR-1..PR-8 gates pass.",
        "- [x] `NQ-1b` pre-`NQ-2` certainty audit complete:",
        "  - canonical module map published (`docs/KERNEL_MAP.md`),",
        "- [x] `NQ-8b` PR-7 observability/SLO instrumentation:",
        "  - automatic version-drift detection across projects added via `tools/fleet_slo_check.py`,",
        "- [x] `NQ-8f` PR-7 SLO convergence (hybrid closeout, zero runtime delta).",
        "  Evidence: `docs/evidence/public-ready/pr7-slo-program-status.md`.",
        "  - [x] `NQ-8f-1` Deterministic PR-7 SLO snapshot/evaluation tool + tests.",
        "  - [x] `NQ-8f-2` Daily SLO snapshot workflow + artifact pipeline.",
        "  - [x] `NQ-8f-3` PR-7 checkbox reconciliation + status-contract lock.",
        "- [x] `NQ-8g` Governance surface consolidation (single closeout entry, budget-locked, dual-run cutover).",
        "  Evidence: `docs/evidence/kernel-magic/nq8g-governance-consolidation.md`.",
        "  - [x] `NQ-8g-1` closeout-profile orchestrator integrated.",
        "  - [x] `NQ-8g-2` CI dual-run wired (legacy + closeout).",
        "  - [x] `NQ-8g-3` governance size budget tests enforced.",
        "  - [x] `NQ-8g-4` queue `NQ-8h` to remove legacy duplicate CI step after parity proof.",
        "- [x] `NQ-8h` legacy-check cutover (remove duplicate legacy CI step after dual-run parity proof).",
        "  Evidence: `docs/evidence/kernel-magic/nq8h-closeout-cutover.md`.",
        "- [ ] Reliability SLO:",
        "- [x] Performance SLO:",
        "- [ ] Onboarding SLO:",
        "- [x] Security/process SLO:",
        "- [x] Observability SLO:",
        "  - [x] version drift across projects is detectable automatically",
    ]
    todos_text = _stamp_todos_snapshot(todos_lines)
    write_doc(root, "todos.md", todos_text)
    write_doc(
        root,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "# KM-8 Truth Automation Baseline",
                "",
                "Mechanical checks consumed by `tools/truth_check.py`.",
                "",
                f"- todos_total_checkboxes: {todos_text.count('[ ]') + todos_text.count('[x]') + todos_text.count('[X]')}",
                f"- todos_open_checkboxes: {todos_text.count('[ ]')}",
                f"- todos_complete_checkboxes: {todos_text.count('[x]') + todos_text.count('[X]')}",
            ]
        ),
    )
    write_doc(
        root,
        "START_HERE.md",
        "\n".join(
            [
                "## What is not claimed yet",
                "- Aider repo-map parity gates are complete for current parity scope (see `docs/REPOMAP_PARITY_CRITERIA.md`).",
                "- Broader pack ecosystem and post-parity graft follow-through tracks remain open.",
            ]
        ),
    )
    write_doc(
        root,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    write_doc(
        root,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
                "Repo-map parity gates are complete and evidenced:",
            ]
        ),
    )
    write_doc(
        root,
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
                "- [ ] `KM-9` packet linked: `docs/evidence/kernel-magic/km9-compression.md`.",
                "- [ ] If release claims kernel compression/hardening extraction, `KM-0` authority packet linked: `docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md`.",
            ]
        ),
    )
    write_doc(
        root,
        "docs/FLEET_OPERATIONS.md",
        "\n".join(
            [
                "## Version drift detection (locked command path)",
                "python3 tools/fleet_slo_check.py --fleet-json /tmp/cortex-fleet-status.json --min-projects 2",
            ]
        ),
    )
    write_doc(
        root,
        "docs/REPOMAP_PARITY_CRITERIA.md",
        "Current state: parity-complete for repo-map gates.",
    )
    write_doc(
        root,
        "docs/KERNEL_MAP.md",
        "\n".join(
            [
                "# Cortex Kernel Map",
                "This file is the canonical runtime module map for the Cortex kernel.",
                "## Module Inventory",
                "| Module | Policy class |",
                "|---|---|",
                "| `cortex/core.py` | `hard_gate` |",
                "| `cortex/graveyard.py` | `advisory` |",
                "| `cortex/hooks/stop.py` | `compat_only` |",
            ]
        ),
    )
    write_doc(
        root,
        ".github/workflows/ci.yml",
        "\n".join(
            [
                "name: CI",
                "jobs:",
                "  maintainer-gates:",
                "    env:",
                "      GH_TOKEN: ${{ github.token }}",
                "    steps:",
                "      - run: gh auth status",
                "      - run: python3 tools/status_consistency_check.py --root . --closeout-profile pr7 --repo example-org/cortex-loop --window-days 30 --snapshot-out /tmp/pr7-closeout-snapshot.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md",
                "      - run: python3 tools/change_gate.py --root . --diff-range foo --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120",
            ]
        ),
    )
    write_doc(
        root,
        "docs/KERNEL_RISK_LEDGER.md",
        "\n".join(
            [
                "Current gate summary:",
                "- P0: 0",
                "- P1: 0",
                "| DEF-STATUS-CI | P2 | complete | maintainer drift gates are implemented and wired in CI (`PR-10` complete) | closed |",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt",
        "09bb57b6c7a41934202a452ec663210e84da0cfd\n",
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq6-kernel-compression-pass.md",
        "\n".join(
            [
                "runtime_net = (23 + 12) - (86 + 18) = -69",
                "## Rollback",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq7-s-tier-closure.md",
        "\n".join(
            [
                "Policy-ID: NQ7-S-TIER-CLOSEOUT-V1",
                "Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.",
                "- Full `pytest`: pass",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
        "\n".join(
            [
                "Policy-ID: NQ7B-MAINLINE-CONVERGENCE-V1",
                "Policy-Reconciliation-ID: NQ7B-SCOPE-RECONCILED-V1",
                "## Scope Reconciliation (Post-Rebase Required Fixes)",
                "safety branch (`codex/safety-repo-state-2026-03-02`) is preservation-only and is not merged in this cycle",
                "- Full `pytest`: pass",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq8b-pr7-slo-instrumentation.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: NQ8B-PR7-SLO-INSTRUMENTATION-V1",
                "Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.",
                "- `.venv/bin/pytest -q` -> pass",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: NQ8G-GOVERNANCE-CONSOLIDATION-V1",
                "Dual-run rationale: run legacy and closeout paths together in this pass to prove parity before removing duplicate CI wiring.",
                "## NQ-8gR Baseline Lock Addendum",
                "Observed at NQ-8gR start:",
                "Addendum intent:",
                "git status -sb",
                "git rev-parse --short HEAD",
                "wc -l tools/status_consistency_check.py tools/pr7_slo_check.py tools/status_contract.py tests/test_status_consistency_check.py tests/test_pr7_slo_check.py",
                "## Commit Slice Reconciliation (NQ-8gR)",
                "Planned slices:",
                "Executed commits:",
                "`71524b9`",
                "`ff8065c`",
                "`a0375ef`",
                "`12a9398`",
                "Scope reconciliation note:",
                "Runtime delta remained zero (`cortex/` unchanged) throughout NQ-8gR.",
                "Non-claim: this pass does not remove legacy CI checks; cutover to closeout-only is deferred.",
                "PASS_1_BUILDER",
                "BREATHER",
                "PASS_2_SENIOR",
                "PASS_3_DESTRUCTION",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq8h-closeout-cutover.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: NQ8H-CLOSEOUT-CUTOVER-V1",
                "PR-7 closeout path is now the sole CI authority for packet-coupled SLO validation.",
                "Runtime delta remained zero (`cortex/` unchanged).",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md",
        "\n".join(
            [
                "Authority-ID: NQ3-CANONICAL-KM0",
                "## Final Keep/Cut/Defer Table",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md",
        "\n".join(
            [
                "Authority-Ref: NQ3-CANONICAL-KM0",
                "## Inventory Matrix (Retained Surfaces)",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md",
        "\n".join(
            [
                "Authority-Ref: NQ3-CANONICAL-KM0",
                "## Decision Execution Reference",
            ]
        ),
    )
    write_doc(
        root,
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
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: PR7-OBSERVABILITY-SLO-V2",
                "python3 tools/fleet_slo_check.py --fleet-json /tmp/cortex-fleet-status.json --min-projects 2",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-STATE-V1",
                "PR7-SLO-State: reliability=open",
                "PR7-SLO-State: performance=pass",
                "PR7-SLO-State: onboarding_bootstrap=open",
                "PR7-SLO-State: onboarding_external_pr=open",
                "PR7-SLO-State: security_process=pass",
                "PR7-SLO-State: observability=pass",
                "Any SLO state marked `pass` is validated via `python3 tools/status_consistency_check.py --root . --closeout-profile pr7 --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md`.",
                "Onboarding bootstrap proof packet: `docs/evidence/public-ready/pr7-onboarding-bootstrap.md`.",
                "Onboarding external contributor proof packet: `docs/evidence/public-ready/pr7-external-contributor-proof.md`.",
                "Reliability: open (ci_pass_rate_30d=75.00%; target>=95.00%)",
                "Performance: pass (median<=2000ms, p95<=5000ms, packet_age_days<=14)",
                "Onboarding bootstrap: open (timed command evidence not yet recorded)",
                "Onboarding external PR: open (external_merged_pr_count=0)",
                "Security/process: pass (stale_issue_count=0, stale_advisory_count=0)",
                "PASS_1_BUILDER",
                "BREATHER",
                "PASS_2_SENIOR",
                "PASS_3_DESTRUCTION",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/public-ready/pr7-onboarding-bootstrap.md",
        "\n".join(
            [
                "Status: OPEN",
                "Policy-ID: PR7-ONBOARDING-BOOTSTRAP-V1",
                "Bootstrap-Proof-State: open",
                "Onboarding-Minutes: pending",
                "Proof-Note: Bootstrap closure is pending a fresh-user timed run packet.",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/public-ready/pr7-external-contributor-proof.md",
        "\n".join(
            [
                "Status: OPEN",
                "Policy-ID: PR7-EXTERNAL-CONTRIBUTOR-PROOF-V1",
                "External-PR-Proof-State: open",
                "Proof-Note: Closure requires one merged non-owner, non-bot PR with passing checks.",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/public-ready/pr3-km-links-release-gate.md",
        "\n".join(
            [
                "Policy-ID: NQ5-PREPARE-ONLY-V1",
                "This packet closes `NQ-5` in prepare-only mode; tag mutation is deferred to explicit release authorization.",
                "No tag was created in this cycle.",
                "No tag was created or pushed in this step.",
            ]
        ),
    )
    write_doc(
        root,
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
                "PASS_3_DESTRUCTION",
            ]
        ),
    )
    write_doc(
        root,
        "docs/evidence/public-ready/public-ready-exit-report.md",
        "\n".join(
            [
                "First alpha tag `v0.1.0-alpha.1` is executed and published on `origin`.",
                "Share-ready publication tag remains deferred until all `PR-1..PR-8` gates are complete on protected `main`.",
                "Canonical execution evidence: `docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md`.",
            ]
        ),
    )
