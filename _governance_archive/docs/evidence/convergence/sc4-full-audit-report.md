# SC4 Full Audit Report

Date: 2026-03-02  
Commit baseline: `10e28d5`

## 1) Scope + baseline metrics

Audited scope: 32 modified tracked files (runtime, tests, docs/evidence, planning, hygiene tooling).

Baseline command results:
- `git diff --numstat`: `+1103 / -305` (net `+798`)
- `cortex/` runtime delta: `+390 / -208` (net `+182`)
- `tests/` delta: `+390 / -45` (net `+345`)
- `core.py` LOC: `580`
- `python3 tools/todos_contract_check.py --root .`: pass
- `python3 tools/truth_check.py --root .`: pass
- `.venv/bin/pytest -q`: pass (`332 passed`)
- `.venv/bin/ruff check cortex tests tools`: pass

Phase artifacts:
- `docs/evidence/convergence/sc4-audit-baseline.md`
- `docs/evidence/convergence/sc4-audit-runtime.md`
- `docs/evidence/convergence/sc4-audit-tests.md`
- `docs/evidence/convergence/sc4-audit-docs-truth.md`
- `docs/evidence/convergence/sc4-minification-cutlist.md`

## 2) Findings by severity

### P3 (cleanup)
1. `genome.py` formatting remains highly compressed; readability debt remains.
2. Minor repeated setup scaffolding in `tests/test_cli.py` and strict-stop test setup in `tests/test_core.py`.

## 3) Minification ledger (accepted vs rejected)

Accepted in this phase:
- `_response_path` crash fix in `cortex/core.py` (`Path.is_relative_to` guard).
- Added regression test for external config path handling in `tests/test_core.py`.
- Removed unused `count_events()` from `cortex/store.py`.
- Removed repomap global mutable parser-language profile state by threading request-scoped language maps through parser call paths.
- Added profile-isolation tests (core vs extended attempted counts, concurrent mixed-profile runs).
- Removed repomap global mutable parser cache by threading a request-scoped cache through the parser call chain.
- Added concurrent parser-cache isolation test.
- Removed fail-open trust-profile handling in CLI check path; invalid raw token is now explicit error and untrusted-safe.
- Corrected stale baseline wording in `todos.md`.

Rejected/deferred with rationale:
- Adapter/runtime core behavior cuts that would alter contracts without dedicated fix pass.
- Any line reduction that weakens deterministic policy gates.

Ready cut candidates (next pass):
- `genome.py` readability-only formatting debt (not runtime risk, no contract impact).

## 4) Bug-risk matrix

| Risk surface | Current status | Coverage status | Residual risk |
|---|---|---|---|
| Stop contract source semantics (`stop_source`) | Implemented | `tests/test_stop_contract.py`, `tests/test_core.py` | Low |
| Strict mode message-fallback rejection | Implemented | `tests/test_core.py` | Low |
| Untrusted host invariant execution block | Implemented | `tests/test_cli.py`, `tests/test_invariants.py` | Low |
| Retry atomicity under parallel load | Implemented | `tests/test_store.py` thread + process tests | Low |
| Foundation missing git / timeout degrade path | Implemented | `tests/test_foundation.py` | Low |
| Repo-map profile/cache isolation under concurrency | Implemented | request-scoped language map + request-scoped parser cache threading + dedicated concurrent profile/cache tests | Low |
| Response path normalization safety | Fixed | dedicated external-config-path test added | Low |

## 5) Cross-document truth verification

Mechanical checks:
- `tools/todos_contract_check.py`: pass
- `tools/truth_check.py`: pass
- `tools/repo_hygiene_check.py`: pass

Result:
- No blocker-level truth conflicts detected by automation.
- No outstanding wording drift detected in audited scope.

## 6) Go / No-Go recommendation

Post-audit command battery (required):
- `python3 tools/todos_contract_check.py --root .` -> pass
- `python3 tools/truth_check.py --root .` -> pass
- `.venv/bin/pytest -q` -> pass (`332 passed`)
- `.venv/bin/ruff check cortex tests tools` -> pass
- `.venv/bin/pytest -q tests/test_core.py tests/test_cli.py tests/test_foundation.py tests/test_repomap.py tests/test_store.py tests/test_integration.py` -> pass (`124 passed`)

Recommendation: **GO** for merge readiness. No unresolved P2 runtime hardening blocker remains in this phase.
