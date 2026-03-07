#!/usr/bin/env python3
"""Shared status-claim contract for maintainer drift checks."""

from __future__ import annotations

import re
from pathlib import Path

StatusCheck = tuple[str, str] | tuple[str, str, str] | tuple[str, str, str, str]
StatusClaimRule = tuple[str, tuple[StatusCheck, ...]]

REQUIRED_STATUS_DOCS: tuple[str, ...] = (
    "todos.md",
    "START_HERE.md",
    "README.md",
    "docs/SHARE_STATUS.md",
    "docs/RELEASE_CHECKLIST.md",
    "docs/FLEET_OPERATIONS.md",
    "docs/REPOMAP_PARITY_CRITERIA.md",
    "docs/KERNEL_MAP.md",
    ".github/workflows/ci.yml",
    "docs/KERNEL_RISK_LEDGER.md",
    "docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt",
    "docs/evidence/kernel-magic/nq6-kernel-compression-pass.md",
    "docs/evidence/kernel-magic/nq7-s-tier-closure.md",
    "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
    "docs/evidence/kernel-magic/nq8b-pr7-slo-instrumentation.md",
    "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
    "docs/evidence/kernel-magic/nq8h-closeout-cutover.md",
    "docs/evidence/public-ready/pr5-critique-publication-packet.md",
    "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
    "docs/evidence/public-ready/pr7-slo-program-status.md",
    "docs/evidence/public-ready/pr7-onboarding-bootstrap.md",
    "docs/evidence/public-ready/pr7-external-contributor-proof.md",
    "docs/evidence/public-ready/pr3-km-links-release-gate.md",
    "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
    "docs/evidence/public-ready/public-ready-exit-report.md",
    "docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md",
    "docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md",
    "docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md",
)

