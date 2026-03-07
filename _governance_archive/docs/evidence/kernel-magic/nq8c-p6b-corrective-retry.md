# NQ-8c P6-B Corrective Retry Hardening

Status: PASS
Policy-ID: NQ8C-P6B-CORRECTIVE-RETRY-V1

## Scope

Close `NQ-8c` by shipping the smallest runtime hardening needed for SWE-agent ACI primitive extraction:
- keep bounded corrective retry behavior,
- make hard-gate failures terminal by policy,
- remove test-only retry scaffolding from runtime,
- preserve hook contract shape and deterministic store-backed budget behavior.

Out of scope:
- any new subsystem or dependency,
- any runtime behavior change outside retry envelope/classification.

## Baseline for this closure run

- `git diff --numstat` (start): only planning docs were dirty (`todos.md`, `km8-truth-automation.md`).
- Runtime LOC snapshot (start):
  - `cortex/retry.py`: `76`
  - `cortex/core.py`: `580`
  - total: `656`
- Retry import trace (start) still showed test-only APIs in runtime:
  - `cortex/retry.py` included `RetryBudget` + `evaluate_retry`,
  - `tests/test_retry.py` imported and unit-tested those APIs.

## Implementation

1. Runtime minification in `cortex/retry.py`:
- removed `RetryBudget`,
- removed `evaluate_retry`,
- retained only runtime surface:
  - `RETRYABLE_STATUSES`,
  - `NON_RETRYABLE_REASONS`,
  - `FailureVerdict`,
  - `RetryVerdict`,
  - `classify_failure`.

2. Retry taxonomy tightening:
- corrective retry class (`corrective_retryable`) for recognized corrective failures,
- terminal class (`terminal_hard_gate`) for hard-gate/policy/security failures and explicit unknown reason labels.

3. Core envelope hardening in `cortex/core.py`:
- `PostToolUse.retry` now includes `failure_class`:
  - `corrective_retryable` or `terminal_hard_gate`.
- hard-stop failures remain `proceed=false`.

4. Test realignment:
- removed tests tied to deleted runtime APIs,
- kept + expanded classifier + kernel integration tests,
- added hook-level terminal hard-stop assertion.

## Runtime Delta

- Runtime files touched:
  - `cortex/retry.py`
  - `cortex/core.py`
- Runtime `git diff --numstat`:
  - `cortex/core.py`: `+8 / -14`
  - `cortex/retry.py`: `+30 / -50`
- Formula:
  - `runtime_net = (8 + 30) - (14 + 50) = -26`
- Runtime LOC snapshot (end):
  - `cortex/retry.py`: `56`
  - `cortex/core.py`: `574`
  - total: `630`

## Corrective-Retry Proof Metrics

- Corrective retry allowed in fixture paths: pass.
  - tool-error/timeout/shape/format fixtures produce `failure_class=corrective_retryable`.
- Hard-gate false-retry rate in explicit fixtures: `0`.
  - hard-gate fixtures assert `should_retry=false`, `hard_stop=true`, `proceed=false`.
- Terminal-block behavior in explicit hard-gate fixtures: pass.
  - policy/security/gate reasons remain terminal and do not consume retry budget.

## Post-Audit Hardening (S-tier closure)

1. Retry classifier determinism hardened:
- removed substring-based reason aliasing paths that caused false positives,
- added boundary-safe canonicalization paths so corrective aliases only map on valid token forms.

2. Explicit false-positive regressions locked by tests:
- `information_missing` remains terminal (no accidental `format_error` mapping),
- `rearrange_indexes` remains terminal (no accidental `range_error` mapping).

3. Event/response parity closed:
- `PostToolUse.retry.failure_class` remains present,
- `RetryConsume` event payload now also records `failure_class`, making retry audits deterministic across response and persisted event streams.

## Gate Transcript

Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.

Focused:
- `.venv/bin/pytest -q tests/test_retry.py tests/test_core.py tests/test_hooks.py tests/test_store.py` -> pass

Maintainer gates:
- `python3 tools/status_consistency_check.py --root .` -> pass
- `python3 tools/truth_check.py --root .` -> pass
- `python3 tools/todos_contract_check.py --root .` -> pass

Full:
- `.venv/bin/pytest -q` -> pass
- `.venv/bin/ruff check cortex tests tools` -> pass

Verification trace:
- `rg -n "from \\.retry import|RetryBudget|evaluate_retry|RetryVerdict|classify_failure" cortex tests`
  - no runtime references to removed APIs remain.

## Rollback

```bash
git restore cortex/core.py cortex/retry.py tests/test_hooks.py tests/test_retry.py todos.md docs/evidence/kernel-magic/km8-truth-automation.md
rm -f docs/evidence/kernel-magic/nq8c-p6b-corrective-retry.md
```

Re-verify:
- `.venv/bin/pytest -q tests/test_retry.py tests/test_core.py tests/test_hooks.py tests/test_store.py`
- `python3 tools/status_consistency_check.py --root .`
- `python3 tools/truth_check.py --root .`
- `python3 tools/todos_contract_check.py --root .`

## Anti-Theatre Recheck

- `PASS_1_BUILDER`: cut test-only retry APIs from runtime and tightened retry envelope with one new field.
- `BREATHER`: runtime net is negative (`-26`) and no new dependency/subsystem was introduced.
- `PASS_2_SENIOR`: explicit unknown-reason fail-closed behavior avoids broad auto-retry drift.
- `PASS_3_DESTRUCTION`: removed `RetryBudget`/`evaluate_retry` from runtime instead of preserving dead compatibility.
