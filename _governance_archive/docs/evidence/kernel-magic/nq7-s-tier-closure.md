# NQ-7 S-Tier Structural Closure

Date: 2026-03-02  
Status: PASS
Policy-ID: NQ7-S-TIER-CLOSEOUT-V1

## Scope

This packet closes the remaining A+ -> S-tier structural gap with two bounded tracks:
- runtime micro-compression in `cortex/repomap.py` and `cortex/cli.py`;
- mainline convergence hygiene with explicit keep/defer staging discipline.

Out of scope:
- no new kernel features,
- no runtime dependency additions,
- no tag mutation,
- no pack-runtime work.

## Phase 0 Baseline Freeze

Baseline capture commands:

```bash
git status --short
git diff --numstat
wc -l cortex/cli.py cortex/repomap.py cortex/core.py
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/status_consistency_check.py --root .
python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120
```

Baseline results:
- `pytest`: pass
- `ruff`: pass
- `todos_contract_check`: pass
- `truth_check`: pass
- `status_consistency_check`: pass
- `change_gate`: pass (`runtime_added=0`, `runtime_deleted=0`, `runtime_files_touched=0`)
- Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.
- baseline LOC snapshot:
  - `cli.py = 969`
  - `repomap.py = 1342`
  - `core.py = 580`

## Phase 1 Mainline Convergence Hygiene (Keep/Defer Manifest)

Hard staging rule for this batch:
- Stage only allowlist files for NQ-7 (`cli.py`, `repomap.py`, new runtime-size test, risk/evidence/todos sync files).
- Keep all other modified/untracked files unstaged.

Working-tree manifest at NQ-7 start:

```text
DEFER      .gitignore
DEFER      AGENTS.md
DEFER      ARCHITECTURE.md
DEFER      MISSION.md
DEFER      README.md
DEFER      SUPPORT.md
KEEP_NOW   cortex/cli.py
DEFER      cortex/core.py
KEEP_NOW   cortex/repomap.py
DEFER      cortex/retry.py
KEEP_NOW   docs/KERNEL_RISK_LEDGER.md
DEFER      docs/RELEASE_CHECKLIST.md
DEFER      docs/SHARE_STATUS.md
DEFER      docs/assets/cortex-loop-banner.png (deleted)
KEEP_NOW   docs/evidence/kernel-magic/km8-truth-automation.md (if counts change)
KEEP_NOW   docs/evidence/kernel-magic/km9-compression.md
DEFER      docs/evidence/p4-turnkey/clean-check.txt
DEFER      docs/evidence/p4-turnkey/clean-init.json
DEFER      docs/evidence/p4-turnkey/clean-repomap.json
DEFER      docs/evidence/parity/parity-exit-report.md
DEFER      docs/evidence/parity/step2/regression-matrix.md
DEFER      docs/evidence/public-ready/README.md
DEFER      docs/evidence/public-ready/clean-check.json
DEFER      docs/evidence/public-ready/clean-fleet.json
DEFER      docs/evidence/public-ready/clean-init.json
DEFER      docs/evidence/public-ready/public-ready-exit-report.md
DEFER      docs/evidence/public-ready/repo-settings-after.json
DEFER      docs/evidence/tiny-kernel/caught-missed-requirement-stop.json
DEFER      docs/evidence/tiny-kernel/tr4-stop-response.json
DEFER      examples/cortex.toml
DEFER      tests/test_cli.py
DEFER      tests/test_core.py
DEFER      tests/test_hooks.py
DEFER      tests/test_integration.py
DEFER      tests/test_repomap.py
DEFER      tests/test_retry.py
DEFER      tests/test_todos_contract_check.py
KEEP_NOW   tests/test_runtime_size_budgets.py
KEEP_NOW   todos.md
DEFER      tools/repo_hygiene_check.py
DEFER      tools/todos_contract_check.py
DEFER      tools/truth_check.py
DEFER      docs/KERNEL_MAP.md (untracked)
DEFER      docs/assets/cortex-loop-banner.webp (untracked)
DEFER      docs/evidence/convergence/pre-nq2-kernel-certainty.md (untracked)
DEFER      docs/evidence/kernel-magic/nq1-guardrails-closeout.md (untracked)
DEFER      docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md (untracked)
DEFER      docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md (untracked)
DEFER      docs/evidence/public-ready/pr10-maintainer-gates.md (untracked)
DEFER      docs/evidence/public-ready/pr3-km-links-release-gate.md (untracked)
DEFER      docs/evidence/public-ready/pr5-critique-publication-packet.md (untracked)
KEEP_NOW   docs/evidence/kernel-magic/nq7-s-tier-closure.md (this packet)
```