STATUS_CLAIM_RULES: tuple[StatusClaimRule, ...] = (
    (
        "aider_workflow_parity_complete",
        (
            ("todos.md", r"- \[x\] Non-repo-map Aider workflow parity\."),
            ("README.md", r"\|\s*Aider graft\s*\|\s*Working .*workflow parity complete.*\|"),
            ("docs/SHARE_STATUS.md", r"\|\s*Non-repo-map Aider workflow parity\s*\|\s*Complete\s*\|"),
        ),
    ),
    (
        "pack_ecosystem_not_complete",
        (
            ("README.md", r"\|\s*Full external pack ecosystem \(`PK-\*`\)\s*\|\s*Not complete\s*\|"),
            (
                "docs/SHARE_STATUS.md",
                r"\|\s*Pack ecosystem maturity \(`PK-\*` track\)\s*\|\s*Not complete\s*\|",
            ),
        ),
    ),
    (
        "repomap_parity_complete",
        (
            ("todos.md", r"- \[x\] Repo-map parity on at least 3 real-world repo classes with evidence\."),
            ("docs/SHARE_STATUS.md", r"Repo-map parity gates are complete and evidenced:"),
            ("docs/REPOMAP_PARITY_CRITERIA.md", r"Current state:\s*parity-complete"),
        ),
    ),
    (
        "start_here_parity_consistency",
        (
            (
                "must_match",
                "START_HERE.md",
                r"Aider repo-map parity gates are complete for current parity scope",
            ),
            (
                "must_match",
                "START_HERE.md",
                r"Broader pack ecosystem and post-parity graft follow-through tracks remain open\.",
            ),
            (
                "must_not_match",
                "START_HERE.md",
                r"Aider repo-map parity is not complete\.",
            ),
        ),
    ),
    (
        "kernel_map_authority_consistency",
        (
            (
                "must_match",
                "todos.md",
                r"canonical module map published \(`docs/KERNEL_MAP\.md`\),",
            ),
            (
                "must_match",
                "docs/KERNEL_MAP.md",
                r"^#\s+Cortex Kernel Map\s*$",
            ),
            (
                "must_match",
                "docs/KERNEL_MAP.md",
                r"^##\s+Module Inventory\s*$",
            ),
            (
                "must_match",
                "docs/KERNEL_MAP.md",
                r"`hard_gate`",
            ),
            (
                "must_match",
                "docs/KERNEL_MAP.md",
                r"`advisory`",
            ),
            (
                "must_match",
                "docs/KERNEL_MAP.md",
                r"`compat_only`",
            ),
            (
                "must_not_match",
                "docs/KERNEL_MAP.md",
                r"(?im)\b(?:TODO|TBD)\b",
            ),
        ),
    ),
    (
        "release_checklist_status_anchors",
        (
            ("docs/RELEASE_CHECKLIST.md", r"- \[(?: |x|X)\] `README\.md` status is current\."),
            ("docs/RELEASE_CHECKLIST.md", r"- \[(?: |x|X)\] `docs/SHARE_STATUS\.md` is current\."),
            ("docs/RELEASE_CHECKLIST.md", r"- \[(?: |x|X)\] `todos\.md` status is current\."),
            (
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] Repo-map parity claims map to `docs/REPOMAP_PARITY_CRITERIA\.md`\.",
            ),
        ),
    ),
    (
        "release_checklist_km_packet_links",
        (
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-1` packet linked: `docs/evidence/kernel-magic/km1-context-budget\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-2` packet linked: `docs/evidence/kernel-magic/km2-retry-atomicity\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-3` packet linked: `docs/evidence/kernel-magic/km3-stop-source-robustness\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-4` packet linked: `docs/evidence/kernel-magic/km4-secure-defaults\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-5` packet linked: `docs/evidence/kernel-magic/km5-sqlite-envelope\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-6` packet linked: `docs/evidence/kernel-magic/km6-foundation-resilience\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-7` packet linked: `docs/evidence/kernel-magic/km7-graveyard-quality\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-8` packet linked: `docs/evidence/kernel-magic/km8-truth-automation\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] `KM-9` packet linked: `docs/evidence/kernel-magic/km9-compression\.md`\.",
            ),
            (
                "must_match",
                "docs/RELEASE_CHECKLIST.md",
                r"- \[(?: |x|X)\] If release claims kernel compression/hardening extraction, `KM-0` authority packet linked: `docs/evidence/kernel-magic/km0-aider-graft-keep-cut\.md`\.",
            ),
        ),
    ),
    (
        "nq8e_s_tier_closeout_consistency",
        (
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-5` .*prepare-only alpha tag runbook \(no tag mutation\)\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-5a` Release checklist KM-packet gate and evidence packet complete \(prepare-only tag policy\)\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-5b` Prepare-only alpha tag instructions published; no tag mutation until explicit authorization\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] Independent adversarial review recorded in evidence \(reviewer \+ findings \+ resolution decision\)\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] Idempotency path is documented and tested:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] Mainline race guard is active:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] Fresh-clone rehearsal from `origin/main` passes full release-truth checks before tag push\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] Rollback drill is executed and recorded \(commands \+ observed outcomes\), not just listed\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8e-1` Release-truth transition lock \(pre-tag\):",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8e-2` Canonical first-alpha tag execution:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8e-3` Post-tag truth lock \+ documentation sync:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] Add first tagged alpha release once CI \+ docs gates are green\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[ \] Publish share-ready tag only when PR-1\.\.PR-8 gates pass\.",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^Policy-ID:\s*NQ8E-FIRST-ALPHA-EXECUTION-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^Execution-State:\s*TAG-EXECUTED\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^Status:\s*PASS\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^Tag:\s*v0\.1\.0-alpha\.1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^Tag-Target-Commit:\s*[0-9a-f]{40}\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^##\s+Scope Reconciliation\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"PASS_1_BUILDER",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"BREATHER",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"PASS_2_SENIOR",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"PASS_3_DESTRUCTION",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr3-km-links-release-gate.md",
                r"^Policy-ID:\s*NQ5-PREPARE-ONLY-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/public-ready-exit-report.md",
                r"First alpha tag `v0\.1\.0-alpha\.1` is executed and published on `origin`\.",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/public-ready-exit-report.md",
                r"Share-ready publication tag remains deferred until all `PR-1\.\.PR-8` gates are complete on protected `main`\.",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/public-ready-exit-report.md",
                r"docs/evidence/public-ready/nq8e-first-alpha-tag-execution\.md",
            ),
            (
                "must_not_match",
                "todos.md",
                r"- \[ \] Independent adversarial review recorded in evidence \(reviewer \+ findings \+ resolution decision\)\.",
            ),
            (
                "must_not_match",
                "todos.md",
                r"- \[ \] Idempotency path is documented and tested:",
            ),
            (
                "must_not_match",
                "todos.md",
                r"- \[ \] Mainline race guard is active:",
            ),
            (
                "must_not_match",
                "todos.md",
                r"- \[ \] Fresh-clone rehearsal from `origin/main` passes full release-truth checks before tag push\.",
            ),
            (
                "must_not_match",
                "todos.md",
                r"- \[ \] Rollback drill is executed and recorded \(commands \+ observed outcomes\), not just listed\.",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^Execution-State:\s*PRE-TAG\s*$",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/nq8e-first-alpha-tag-execution.md",
                r"^Status:\s*IN-PROGRESS\s*$",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/public-ready-exit-report.md",
                r"Tag execution is deferred; run only when explicitly authorized and all `PR-8` gates are green on protected `main`\.",
            ),
        ),
    ),
    (
        "pr7_observability_slo_instrumented",
        (
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8b` PR-7 observability/SLO instrumentation:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\]\s+version drift across projects is detectable automatically",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] Observability SLO:",
            ),
            (
                "must_match",
                "docs/FLEET_OPERATIONS.md",
                r"python3 tools/fleet_slo_check\.py --fleet-json .* --min-projects 2",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
                r"^Status:\s*PASS\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
                r"^Policy-ID:\s*PR7-OBSERVABILITY-SLO-V2\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
                r"python3 tools/fleet_slo_check\.py --fleet-json /tmp/cortex-fleet-status\.json --min-projects 2",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8b-pr7-slo-instrumentation.md",
                r"Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative\.",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr7-observability-slo-baseline.md",
                r"^Status:\s*PARTIAL",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq8b-pr7-slo-instrumentation.md",
                r"\b[0-9]+\s+passed\b",
            ),
        ),
    ),
    (
        "pr7_slo_convergence_consistency",
        (
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8f` PR-7 SLO convergence \(hybrid closeout, zero runtime delta\)\.",
            ),
            (
                "must_match",
                "todos.md",
                r"Evidence:\s*`docs/evidence/public-ready/pr7-slo-program-status\.md`\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8f-1` Deterministic PR-7 SLO snapshot/evaluation tool \+ tests\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8f-2` Daily SLO snapshot workflow \+ artifact pipeline\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[x\] `NQ-8f-3` PR-7 checkbox reconciliation \+ status-contract lock\.",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[(?: |x|X)\] Reliability SLO:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[(?: |x|X)\] Performance SLO:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[(?: |x|X)\] Onboarding SLO:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[(?: |x|X)\] Security/process SLO:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[(?: |x|X)\] Observability SLO:",
            ),
            (
                "must_match",
                "todos.md",
                r"- \[ \] Publish share-ready tag only when PR-1\.\.PR-8 gates pass\.",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^Policy-ID:\s*PR7-SLO-PROGRAM-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^Status:\s*PASS\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^PR7-SLO-STATE-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^PR7-SLO-State:\s*reliability=(?:open|pass)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^PR7-SLO-State:\s*performance=(?:open|pass)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^PR7-SLO-State:\s*onboarding_bootstrap=(?:open|pass)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^PR7-SLO-State:\s*onboarding_external_pr=(?:open|pass)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^PR7-SLO-State:\s*security_process=(?:open|pass)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"^PR7-SLO-State:\s*observability=(?:open|pass)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"PASS_1_BUILDER",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"PASS_3_DESTRUCTION",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"`docs/evidence/public-ready/pr7-onboarding-bootstrap\.md`",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"`docs/evidence/public-ready/pr7-external-contributor-proof\.md`",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-onboarding-bootstrap.md",
                r"^Policy-ID:\s*PR7-ONBOARDING-BOOTSTRAP-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-onboarding-bootstrap.md",
                r"^Status:\s*(?:OPEN|PASS)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-onboarding-bootstrap.md",
                r"^Bootstrap-Proof-State:\s*(?:open|pass)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-external-contributor-proof.md",
                r"^Policy-ID:\s*PR7-EXTERNAL-CONTRIBUTOR-PROOF-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-external-contributor-proof.md",
                r"^Status:\s*(?:OPEN|PASS)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-external-contributor-proof.md",
                r"^External-PR-Proof-State:\s*(?:open|pass)\s*$",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"GH_TOKEN:\s*\$\{\{\s*github\.token\s*\}\}",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"gh auth status",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"--closeout-profile pr7",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"--required-from-packet docs/evidence/public-ready/pr7-slo-program-status\.md",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/public-ready-exit-report.md",
                r"Share-ready publication tag is ready for execution",
            ),
        ),
    ),
    (
        "nq8g_governance_consolidation_consistency",
        (
            (
                "must_match",
                "todos.md",
                r"`NQ-8g` Governance surface consolidation",
            ),
            (
                "must_match",
                "todos.md",
                r"Evidence:\s*`docs/evidence/kernel-magic/nq8g-governance-consolidation\.md`\.",
            ),
            (
                "must_match",
                "todos.md",
                r"^\s*-\s*\[(?: |x|X)\]\s*`NQ-8h` legacy-check cutover",
            ),
            (
                "must_not_match",
                "todos.md",
                r"^\s*-\s*\[ \]\s*`NQ-8g-[^`]+`",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"--closeout-profile pr7",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"--required-from-packet docs/evidence/public-ready/pr7-slo-program-status\.md",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr7-slo-program-status.md",
                r"Any SLO state marked `pass` is validated via `python3 tools/status_consistency_check\.py --root \. --closeout-profile pr7 --required-from-packet docs/evidence/public-ready/pr7-slo-program-status\.md`\.",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                r"^Policy-ID:\s*NQ8G-GOVERNANCE-CONSOLIDATION-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                r"Dual-run rationale:",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                r"^##\s+NQ-8gR Baseline Lock Addendum\s*$",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "NQ-8gR Baseline Lock Addendum",
                r"Observed at NQ-8gR start:",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "NQ-8gR Baseline Lock Addendum",
                r"Addendum intent:",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "NQ-8gR Baseline Lock Addendum",
                r"git status -sb",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "NQ-8gR Baseline Lock Addendum",
                r"git rev-parse --short HEAD",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "NQ-8gR Baseline Lock Addendum",
                r"wc -l tools/status_consistency_check\.py tools/pr7_slo_check\.py tools/status_contract\.py tests/test_status_consistency_check\.py tests/test_pr7_slo_check\.py",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                r"^##\s+Commit Slice Reconciliation \(NQ-8gR\)\s*$",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"Planned slices:",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"Executed commits:",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"`71524b9`",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"`ff8065c`",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"`a0375ef`",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"`12a9398`",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"Scope reconciliation note:",
            ),
            (
                "must_match_in_section",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                "Commit Slice Reconciliation (NQ-8gR)",
                r"Runtime delta remained zero \(`cortex/` unchanged\) throughout NQ-8gR\.",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                r"Non-claim: this pass does not remove legacy CI checks",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                r"dual-run cut is complete in this pass",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq8g-governance-consolidation.md",
                r"standalone auditor tool",
            ),
        ),
    ),
    (
        "nq8h_closeout_cutover_consistency",
        (
            (
                "must_match",
                "todos.md",
                r"^\s*-\s*\[x\]\s*`NQ-8h` legacy-check cutover",
            ),
            (
                "must_match",
                "todos.md",
                r"Evidence:\s*`docs/evidence/kernel-magic/nq8h-closeout-cutover\.md`\.",
            ),
            (
                "must_not_match",
                "todos.md",
                r"tools/pr7_slo_check\.py snapshot --repo example-org/cortex-loop --out /tmp/pr7-slo-snapshot\.json",
            ),
            (
                "must_not_match",
                "todos.md",
                r"tools/pr7_slo_check\.py evaluate --snapshot /tmp/pr7-slo-snapshot\.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status\.md --json",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"--closeout-profile pr7",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"--required-from-packet docs/evidence/public-ready/pr7-slo-program-status\.md",
            ),
            (
                "must_not_match",
                ".github/workflows/ci.yml",
                r"tools/pr7_slo_check\.py snapshot --repo example-org/cortex-loop --out /tmp/pr7-slo-snapshot\.json",
            ),
            (
                "must_not_match",
                ".github/workflows/ci.yml",
                r"tools/pr7_slo_check\.py evaluate --snapshot /tmp/pr7-slo-snapshot\.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status\.md --json",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8h-closeout-cutover.md",
                r"^Policy-ID:\s*NQ8H-CLOSEOUT-CUTOVER-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8h-closeout-cutover.md",
                r"^Status:\s*PASS\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8h-closeout-cutover.md",
                r"PR-7 closeout path is now the sole CI authority for packet-coupled SLO validation\.",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq8h-closeout-cutover.md",
                r"Runtime delta remained zero \(`cortex/` unchanged\)\.",
            ),
        ),
    ),
    (
        "pr5_publication_link_only",
        (
            (
                "must_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"^Policy-ID:\s*PR5-LINK-FIRST-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"docs/evidence/kernel-magic/km3-stop-source-robustness\.md",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"docs/evidence/kernel-magic/km4-secure-defaults\.md",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"docs/evidence/kernel-magic/km5-sqlite-envelope\.md",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"docs/evidence/kernel-magic/km6-foundation-resilience\.md",
            ),
            (
                "must_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"docs/evidence/kernel-magic/km7-graveyard-quality\.md",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"strict fallback attempts:",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"strict fallback accepted:",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"acceptance rate:",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"fn_rate",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"fp_rate",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"write latency: median",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"mixed operations p95",
            ),
            (
                "must_not_match",
                "docs/evidence/public-ready/pr5-critique-publication-packet.md",
                r"unhandled lock failure rate",
            ),
        ),
    ),
    (
        "km0_anchor_and_nq6_closure_consistency",
        (
            (
                "must_match",
                "docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt",
                r"^[0-9a-fA-F]{40}$",
            ),
            (
                "must_match",
                ".github/workflows/ci.yml",
                r"--cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor\.txt",
            ),
            (
                "must_not_match",
                ".github/workflows/ci.yml",
                r'--cumulative-base-ref "origin/main"',
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq6-kernel-compression-pass.md",
                r"runtime_net\s*=\s*\([^)]+\)\s*-\s*\([^)]+\)\s*=\s*-?\d+",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq6-kernel-compression-pass.md",
                r"^##\s+Rollback\s*$",
            ),
            (
                "must_not_match",
                "docs/KERNEL_RISK_LEDGER.md",
                r"CI enforcement is incomplete",
            ),
        ),
    ),
    (
        "nq7_evidence_nonvolatile",
        (
            (
                "must_match",
                "docs/evidence/kernel-magic/nq7-s-tier-closure.md",
                r"^Policy-ID:\s*NQ7-S-TIER-CLOSEOUT-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq7-s-tier-closure.md",
                r"Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative\.",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq7-s-tier-closure.md",
                r"\b[0-9]+\s+passed\b",
            ),
        ),
    ),
    (
        "nq7b_reconciliation_consistency",
        (
            (
                "must_match",
                "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
                r"^Policy-ID:\s*NQ7B-MAINLINE-CONVERGENCE-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
                r"^Policy-Reconciliation-ID:\s*NQ7B-SCOPE-RECONCILED-V1\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
                r"^##\s+Scope Reconciliation \(Post-Rebase Required Fixes\)\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
                r"safety branch \(`codex/safety-repo-state-2026-03-02`\) is preservation-only and is not merged in this cycle",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq7b-mainline-convergence.md",
                r"\b[0-9]+\s+passed\b",
            ),
        ),
    ),
    (
        "nq3_authority_single_source",
        (
            (
                "must_match",
                "docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md",
                r"^Authority-ID:\s*NQ3-CANONICAL-KM0\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md",
                r"^##\s+Final Keep/Cut/Defer Table\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md",
                r"^Authority-Ref:\s*NQ3-CANONICAL-KM0\s*$",
            ),
            (
                "must_match",
                "docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md",
                r"^Authority-Ref:\s*NQ3-CANONICAL-KM0\s*$",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md",
                r"^###\s+Keep\b",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md",
                r"^###\s+Cut\b",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md",
                r"^###\s+Defer\b",
            ),
            (
                "must_not_match",
                "docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md",
                r"^##\s+Deferred\s*/\s*Rejected Surfaces",
            ),
        ),
    ),
)


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def _extract_h2_section(text: str, heading: str) -> str | None:
    lines = text.splitlines(keepends=True)
    heading_re = re.compile(rf"^##\s+{re.escape(heading)}\s*$")
    fence_re = re.compile(r"^\s*(```|~~~)")
    open_fence: str | None = None
    start_idx: int | None = None

    for idx, line in enumerate(lines):
        stripped = line.rstrip("\n")
        fence = fence_re.match(stripped)
        if fence:
            fence_token = fence.group(1)
            if open_fence is None:
                open_fence = fence_token
            elif fence_token == open_fence:
                open_fence = None
        if open_fence is None and heading_re.match(stripped):
            start_idx = idx + 1
            break

    if start_idx is None:
        return None

    section_lines: list[str] = []
    for line in lines[start_idx:]:
        stripped = line.rstrip("\n")
        fence = fence_re.match(stripped)
        if fence:
            fence_token = fence.group(1)
            if open_fence is None:
                open_fence = fence_token
            elif fence_token == open_fence:
                open_fence = None
        if open_fence is None and stripped.startswith("## "):
            break
        section_lines.append(line)

    return "".join(section_lines)


