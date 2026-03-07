# KM-3 Stop Source Robustness

Date: 2026-03-01
Status: PASS

## Scope

Implemented and verified:
- Explicit stop-source provenance persisted for every stop decision.
- Strict-mode rejection of `message_fallback` stop source.
- Advisory-mode behavior remains explicit and supported.

## Implementation

Runtime contract updates:
- `cortex/stop_contract.py`
  - Adds `stop_source` to `StopContract` with enum values:
    - `native`
    - `payload.cortex_stop`
    - `message_fallback`
- `cortex/core.py`
  - Persists `stop_source` in session stop metadata.
  - In strict mode, sets contract violation when `stop_source == "message_fallback"`.
  - Returns `stop_source` in hook response.

## Verification Commands

```bash
.venv/bin/pytest -q tests/test_stop_contract.py tests/test_core.py::test_on_stop_rejects_message_fallback_in_strict_mode_even_without_structured_requirement tests/test_core.py::test_on_stop_parses_requirement_audit_from_cortex_stop_json
```

Result:
- PASS (`7 passed` in this focused run)

## Deterministic Outcomes

- Strict-mode fallback rejection:
  - `tests/test_core.py::test_on_stop_rejects_message_fallback_in_strict_mode_even_without_structured_requirement`
  - Outcome: `failed_stop_contract`, `recommend_revert=true`, `stop_source=message_fallback`.
- Structured-required strict-mode fallback rejection:
  - `tests/test_core.py::test_on_stop_trailer_only_blocked_when_structured_stop_required_in_strict_mode`
  - Outcome: `failed_stop_contract`, `stop_source=message_fallback`.
- Advisory fallback behavior remains explicit:
  - `tests/test_core.py::test_on_stop_parses_requirement_audit_from_cortex_stop_json`
  - Outcome: advisory path accepts parsed trailer fields when fallback is enabled.

## Fallback-Rate Reporting (strict target)

Strict-run acceptance target: `message_fallback = 0`.

Measured from strict fallback fixtures in this packet:
- strict fallback attempts: 2
- strict fallback accepted: 0
- strict fallback acceptance rate: `0.00`

## Gates

```bash
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

Result:
- PASS

