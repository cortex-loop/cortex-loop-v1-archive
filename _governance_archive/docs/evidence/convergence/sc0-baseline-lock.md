# SC-0 Baseline Lock (Diff Truth)

Date: 2026-03-01
Status: PASS

## Commands Run

```bash
git rev-list --left-right --count origin/main...HEAD
git diff --name-status origin/main...HEAD
git diff --numstat origin/main...HEAD
git diff --numstat
wc -l todos.md
wc -l cortex/core.py
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

## Key Outputs

- Divergence vs `origin/main`: `behind=1 ahead=9`
- Scripted baseline snapshot:
  - `todos.md`: 925 lines
  - checkboxes: 536 total / 253 open / 283 complete
  - `cortex/core.py`: 670 LOC
- Delta summary (`origin/main...HEAD`):
  - runtime (`cortex/`): +715 / -205 (net +510) across 13 files
  - tests (`tests/`): +1733 / -1 (net +1732) across 10 files
  - docs (`docs/` + `README.md` + `todos.md`): +2477 / -34 (net +2443) across 27 files
  - other: +5 / -0 (net +5) across 3 files
- Working-tree delta (uncommitted):
  - runtime (`cortex/`): +160 / -19 (net +141)
  - tests (`tests/`): +155 / -10 (net +145)
  - docs: +311 / -48 (net +263)
  - tools: +0 / -1 (net -1)

Gate results for this packet run:
- `python3 tools/todos_contract_check.py --root .` -> PASS
- `python3 tools/truth_check.py --root .` -> PASS
- `.venv/bin/pytest -q` -> PASS
- `.venv/bin/ruff check cortex tests tools` -> PASS

## File-Level Import Manifest (Keep / Drop-Now / Defer)

### Runtime files (`origin/main...HEAD`)

| Path | Decision | Rationale |
|---|---|---|
| `cortex/blocklist.py` | keep | Required for deterministic tool-policy gate (AW3, KM mission-aligned). |
| `cortex/retry.py` | keep | Required for explicit retry classifier and policy surface (AW2). |
| `cortex/adapters.py` | keep (trim later) | Needed for provider normalization; alias-surface trim is owned by KM-9. |
| `cortex/core.py` | keep (compress later) | Orchestration changes are needed for Aider workflow parity; compression is SC-4/KM-9. |
| `cortex/cli.py` | keep | Exposes governance checks and parity-facing controls used in evidence runs. |
| `cortex/store.py` | keep | Needed for deterministic retry accounting and event persistence hardening. |
| `cortex/genome.py` | keep | Required for config compatibility with added policy options. |
| `cortex/invariants.py` | keep | Required for execution-policy path and invariant workflow parity. |
| `cortex/hooks/_shared.py` + hook wrappers | keep | Deduplicates hook entrypoint handling while preserving command surface. |
| `cortex/repomap.py` | keep (defer trim) | Required for parity evidence continuity; long-tail defaults slated for KM-9 opt-in profile trim. |

### Tests (`origin/main...HEAD`)

| Path set | Decision | Rationale |
|---|---|---|
| `tests/test_blocklist.py` | keep | Proves AW3 deterministic behavior and regressions. |
| `tests/test_retry.py` | keep | Proves AW2 retry classifier and contract behavior. |
| `tests/test_adapters.py` | keep (trim if dead cases) | Validates provider normalization contract; audit for alias overshoot in KM-9. |
| `tests/test_core.py`, `tests/test_cli.py`, `tests/test_store.py`, `tests/test_repomap.py`, `tests/test_invariants.py`, `tests/conftest.py` | keep | Coverage for imported runtime surfaces and parity claims. |

### Tools/docs additions in working tree

| Path | Decision | Rationale |
|---|---|---|
| `tools/todos_contract_check.py` | keep | Mechanical guard against baseline/status drift and completed-section ambiguity. |
| `tests/test_todos_contract_check.py` | keep | Locks tool behavior against regression. |
| `tools/truth_check.py`, `tests/test_truth_check.py` | keep | Truth drift gate for numeric/status claim integrity. |
| `docs/evidence/*` packets | keep | Required audit trail for parity + convergence gates. |

## Must-Keep Runtime Surfaces

- Adapter normalization boundary (`adapters.py`) with explicit provider contract.
- Retry classification policy (`retry.py`) and core integration.
- Deterministic tool blocklist enforcement (`blocklist.py`).
- Store persistence and retry accounting hardening (`store.py`).
- Hook shared runner (`hooks/_shared.py`) preserving CLI/module integration surface.

## Drop/Defer Surfaces

- Defer alias breadth trimming in `adapters.py` to `SC-4` (`KM-9` owner).
- Defer default language/suffix breadth trimming in `repomap.py` to `SC-4` (`KM-9` owner).
- Defer any non-critical docs polishing not tied to active SC/KM gates.

## Risks Addressed in SC-0

- `R-DOC-1` (evidence/status drift): baseline and contract checks now mechanical.
- `R-ARC-1` (growth drift): explicit keep/drop/defer manifest established before import/compression phases.

## Unresolved Risks After SC-0

- `R-STOP-1`, `R-SEC-1`, `R-SQL-1`, `R-FND-1`, `R-GRV-1`, `R-ARC-1` remain open and are handled by `SC-2`, `SC-3`, and `SC-4`.

## Rollback Procedure

If this SC-0 batch must be reverted:

```bash
git restore --staged --worktree todos.md docs/evidence/convergence/sc0-baseline-lock.md tools/todos_contract_check.py tests/test_todos_contract_check.py
```

Rollback verification result:
- Verified rollback target list with `git status --short` before and after gate runs; no untracked risk outside intended batch.