def read_required_docs(
    root: Path,
    required_docs: tuple[str, ...] = REQUIRED_STATUS_DOCS,
) -> tuple[dict[str, str], list[str]]:
    text_by_path: dict[str, str] = {}
    errors: list[str] = []
    for rel in required_docs:
        text = _read(root / rel)
        text_by_path[rel] = text
        if not text:
            errors.append(f"missing-file: {rel}")
    return text_by_path, errors


def evaluate_status_claims(
    text_by_path: dict[str, str],
    rules: tuple[StatusClaimRule, ...] = STATUS_CLAIM_RULES,
) -> list[str]:
    section_modes = {"must_match_in_section", "must_not_match_in_section"}
    valid_modes = {"must_match", "must_not_match", *section_modes}
    errors: list[str] = []
    for claim_name, checks in rules:
        for check in checks:
            mode = "must_match"
            if len(check) == 2:
                rel_path, pattern = check
                section_heading = None
            elif len(check) == 3:
                mode, rel_path, pattern = check
                section_heading = None
                if mode in section_modes:
                    errors.append(
                        f"{claim_name}: section mode '{mode}' requires section heading for {rel_path}"
                    )
                    continue
            elif len(check) == 4:
                mode, rel_path, section_heading, pattern = check
                if mode not in section_modes:
                    errors.append(
                        f"{claim_name}: invalid section check mode '{mode}' for {rel_path}"
                    )
                    continue
            else:
                errors.append(f"{claim_name}: invalid check tuple shape: {check!r}")
                continue
            if mode not in valid_modes:
                errors.append(f"{claim_name}: invalid check mode '{mode}' for {rel_path}")
                continue
            text = text_by_path.get(rel_path, "")
            if not text:
                continue
            target = text
            if mode in {"must_match_in_section", "must_not_match_in_section"}:
                if section_heading is None:
                    errors.append(
                        f"{claim_name}: section heading missing for section mode in {rel_path}"
                    )
                    continue
                section = _extract_h2_section(text, section_heading)
                if section is None:
                    errors.append(
                        f"{claim_name}: expected section missing in {rel_path}: {section_heading}"
                    )
                    continue
                target = section

            matched = bool(re.search(pattern, target, flags=re.MULTILINE))
            if mode in {"must_match", "must_match_in_section"} and not matched:
                errors.append(
                    f"{claim_name}: expected pattern missing in {rel_path}: {pattern}"
                )
            if mode in {"must_not_match", "must_not_match_in_section"} and matched:
                errors.append(
                    f"{claim_name}: forbidden pattern present in {rel_path}: {pattern}"
                )
    return errors
