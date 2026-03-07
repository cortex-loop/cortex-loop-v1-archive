# NQ-8b PR-7 Observability/SLO Instrumentation

Status: PASS
Policy-ID: NQ8B-PR7-SLO-INSTRUMENTATION-V1

## Scope

Close `NQ-8b` from active queue by delivering:
- automatic cross-project version/schema drift detection,
- a locked PR-7 SLO command path,
- evidence + mechanical drift guard coverage.

Out of scope:
- runtime behavior changes under `cortex/`,
- PR-7 reliability/performance/onboarding/security SLO tracks.

## Implementation

1. Added deterministic checker:
- `tools/fleet_slo_check.py`
  - validates fleet JSON structure,
  - enforces minimum project count (`--min-projects`, default `2`),
  - fails on `cortex_version` drift,
  - fails on `config_schema_version` drift.

2. Added focused test coverage:
- `tests/test_fleet_slo_check.py`
  - pass case (uniform version/schema),
  - fail cases (version drift, schema drift, missing projects, invalid minimum, insufficient projects).

3. Locked command path + observability evidence:
- `docs/FLEET_OPERATIONS.md` now defines the exact command path using `tools/fleet_slo_check.py`.
- `docs/evidence/public-ready/pr7-observability-slo-baseline.md` upgraded to `Status: PASS` with `Policy-ID: PR7-OBSERVABILITY-SLO-V2`.

4. Mechanical anti-drift guard:
- `tools/status_contract.py` claim `pr7_observability_slo_instrumented` enforces:
  - `NQ-8b` complete in `todos.md`,
  - observability SLO checked complete,
  - locked command path present,
  - PR-7 packet `PASS` with expected policy token,
  - no fallback to `Status: PARTIAL`.

## Runtime Delta

- Runtime files touched in `cortex/`: `0`
- Runtime LOC delta in `cortex/`: `0`

## Diff Summary (`git diff --numstat`)

- `docs/FLEET_OPERATIONS.md`: `+18/-2`
- `docs/evidence/public-ready/pr7-observability-slo-baseline.md`: `+25/-37`
- `tools/fleet_slo_check.py`: `new`
- `tests/test_fleet_slo_check.py`: `new`
- `tools/status_contract.py`: `+47/-0`
- `tests/status_doc_fixtures.py`: `+25/-0`
- `tests/test_status_contract.py`: `+36/-0`
- `tests/test_status_consistency_check.py`: `+17/-0`
- `todos.md`: `+8/-7`
- `docs/evidence/kernel-magic/km8-truth-automation.md`: `+2/-2`

## Gate Transcript

Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.

Focused:
- `.venv/bin/pytest -q tests/test_fleet_slo_check.py tests/test_status_contract.py tests/test_status_consistency_check.py tests/test_truth_check.py` -> pass

Maintainer gates:
- `python3 tools/status_consistency_check.py --root .` -> pass
- `python3 tools/truth_check.py --root .` -> pass
- `python3 tools/todos_contract_check.py --root .` -> pass

Full:
- `.venv/bin/pytest -q` -> pass
- `.venv/bin/ruff check cortex tests tools` -> pass

## Rollback

```bash
git restore docs/FLEET_OPERATIONS.md docs/evidence/public-ready/pr7-observability-slo-baseline.md \
  docs/evidence/kernel-magic/km8-truth-automation.md todos.md tools/status_contract.py \
  tests/status_doc_fixtures.py tests/test_status_contract.py tests/test_status_consistency_check.py
rm -f tools/fleet_slo_check.py tests/test_fleet_slo_check.py docs/evidence/kernel-magic/nq8b-pr7-slo-instrumentation.md
```

Re-verify:
- `python3 tools/status_consistency_check.py --root .`
- `python3 tools/truth_check.py --root .`
- `python3 tools/todos_contract_check.py --root .`

## Anti-Theatre Recheck

- `PASS_1_BUILDER`: shipped one small checker + tests + command path docs.
- `BREATHER`: verified no `cortex/` runtime files were touched.
- `PASS_2_SENIOR`: preferred a deterministic parser over ad-hoc JSON reading in docs.
- `PASS_3_DESTRUCTION`: removed open/partial framing in PR-7 observability packet and replaced with mechanical closure.
