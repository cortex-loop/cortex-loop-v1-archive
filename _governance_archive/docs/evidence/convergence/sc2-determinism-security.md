# SC-2 Determinism + Security Hardening

Date: 2026-03-01
Status: PASS

## Scope

Completed in this phase:
- `KM-3` stop-source provenance and strict fallback rejection.
- `KM-4` secure-by-default execution profile (`untrusted` + container default, host block for untrusted).
- `KM-5` SQLite support envelope with measured thresholds and escalation policy.

## Commands Run

```bash
# KM-3 focused checks
.venv/bin/pytest -q \
  tests/test_stop_contract.py \
  tests/test_core.py::test_on_stop_rejects_message_fallback_in_strict_mode_even_without_structured_requirement \
  tests/test_core.py::test_on_stop_parses_requirement_audit_from_cortex_stop_json

# KM-4 focused checks
.venv/bin/pytest -q \
  tests/test_cli.py::test_init_creates_turnkey_files \
  tests/test_cli.py::test_check_errors_when_untrusted_profile_uses_host_execution_mode \
  tests/test_invariants.py::test_runner_blocks_host_mode_for_untrusted_profile \
  tests/test_genome.py::test_loads_project_trust_profile_with_validation

# KM-5 focused checks
.venv/bin/pytest -q -s \
  tests/test_store.py::test_stress_write_latency_p95 \
  tests/test_store.py::test_stress_mixed_operations_contention \
  tests/test_store.py::test_retry_slot_atomicity_threaded \
  tests/test_store.py::test_retry_slot_atomicity_multiprocess \
  tests/test_store.py::test_run_write_retries_lock_errors

# program gates
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

## Results

- Stop source is persisted and surfaced (`native`, `payload.cortex_stop`, `message_fallback`).
- Strict mode rejects message-fallback stop payloads deterministically.
- Init defaults to untrusted/container profile.
- Untrusted + host execution now fails in check/runtime paths.
- SQLite stress envelope remained within threshold in this run:
  - median `0.3ms`, p95 `11.5ms`, p99 `64.5ms`
  - mixed-op p95 `10.5ms`

## Risk Mapping

- `R-STOP-1`: addressed by KM-3.
- `R-SEC-1`: addressed by KM-4.
- `R-SQL-1`: addressed by KM-5.

## Unresolved Risks

- `R-FND-1` and `R-GRV-1` remain for `SC-3`.
- `R-ARC-1` compression target remains for `SC-4`.

## Rollback Procedure

```bash
git restore --staged --worktree \
  cortex/stop_contract.py cortex/core.py \
  cortex/genome.py cortex/invariants.py cortex/cli.py \
  tests/test_stop_contract.py tests/test_core.py tests/test_cli.py tests/test_invariants.py tests/test_genome.py tests/test_integration.py \
  docs/SECURE_DEFAULTS.md docs/SQLITE_SUPPORT_ENVELOPE.md \
  docs/evidence/kernel-magic/km3-stop-source-robustness.md \
  docs/evidence/kernel-magic/km4-secure-defaults.md \
  docs/evidence/kernel-magic/km5-sqlite-envelope.md \
  docs/evidence/convergence/sc2-determinism-security.md \
  todos.md docs/evidence/kernel-magic/km8-truth-automation.md
```

