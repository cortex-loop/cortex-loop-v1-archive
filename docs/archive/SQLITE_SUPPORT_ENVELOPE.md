Historical context; not active authority.

# SQLite Support Envelope

## Scope

This document defines the supported operating envelope for Cortex's built-in SQLite store (`cortex/store.py`).

It is a deterministic baseline for single-agent and low-parallel hook execution. It is not a swarm-grade event bus.

## Supported Envelope

### Supported
- Sequential and low-parallel hook execution.
- Single workspace database (`.cortex/cortex.db`).
- Typical writer contention up to 8 concurrent workers.

### Not supported as primary mode
- High fan-out multi-agent swarms with sustained write contention.
- Cross-host concurrent writers on shared filesystems.

## Runtime Contracts

Store retry/backoff controls:
- `lock_retry_attempts` (default `3`)
- `lock_retry_backoff_ms` (default `25`)
- `busy_timeout_ms` (default `5000`)

Deterministic lock handling:
- Lock-related `sqlite3.OperationalError` is retried with bounded exponential backoff.
- Non-lock `sqlite3.OperationalError` fails immediately.

## Measured Acceptance Thresholds

From `tests/test_store.py` stress probes:
- p95 write latency under 8-thread contention: `< 500ms`
- lock failure rate in stress probes: `0` unhandled lock failures
- retry budget atomicity: hard cap preserved under threaded and multiprocess contention

## Escalation Policy

Escalate only if envelope thresholds are violated in reproducible runs:
1. Tune retry/backoff and busy timeout within SQLite mode.
2. Add optional single-writer queue adapter for high-contention local workflows.
3. Move to external adapter/store only if (1) and (2) cannot restore thresholds.

Any escalation proposal must include:
- exact command list
- measured metrics
- failure reproduction steps
