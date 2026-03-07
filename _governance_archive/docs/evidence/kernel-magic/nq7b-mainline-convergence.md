# NQ-7b Mainline Convergence (P1/P2 Closeout)

Date: 2026-03-02  
Status: PASS
Policy-ID: NQ7B-MAINLINE-CONVERGENCE-V1
Policy-Reconciliation-ID: NQ7B-SCOPE-RECONCILED-V1

## Scope

This packet closes the two repository-state blockers to whole-repo S-tier:
- P1 merge hygiene gap (dirty tree and branch divergence);
- P2 evidence drift risk in `nq7-s-tier-closure.md`.

Out of scope:
- no runtime behavior changes under `cortex/`,
- no new dependencies,
- no tag mutation,
- no pack-runtime work.

## Phase 0 Baseline Freeze

Commands:

```bash
git status -sb
git diff --name-only
git ls-files --others --exclude-standard
git rev-parse HEAD
git rev-parse origin/main
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/status_consistency_check.py --root .
python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120
```

Result summary:
- dirty tree present at baseline (`ahead 19, behind 1`)
- full gate suite: pass

Baseline addendum (current convergence branch):
- `git status -sb`: clean working tree on `codex/s-tier-convergence`
- `git rev-list --left-right --count origin/main...HEAD`: `0 behind`, `23 ahead`
- `wc -l cortex/core.py`: `580`

## Phase 1 P1 Merge Hygiene Closure

### Lane A (Safety preservation)

Commands:

```bash
git switch -c codex/safety-repo-state-2026-03-02
git add -A
git commit -m "snapshot(local): preserve deferred repo deltas before S-tier convergence"
```

Result:
- all unrelated baseline deltas preserved in isolated safety branch commit.
- safety branch is preservation-only and is not merged in this cycle.

### Lane B (S-tier convergence lane)

Commands:

```bash
git switch main
git switch -c codex/s-tier-convergence
git status --short
```

Result:
- convergence branch starts from clean working tree.

## Scope Reconciliation (Post-Rebase Required Fixes)

The original NQ-7b allowlist was intentionally narrow. After rebasing onto current `origin/main`,
additional files were required to keep maintainer gates truthful and green:

- commit `2d473c7` updated:
  - `tools/truth_check.py`
  - `tests/test_repomap.py`
  - `tests/test_runtime_size_budgets.py`
- restored required status-authority docs consumed by `tools/status_contract.py`:
  - `docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md`
  - `docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md`
  - `docs/evidence/public-ready/pr3-km-links-release-gate.md`
  - `docs/evidence/public-ready/pr5-critique-publication-packet.md`
  - `docs/RELEASE_CHECKLIST.md`
  - `docs/evidence/public-ready/public-ready-exit-report.md`

Why this remains governance-safe:
- safety branch (`codex/safety-repo-state-2026-03-02`) is preservation-only and is not merged in this cycle;
- added files are status/evidence truth dependencies or post-rebase test/gate compatibility repairs;
- no runtime behavior expansion under `cortex/` was introduced by this reconciliation.

## Phase 2 P2 Evidence Drift Closure

Updated:
- `docs/evidence/kernel-magic/nq7-s-tier-closure.md`

Changes:
- added stable token: `Policy-ID: NQ7-S-TIER-CLOSEOUT-V1`;
- removed volatile numeric pass-count claims;
- added explicit pass/fail-only non-volatility policy sentence.

## Phase 3 Mechanical Recurrence Guard

Updated:
- `tools/status_contract.py`
- `tests/status_doc_fixtures.py`
- `tests/test_status_contract.py`
- `tests/test_status_consistency_check.py`

Guard added:
- claim `nq7_evidence_nonvolatile` enforces token and pass/fail-only policy;
- forbidden pattern in NQ-7 packet: `\b[0-9]+\s+passed\b`.

## Phase 4 Upstream Convergence (Rebase)

Commands:

```bash
git fetch origin
git rebase origin/main
```

Result:
- convergence branch rebased successfully onto current `origin/main`.

## Verification Transcript (Post-closeout)

```bash
.venv/bin/pytest -q tests/test_status_contract.py tests/test_status_consistency_check.py
python3 tools/status_consistency_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/todos_contract_check.py --root .
python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

Result summary:
- focused status tests: pass
- `status_consistency_check`: pass
- `truth_check`: pass
- `todos_contract_check`: pass
- `change_gate`: pass
- full `pytest`: pass
- `ruff`: pass

## Acceptance Lock

- P1 closed: clean convergence branch with unrelated deltas isolated on safety branch.
- P2 closed: NQ-7 packet is token-anchored and non-volatile by contract.
- Mechanical guard exists and fails if volatile count phrasing is reintroduced.
- No runtime API/schema changes introduced.

## Rollback

```bash
git restore docs/evidence/kernel-magic/nq7-s-tier-closure.md \
  docs/evidence/kernel-magic/nq7b-mainline-convergence.md \
  tools/status_contract.py \
  tests/status_doc_fixtures.py \
  tests/test_status_contract.py \
  tests/test_status_consistency_check.py
```

Re-verify after rollback:
- `.venv/bin/pytest -q`
- `.venv/bin/ruff check cortex tests tools`
- `python3 tools/todos_contract_check.py --root .`
- `python3 tools/truth_check.py --root .`
- `python3 tools/status_consistency_check.py --root .`
- `python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120`

## Anti-Theatre Recheck

- `PASS_1_BUILDER`: isolated unrelated deltas, fixed NQ-7 evidence drift, and added mechanical anti-drift guard.
- `BREATHER`: rechecked that no runtime behavior changes were introduced.
- `PASS_2_SENIOR`:
  - smallest reliable implementation: two-lane git hygiene + one status-contract claim + focused fixtures/tests;
  - top brittleness risks: dirty-tree rebundling and volatile evidence text drift;
  - alternative rejected: docs-only drift fix without mechanical enforcement.
- `PASS_3_DESTRUCTION`: removed volatile numeric evidence claims from NQ-7 packet; no safe additional deletions required for this governance closeout.