Why deferred files are deferred now:
- Out-of-scope for NQ-7 runtime micro-compression and structural guard closure.
- Prevents accidental bundling and keeps this batch reviewable and reversible.

## Phase 2 Runtime Micro-Compression

### NQ-7a (`repomap.py`)

Implemented:
- Added local failure-result helper inside `run_repomap()`.
- Deduplicated repeated `_failure_artifact(...)` + `RepoMapRunResult(...)` construction paths.
- Preserved all error codes/messages and artifact schema keys.

Contract checks:
- `repomap_artifact_v1` unchanged.
- parser profile semantics unchanged (`operational` / `parity`).

### NQ-7b (`cli.py`)

Implemented:
- Replaced `main()` command `if` cascade with deterministic dispatch map.
- Added helper to assemble static policy warning rules in `_collect_check_report()`.
- Kept all warning strings and command response shapes unchanged.

Contract checks:
- `check --json` unchanged.
- `fleet status --json` unchanged.
- `repomap --json` / `--debug-json` unchanged.

### Runtime delta proof

Baseline to close values:
- `cli.py`: `969 -> 975` (net `+6`)
- `repomap.py`: `1342 -> 1320` (net `-22`)
- `core.py`: `580 -> 580` (net `0`)

Formula:
- `runtime_net_nq7 = (cli_now - cli_base) + (repomap_now - repomap_base)`
- `runtime_net_nq7 = (975 - 969) + (1320 - 1342) = -16`

Result:
- `runtime_net_nq7 < 0` (PASS)

NO_SAFE_CUT declaration:
- `cli.py` additional reductions beyond this pass were not safe without risking CLI contract drift in a high-command-density module.
- Risk is bounded mechanically by runtime size caps and existing CLI contract tests.

## Phase 3 Structural Guardrails

Added:
- `tests/test_runtime_size_budgets.py`

Enforced caps:
- `core.py <= 580`
- `cli.py <= 975`
- `repomap.py <= 1320`

Governance rule:
- Any future cap increase must occur in a dedicated governance commit with explicit rationale and linked evidence.

## Verification Transcript (Post-change)

```bash
.venv/bin/pytest -q tests/test_repomap.py tests/test_cli.py tests/test_runtime_size_budgets.py
.venv/bin/pytest -q tests/test_core.py tests/test_integration.py
python3 tools/status_consistency_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/todos_contract_check.py --root .
python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

Result summary:
- Focused runtime tests: pass
- Core/integration subset: pass
- `status_consistency_check`: pass
- `truth_check`: pass
- `todos_contract_check`: pass
- `change_gate`: pass
- Full `pytest`: pass
- `ruff`: pass

## Risk Ledger Synchronization

Updated:
- `docs/KERNEL_RISK_LEDGER.md`

Changes:
- Cross-module size risks for `cli.py` and `repomap.py` moved to continuous guarded state (`P3`) due mechanical size-budget enforcement.
- Remaining `P2` cross-module risks now centered on SQLite envelope scale boundary and documentation drift operations.

## Rollback

```bash
git restore cortex/cli.py cortex/repomap.py tests/test_runtime_size_budgets.py \
  docs/KERNEL_RISK_LEDGER.md docs/evidence/kernel-magic/km9-compression.md \
  docs/evidence/kernel-magic/nq7-s-tier-closure.md todos.md docs/evidence/kernel-magic/km8-truth-automation.md
```

Re-verify after rollback:
- `.venv/bin/pytest -q`
- `.venv/bin/ruff check cortex tests tools`
- `python3 tools/todos_contract_check.py --root .`
- `python3 tools/truth_check.py --root .`
- `python3 tools/status_consistency_check.py --root .`
- `python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120`

## Anti-Theatre Recheck

- `PASS_1_BUILDER`: completed scoped runtime micro-compression, added structural size guards, and preserved all published contracts.
- `BREATHER`: rechecked whether deeper splits were needed now; retained no-safe-cut where split would increase surface without measured gain.
- `PASS_2_SENIOR`:
  - smallest reliable implementation: targeted dedupe/dispatch refactors + one mechanical runtime-size guard test;
  - top brittleness risks: large-file drift (`cli.py`, `repomap.py`) and accidental wide-tree staging;
  - alternative rejected: broad module split this cycle (higher blast radius, no guaranteed net reduction).
- `PASS_3_DESTRUCTION`: removed duplicated failure-return paths in `repomap.py`; no further safe cuts in `cli.py` this cycle without contract risk.
