# Evidence Packet: AW-2 — ACI Retry Loop (Minimal Kernel-Fit)

## Task scope

- AW step: `AW-2`
- Objective: Add bounded retry semantics for retryable tool failures, enforce hard-stop on non-retryable policy failures, and prove deterministic budget behavior.

## Files changed

| File | +lines | -lines | Purpose |
|------|--------|--------|---------|
| `cortex/core.py` | 43 | 2 | Integrate retry evaluation in `on_post_tool_use`, include retry decision payload, and block progression on hard-stop failures. |
| `cortex/genome.py` | 9 | 0 | Add `RetryConfig` and loader so retry behavior is explicitly configurable via genome. |
| `cortex/retry.py` | 138 | 0 | Isolate retry classification + budget logic in one deterministic module with no external deps. |
| `tests/conftest.py` | 4 | 0 | Add retry config section to shared test genome fixture. |
| `tests/test_retry.py` | 290 | 0 | Add unit and integration tests for classification, budget enforcement, and kernel behavior under retry/hard-stop paths. |

## `git diff --numstat`

```
43	2	cortex/core.py
9	0	cortex/genome.py
138	0	cortex/retry.py
4	0	tests/conftest.py
290	0	tests/test_retry.py
```

## Focused tests run

```
$ .venv/bin/pytest -q tests/test_retry.py
.....................................                                    [100%]
37 passed in 0.39s
```

## Full regression run

### pytest -q

```
$ .venv/bin/pytest -q
........................................................................ [ 29%]
........................................................................ [ 58%]
........................................................................ [ 87%]
..............................                                           [100%]
246 passed in 2.85s
```

### ruff check cortex tests

```
$ .venv/bin/ruff check cortex tests
All checks passed!
```

## Behavior outcome

`PostToolUse` now returns a deterministic `retry` envelope when a tool failure occurs:
- Retryable failures (`error|failed|fail` without protected failure reasons) consume per-session retry budget and return `should_retry=true` while budget remains.
- Non-retryable failures (`invariant_violation`, `policy_violation`, `challenge_failure`, `permission_denied`, `authentication_failure`, `stop_gate_failure`) return `hard_stop=true`, set `proceed=false`, and do not consume retry budget.
- Budget exhaustion returns `should_retry=false`, `budget_exhausted=true`, and preserves deterministic warning output.

Retry state is isolated per session id and configured from `cortex.toml` (`[retry] enabled/max_retries`).

## Runtime LOC justification

- `cortex/retry.py` exists to keep policy classification and budget math out of the kernel; this reduces branching in `core.py` and localizes future changes to one contract surface.
- `cortex/core.py` only wires retry verdicts into existing post-tool flow (event logging unchanged, graveyard logic unchanged).
- `cortex/genome.py` change is minimal schema plumbing for explicit config.

Given AW-2 requirements (retryable vs non-retryable policy + budget determinism), this is the smallest separable runtime surface that keeps kernel complexity bounded.

## Status drift check

- `todos.md`: unchanged
- `docs/SHARE_STATUS.md`: unchanged
- `README.md`: unchanged

## Residual risks

- Failure classification is rule-based and currently keyed by known reason strings; upstream providers introducing new reason labels will default to retryable behavior until mapped.
- Retry semantics are currently enforced at hook level only; provider-native retry orchestration may still run independently.

## Sprint 4 audit

> "make sure that sprint four was implemented in full. does it take into account the bigger picture and what needs to be done? will it result in the most minified and optimal code big picture? is it and least brittle as possible?"

Yes for AW-2 scope. The implementation is narrow, deterministic, and test-backed. It adds no new dependency and no broad framework abstraction. The retry policy is explicit and constrained to `post_tool_use`, which matches the current kernel architecture and avoids cross-hook side effects. Main brittleness risk is unknown failure-reason vocabulary; this is tracked as a residual risk and covered by deterministic fallback behavior.

## Provenance

Raw artifacts path: `.cortex/integration-runs/aw2-retry-loop/`

Checksum reference:

```
04f411786a1beb3a5675f6c7b6c36c9fab9ca47c54afe49d593c57dd90f875de  changed-files.txt
25bf0cc06bdb22b299fc39a5bd83b2dab41c9186406b25125eb46adcf32d62c2  diff-numstat.txt
843c4a3d30a4eb34f4ebf2c948b630a0d24fa0b9394af0368c1225174f0d25cd  pytest-focused.txt
8faf702a187dd6a908e4f4689af54c54679ea233caac2ca18cef172ee02bb799  pytest.txt
82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18  ruff.txt
```

## Decision

`pass`
