# SC-3 Stability / Resilience Hardening

Date: 2026-03-01
Status: PASS

## Scope

Completed in this phase:
- `KM-6` foundation resilience guarantees.
- `KM-7` graveyard quality thresholds and regression gate.

## Commands Run

```bash
# KM-6
.venv/bin/pytest -q \
  tests/test_foundation.py \
  tests/test_core.py::test_pre_tool_use_reuses_session_start_foundation_snapshot

# KM-7
.venv/bin/pytest -q \
  tests/test_graveyard.py::test_graveyard_quality_threshold_regression_gate

# program gates
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

## Results

- Foundation analyzer now degrades safely on:
  - missing git binary
  - git detection timeout
  - churn scan timeout
- Timeout budget is explicit and bounded (`git_timeout_ms = 1500` default).
- SessionStart foundation snapshot reuse remains intact (no repeated churn scans per PreToolUse when snapshot exists).
- Graveyard benchmark regression gate enforces:
  - `FN <= 0.20`
  - `FP <= 0.20`
- Current benchmark rates in packet run:
  - `FN = 0.00`
  - `FP = 0.00`

## Risk Mapping

- `R-FND-1`: addressed by KM-6.
- `R-GRV-1`: addressed by KM-7.

## Unresolved Risks

- `R-ARC-1` compression target remains for `SC-4` / `KM-9`.

## Rollback Procedure

```bash
git restore --staged --worktree \
  cortex/foundation.py cortex/genome.py cortex/cli.py examples/cortex.toml \
  tests/test_foundation.py tests/test_genome.py tests/test_graveyard.py \
  docs/evidence/kernel-magic/km6-foundation-resilience.md \
  docs/evidence/kernel-magic/km7-graveyard-quality.md \
  docs/evidence/convergence/sc3-stability.md \
  docs/SQLITE_SUPPORT_ENVELOPE.md \
  todos.md docs/evidence/kernel-magic/km8-truth-automation.md
```

