# KM-6 Foundation Resilience

Date: 2026-03-01
Status: PASS

## Scope

Implemented and verified:
- Graceful degradation when git is unavailable.
- Hard timeout for git churn subprocess path (`git_timeout_ms`, default `1500ms`).
- Advisory-only behavior preserved (`git_available=false`, no hard crash).
- One-churn-scan-per-session behavior remains enforced via session snapshot reuse.

## Implementation

- `cortex/genome.py`
  - Adds `[foundation].git_timeout_ms` (default `1500`, validated >= 1).
- `cortex/foundation.py`
  - `_is_git_repo` handles `FileNotFoundError` and `TimeoutExpired` deterministically.
  - `_collect_churn_counts` uses bounded timeout and returns advisory warning strings instead of raising.
  - Timeout/missing-git paths return `git_available=false` with warning-only behavior.
- `cortex/cli.py` + `examples/cortex.toml`
  - Starter/example include `git_timeout_ms = 1500`.

## Verification Commands

```bash
.venv/bin/pytest -q \
  tests/test_foundation.py \
  tests/test_core.py::test_pre_tool_use_reuses_session_start_foundation_snapshot
```

Result:
- PASS (`6 passed` from foundation/core subset)

## Acceptance Notes

- Missing git binary path: advisory warning, `git_available=false`, no exception.
- Timeout path: advisory warning includes timeout budget, `git_available=false`, no exception.
- SessionStart snapshot is reused in PreToolUse; extra churn scans are not triggered per tool event.

## Gates

```bash
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

Result:
- PASS

