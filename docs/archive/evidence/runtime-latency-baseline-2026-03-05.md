# Runtime Latency Baseline (2026-03-05)

Historical evidence only; active authority is current tests and active docs.

## Environment

- Host: macOS (local developer workstation)
- Python: `./.venv/bin/python`
- Repo: `cortex-loop`
- Network: none (all measurements local, no model API calls)

## Method

All timings use wall-clock measurement via `time.perf_counter`.

1. In-process kernel dispatch:
   - `CortexKernel(..., adapter=GenericAdapter())`
   - Events: `pre_tool_use`, `post_tool_use`, `stop(pass)`
   - Warmup: one call/event
   - Samples: 300/event
2. Subprocess bridge path:
   - `python -m cortex_ops_cli.gemini_hooks <Event> --root <tmp_root>`
   - Events: `SessionStart`, `BeforeTool`, `AfterTool`, `BeforeAgent`, `AfterAgent(pass)`
   - Warmup: one call before sampling
   - Samples: 20-40/event
3. Store contention references:
   - Existing stress tests in `tests/test_store.py`

## Observed baseline

### In-process kernel dispatch

- `pre_tool_use`: median 2.408ms, p95 3.526ms, p99 4.962ms
- `post_tool_use`: median 2.310ms, p95 3.231ms, p99 6.194ms
- `stop(pass)`: median 10.908ms, p95 16.214ms, p99 27.995ms

### Subprocess bridge path

- `SessionStart`: median 115.3ms, p95 127.5ms
- `BeforeTool`: median 83.6ms, p95 101.9ms
- `AfterTool`: median 86.9ms, p95 95.6ms
- `BeforeAgent`: median 69.8ms, p95 71.9ms, p99 72.2ms
- `AfterAgent(pass)`: median 82.5ms, p95 86.0ms, p99 89.5ms

### Store contention references

- `tests/test_store.py::test_stress_write_latency_p95`: median 0.4ms, p95 10.4ms, p99 41.8ms
- `tests/test_store.py::test_stress_mixed_operations_contention`: p95 10.1ms

## Reproduction commands

```bash
# full runtime-latency regression suite (prints p50/p95/p99)
./.venv/bin/pytest -q -s tests/test_runtime_latency_regression.py

# store contention latency references
./.venv/bin/pytest -q -s \
  tests/test_store.py::test_stress_write_latency_p95 \
  tests/test_store.py::test_stress_mixed_operations_contention
```

