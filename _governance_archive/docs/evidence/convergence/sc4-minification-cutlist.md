# SC4 Minification Cutlist (Cross-file)

Rule satisfied: every runtime file in Phase 1 has either a concrete cut candidate or a no-safe-cut justification.

## Ledger

| File | Candidate / No-safe-cut | Rationale | Risk if changed | Required regression tests | Est. LOC delta |
|---|---|---|---|---|---|
| `cortex/adapters.py` | No-safe-cut | File is already minimal (77 LOC) and all branches are contract-bearing. | Alias/normalization regressions if compacted further. | `tests/test_adapters.py` full | `0` |
| `cortex/cli.py` | Completed | Removed fail-open trust-profile fallback in check path; invalid raw token now errors and falls back to untrusted-safe behavior. | None observed in current check matrix. | `tests/test_cli.py` execution mode matrix + invalid trust profile case | `~0` (policy hardening) |
| `cortex/core.py` | Completed | `_response_path` now uses safe relative-path resolution with `Path.is_relative_to`. | None in current tests. | `tests/test_core.py` external-config regression | `~0` (quality fix) |
| `cortex/foundation.py` | Completed | Timeout normalization centralized behind helper and reused in git-detection/churn paths. | None observed in timeout/missing-git tests. | `tests/test_foundation.py` | `~0` (clarity hardening) |
| `cortex/genome.py` | No-safe-cut | Current changes are schema-bearing fields and loaders; cuts likely reduce clarity rather than size. | Parser/default regressions. | `tests/test_genome.py` | `0` |
| `cortex/invariants.py` | No-safe-cut | Added policy branch is minimal and directly tied to secure-default contract. | Security policy regression (`untrusted+host`). | `tests/test_invariants.py` | `0` |
| `cortex/repomap.py` | Completed | Removed global mutable parser-language profile state and global parser cache; both now threaded request-scoped through analysis/parser path. | None observed in focused and concurrent profile/cache tests. | `tests/test_repomap.py` profile-isolation + concurrent mixed-profile + parser-cache isolation tests | `~0` (safety refactor) |
| `cortex/stop_contract.py` | No-safe-cut | New `stop_source` field and normalization fallbacks are contract-critical and already compact. | Stop payload parsing regressions. | `tests/test_stop_contract.py` + `tests/test_core.py` stop cases | `0` |
| `cortex/store.py` | Completed | Removed unused `count_events()` API. | None observed. | full `pytest -q` | `-9` |

## Priority order

1. `genome.py` readability formatting pass (optional, non-contract).

## Net expected safe savings

- Immediate low-risk cuts already applied: `~9` LOC removed (store dead API) + core reliability fix landed.
- Remaining savings depend on cli/foundation follow-ups; prioritize determinism over line count.
