# KM-5 SQLite Envelope Lock

Date: 2026-03-01
Status: PASS

## Scope

Implemented and verified:
- Published explicit SQLite support envelope with measurable thresholds.
- Stress probes for write latency and contention behavior are in place.
- Escalation policy is documented and evidence-gated.

Primary envelope doc:
- `docs/SQLITE_SUPPORT_ENVELOPE.md`

## Verification Commands

```bash
.venv/bin/pytest -q -s \
  tests/test_store.py::test_stress_write_latency_p95 \
  tests/test_store.py::test_stress_mixed_operations_contention \
  tests/test_store.py::test_retry_slot_atomicity_threaded \
  tests/test_store.py::test_retry_slot_atomicity_multiprocess \
  tests/test_store.py::test_run_write_retries_lock_errors
```

Result:
- PASS (`5 passed`)

Observed metrics:
- `stress_latency`: median `0.3ms`, p95 `11.5ms`, p99 `64.5ms`
- `mixed_ops`: p95 `10.5ms` (50 events, 50 graveyard inserts, 50 invariant inserts)
- retry atomicity: hard cap maintained under threaded and multiprocess contention

## Threshold Evaluation

- p95 write latency `< 500ms`: PASS
- lock failure rate (unhandled lock errors) in stress probes: PASS (`0`)
- lock retry behavior deterministic on lock errors: PASS

## Staged Escalation Policy

Defined and locked in `docs/SQLITE_SUPPORT_ENVELOPE.md`:
1. Retry/backoff tuning.
2. Optional single-writer queue adapter.
3. External adapter only with evidence-backed threshold breach.

## Gates

```bash
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

Result:
- PASS

