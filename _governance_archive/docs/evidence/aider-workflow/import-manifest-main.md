# Aider Workflow Parity Import Manifest (Integration -> Main)

Date: 2026-03-01  
Source branch: `codex/aider-integration`  
Baseline for parity track: `aef2a2a`

## Purpose

Define the minimal file payload required to bring non-repo-map Aider workflow parity into main without importing integration-only research/planning bloat.

## Include set (required)

Runtime:
- `cortex/adapters.py`
- `cortex/core.py`
- `cortex/genome.py`
- `cortex/retry.py`
- `cortex/blocklist.py`
- `cortex/repomap.py`

Tests:
- `tests/test_adapters.py`
- `tests/test_retry.py`
- `tests/test_blocklist.py`
- `tests/test_repomap.py`
- `tests/test_store.py`
- `tests/conftest.py`

Parity criteria + status docs:
- `docs/AIDER_WORKFLOW_PARITY_CRITERIA.md`
- `docs/SHARE_STATUS.md`
- `docs/evidence/aider-workflow/TEMPLATE.md`
- `docs/evidence/aider-workflow/aw0-contract-freeze.md`
- `docs/evidence/aider-workflow/aw1-adapter-contract.md`
- `docs/evidence/aider-workflow/aw2-retry-loop.md`
- `docs/evidence/aider-workflow/aw3-tool-blocklist.md`
- `docs/evidence/aider-workflow/aw4-language-pack.md`
- `docs/evidence/aider-workflow/aw5-state-engine-decision.md`
- `docs/evidence/aider-workflow/aider-workflow-parity-exit-report.md`
- `docs/evidence/aider-workflow/aw1-6-file-audit-loc-ledger.md`
- `README.md`
- `todos.md`

## Exclude set (default)

- `research/**`
- `fullaiderparity.md`
- integration-only prompt/run orchestration notes that do not define runtime parity behavior

## Source commit anchors

- AW-1 adapter contract: `a8b238e`
- AW-2 retry loop: `53fa4ff`
- AW-3 blocklist gate: `129013e`
- AW-4 language coverage: `2cfdf87`
- AW-5 state-engine decision packet/tests: `796a970`
- AW-6 parity exit/status updates: `942237a`
- Post-AW hardening/minification: `1b09fca`
- Additional runtime minification (this pass): `cf31ce5`

## Current validation snapshot

- `pytest -q`: `320 passed`
- `ruff check cortex/ tests/`: `All checks passed`
- Runtime net LOC vs `aef2a2a` on parity runtime files:
  - `+302 / -11` (net `+291`)

## Transfer note

Import should be performed in a clean main worktree branch and split into 2–4 commits:
1. runtime + tests
2. parity criteria/evidence docs
3. status/readme/todos truth sync (if not already included in #2)
