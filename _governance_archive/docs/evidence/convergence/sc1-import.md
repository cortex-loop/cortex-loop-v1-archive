# SC-1 Surgical Runtime Import

Date: 2026-03-01
Status: PASS (scope-constrained import set validated)

## Commands Run

```bash
git rev-list --left-right --count origin/main...HEAD
git diff --name-status origin/main...HEAD
git diff --numstat origin/main...HEAD
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

## Import Scope Decision

Approved runtime import set (from SC-0 keep-list):
- `cortex/adapters.py`
- `cortex/blocklist.py`
- `cortex/cli.py`
- `cortex/core.py`
- `cortex/genome.py`
- `cortex/hooks/_shared.py`
- `cortex/hooks/post_tool_use.py`
- `cortex/hooks/pre_tool_use.py`
- `cortex/hooks/session_start.py`
- `cortex/hooks/stop.py`
- `cortex/invariants.py`
- `cortex/repomap.py`
- `cortex/retry.py`
- `cortex/store.py` (approved but not changed in committed convergence range)

Observed runtime files changed in `origin/main...HEAD`:
- Exactly 13 files, all inside approved runtime set.
- Unapproved runtime files: none.

Runtime import validation:
- `extra_runtime=[]`
- `approved_runtime_not_changed=['cortex/store.py']`

Interpretation:
- Import set is minimal and constrained to approved surfaces.
- No speculative runtime expansion exists in the committed convergence range.

## Test Import Scope Validation

Approved test set (SC-0):
- `tests/conftest.py`
- `tests/test_adapters.py`
- `tests/test_blocklist.py`
- `tests/test_cli.py`
- `tests/test_core.py`
- `tests/test_genome.py`
- `tests/test_invariants.py`
- `tests/test_repomap.py`
- `tests/test_retry.py`
- `tests/test_store.py`

Observed test files changed in `origin/main...HEAD`:
- Exactly 10 files, all inside approved test set.
- Unapproved test files: none.

Test import validation:
- `extra_tests=[]`

Interpretation:
- Imported tests are direct coverage for imported runtime surfaces.
- No speculative test track was added in the committed convergence range.

## Delta Summary (`origin/main...HEAD`)

- Runtime (`cortex/`): +715 / -205 (net +510) across 13 files
- Tests (`tests/`): +1733 / -1 (net +1732) across 10 files
- Docs (`docs/` + `README.md` + `todos.md`): +2477 / -34 (net +2443)
- Other: +5 / -0 (net +5)

## Branch Hygiene Snapshot

- Divergence from `origin/main`: `behind=1 ahead=9`
- SC-1 validates selective import scope and test linkage.
- Final rebase/sync remains a hard requirement before release/merge gates (`SC-5`).

## Gate Results for Packet

- `python3 tools/todos_contract_check.py --root .` -> PASS
- `python3 tools/truth_check.py --root .` -> PASS
- `.venv/bin/pytest -q` -> PASS
- `.venv/bin/ruff check cortex tests tools` -> PASS

## Risks Addressed

- `R-ARC-1` (kernel growth/sprawl): import scope constrained to approved runtime surfaces only.
- `R-DOC-1` (status/evidence drift): packet is command-backed and gate-validated.

## Unresolved Risks

- `R-STOP-1`, `R-SEC-1`, `R-SQL-1` (owned by `SC-2`/`KM-3..5`)
- `R-FND-1`, `R-GRV-1` (owned by `SC-3`/`KM-6..7`)
- Core compression target (`R-ARC-1` residual) remains open for `SC-4`/`KM-9`

## Rollback Procedure

If SC-1 packet/status changes must be reverted:

```bash
git restore --staged --worktree docs/evidence/convergence/sc1-import.md todos.md docs/evidence/kernel-magic/km8-truth-automation.md
```

Rollback verification:
- Re-run gates:
  - `python3 tools/todos_contract_check.py --root .`
  - `python3 tools/truth_check.py --root .`
  - `.venv/bin/pytest -q`
  - `.venv/bin/ruff check cortex tests tools`

