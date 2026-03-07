# KM-2 Retry Atomicity

## Scope delivered

- Retry budget authority moved from event counting to atomic store consume:
  - `SQLiteStore.consume_retry_slot(session_id, max_retries=...)`
- Kernel retry decisions now use atomic consume results directly.
- `RetryConsume` event is audit-only metadata (`consumed` vs `rejected`); no budget logic reads it.

## Verification

- `tests/test_store.py::test_retry_slot_atomicity_threaded`
- `tests/test_store.py::test_retry_slot_atomicity_multiprocess`
- `tests/test_hooks.py::test_post_tool_use_retry_budget_persists_across_hook_invocations`

Acceptance invariant:
- With `max_retries=3`, concurrent consume attempts allow at most 3 retries.

Validated in the current full run:

```
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```
