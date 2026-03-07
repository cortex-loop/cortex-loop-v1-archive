# KM-7 Graveyard Quality Thresholds

Date: 2026-03-01
Status: PASS

## Scope

Implemented and verified:
- Benchmark fixture set for graveyard quality regression testing.
- Locked false-negative / false-positive thresholds.
- Deterministic regression gate test that fails on drift.

## Implementation

- `tests/test_graveyard.py`
  - Added `test_graveyard_quality_threshold_regression_gate`.
  - Fixture corpus includes 5 positive and 5 negative benchmark queries.
  - Thresholds enforced in test:
    - `FN <= 0.20`
    - `FP <= 0.20`

## Verification Commands

```bash
.venv/bin/pytest -q tests/test_graveyard.py::test_graveyard_quality_threshold_regression_gate
```

Result:
- PASS

Observed benchmark rates (reproduction script):
- `fn_rate = 0.00`
- `fp_rate = 0.00`

Regression gate behavior:
- Any future drift above thresholds fails CI.

## Gates

```bash
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```

Result:
- PASS

