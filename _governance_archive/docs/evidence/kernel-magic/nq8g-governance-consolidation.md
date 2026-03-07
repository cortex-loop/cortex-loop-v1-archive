# NQ-8g Governance Consolidation

Status: PASS
Policy-ID: NQ8G-GOVERNANCE-CONSOLIDATION-V1

## Summary

This pass consolidates closeout orchestration into existing maintainer tooling by adding `--closeout-profile pr7` to `tools/status_consistency_check.py`, keeps CI in dual-run mode for transition safety, and locks governance-surface growth with hard size budgets.

## Scope

- repo tooling + tests + docs + CI only
- no edits under `cortex/`
- no new standalone governance executable

## Baseline Lock

Command:
```bash
git status -sb
git rev-parse --short HEAD
wc -l tools/status_consistency_check.py tools/truth_check.py tools/pr7_slo_check.py tools/status_contract.py tests/test_pr7_slo_check.py tests/test_status_consistency_check.py
```

Observed at start:
```text
## codex/public-ready-privacy-hardening-v2...origin/main [ahead 15]
766350e
35 tools/status_consistency_check.py
232 tools/truth_check.py
615 tools/pr7_slo_check.py
827 tools/status_contract.py
375 tests/test_pr7_slo_check.py
367 tests/test_status_consistency_check.py
```

Baseline gates:
- focused pytest: pass
- status consistency check: pass
- truth check: pass
- todos contract check: pass

## NQ-8gR Baseline Lock Addendum

Command:
```bash
git status -sb
git rev-parse --short HEAD
wc -l tools/status_consistency_check.py tools/pr7_slo_check.py tools/status_contract.py tests/test_status_consistency_check.py tests/test_pr7_slo_check.py
```

Observed at NQ-8gR start:
```text
## codex/public-ready-privacy-hardening-v2...origin/main [ahead 23]
12a9398
120 tools/status_consistency_check.py
623 tools/pr7_slo_check.py
893 tools/status_contract.py
578 tests/test_status_consistency_check.py
387 tests/test_pr7_slo_check.py
```

Addendum intent:
- This addendum closes the previously noted baseline-lock documentation gap for NQ-8gR process reconciliation.

## Orchestration Path

Before:
- status contract check command
- separate truth check command
- separate todos contract check command
- separate PR-7 snapshot/evaluate commands

After:
- single consolidated command:
  - `python3 tools/status_consistency_check.py --root . --closeout-profile pr7 --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md [--snapshot-file ... | --repo ...]`
- CI keeps legacy checks and consolidated closeout check in the same run (dual-run).

Dual-run rationale: run legacy and closeout paths together in this pass to prove parity before removing duplicate CI wiring.

Non-claim: this pass does not remove legacy CI checks; cutover to closeout-only is deferred to `NQ-8h` after parity proof.

## Governance Size Caps

- `tools/status_consistency_check.py`: 122
- `tools/truth_check.py`: 236
- `tools/pr7_slo_check.py`: 649
- `tools/status_contract.py`: 1160
- `tests/test_pr7_slo_check.py`: 460
- `tests/test_status_consistency_check.py`: 766

Budget enforcement:
- `tests/test_governance_size_budgets.py`
- cap raises require a dedicated governance commit with explicit rationale and evidence update.
- Caps are exact, no headroom.

## Post-Audit Reconciliation (NQ-8gR)

Status: PASS

Closed critique gaps:
- Process truth: removed complete-parent/open-child contradiction by closing `NQ-8g-4` and tracking follow-up as standalone open `NQ-8h`.
- Threshold drift risk: closeout path now consumes `pr7_slo_check.DEFAULT_*` constants rather than local literals.
- Snapshot parser duplication: closeout path now calls `pr7_slo_check.load_snapshot(...)`; local duplicate parser removed.
- Status brittleness: `nq8g_governance_consolidation_consistency` now checks semantic anchors (`NQ-8g`, evidence pointer, standalone open `NQ-8h`, closeout tokens) instead of brittle full-sentence coupling.

Non-claims retained:
- This pass does not cut legacy CI checks; `NQ-8h` remains the dedicated cutover micro-pass.
- This pass does not introduce a new standalone auditor executable.

## Commit Slice Reconciliation (NQ-8gR)

Planned slices:
- `tools(closeout): remove PR-7 threshold/parser duplication in closeout path`
- `tools(status): reconcile NQ-8g claim semantics and reduce regex coupling`
- `docs(todos): resolve NQ-8g parent-child contradiction and queue NQ-8h`
- `test(governance): refresh hard governance size caps after reconciliation`

Executed commits:
- `71524b9` `tools(closeout): remove PR-7 threshold/parser duplication in closeout path`
- `ff8065c` `tools(status): reconcile NQ-8g claim semantics and reduce regex coupling`
- `a0375ef` `docs(todos): resolve NQ-8g parent-child contradiction and queue NQ-8h`
- `12a9398` `test(governance): refresh hard governance size caps after reconciliation`

Scope reconciliation note:
- `tests/test_status_consistency_check.py` landed in the status-claim slice (`ff8065c`) to keep the claim and drift cases atomically coupled; this does not widen scope and does not stage out-of-allowlist files.
- Runtime delta remained zero (`cortex/` unchanged) throughout NQ-8gR.

## Rollback

```bash
git restore tools/status_consistency_check.py tools/truth_check.py tools/pr7_slo_check.py tools/status_contract.py
git restore tests/test_status_consistency_check.py tests/test_truth_check.py tests/test_pr7_slo_check.py tests/test_ci_workflow_gates.py tests/test_status_contract.py tests/status_doc_fixtures.py tests/test_governance_size_budgets.py
git restore .github/workflows/ci.yml docs/evidence/public-ready/pr7-slo-program-status.md todos.md docs/evidence/kernel-magic/km8-truth-automation.md
git clean -f docs/evidence/kernel-magic/nq8g-governance-consolidation.md
```

Re-verify:
- `python3 tools/status_consistency_check.py --root .`
- `python3 tools/truth_check.py --root .`
- `python3 tools/todos_contract_check.py --root .`

## Anti-Theatre Recheck

- PASS_1_BUILDER: added closeout-profile orchestration and dual-run CI wiring.
- BREATHER: kept scope to existing governance tools; no kernel runtime expansion.
- PASS_2_SENIOR: added hard governance size caps with fail-fast tests.
- PASS_3_DESTRUCTION: removed reliance on manual command choreography for PR-7 closeout verification.
