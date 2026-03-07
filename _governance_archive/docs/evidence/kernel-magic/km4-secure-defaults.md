# KM-4 Secure-by-Default Execution Profile

Date: 2026-03-01
Status: PASS

## Scope

Implemented and verified:
- `cortex init` starter profile defaults to untrusted container execution.
- `project.trust_profile='untrusted'` with `invariants.execution_mode='host'` is a hard error in runtime checks.
- Trusted-host migration path remains available with explicit host-risk warning.

## Implementation

Config/runtime changes:
- `cortex/genome.py`
  - Adds `project.trust_profile` (`trusted` | `untrusted`, validated).
- `cortex/cli.py`
  - Starter config defaults:
    - `project.trust_profile = "untrusted"`
    - `invariants.execution_mode = "container"`
  - `cortex check` hard-errors untrusted+host.
  - Trusted-host path remains warning-only.
- `cortex/invariants.py`
  - Runtime preflight blocks host invariant execution for untrusted profile and records deterministic error result.
- `cortex/core.py`
  - Passes trust profile into invariant runner.

## Verification Commands

```bash
.venv/bin/pytest -q tests/test_cli.py::test_init_creates_turnkey_files tests/test_cli.py::test_check_errors_when_untrusted_profile_uses_host_execution_mode tests/test_invariants.py::test_runner_blocks_host_mode_for_untrusted_profile tests/test_genome.py::test_loads_project_trust_profile_with_validation
```

Result:
- PASS (`4 passed`)

Starter default spot-check:
```bash
# generated cortex.toml contains:
# trust_profile = "untrusted"
# execution_mode = "container"
```

## Acceptance Matrix

Measured outcomes on a temporary test workspace:
- trusted-host: PASS (warnings only)
- untrusted-host: BLOCK (hard error)
- untrusted-container: PASS (warnings only when container engine missing)

## Migration Path

Explicit migration remains supported:
- Set `project.trust_profile = "trusted"` to allow host execution in trusted repos.
- Keep warning visibility for host-mode risk.

## Gates

```bash
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

Result:
- PASS

