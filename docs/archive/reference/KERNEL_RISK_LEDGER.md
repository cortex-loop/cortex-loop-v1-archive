# Cortex Kernel Risk Ledger

This is the active kernel risk record.

Severity:
- `P0`: correctness/security/data-loss release blocker.
- `P1`: high regression/brittleness risk, fix before release.
- `P2`: material maintainability/minification risk.
- `P3`: low risk/documentation/clarity.

Current summary:
- `P0`: 0
- `P1`: 0
- `P2`: 2
- `P3`: 4

## Cross-Module Risks

| Risk ID | Severity | Surface | Failure mode | Current controls | Required action |
|---|---|---|---|---|---|
| `R-CROSS-001` | P2 | `cortex/store.py` + callers | SQLite contention under high parallel event writes | WAL mode, retry/backoff, store tests | Keep write envelope bounded; revisit only with measured contention evidence. |
| `R-CROSS-002` | P2 | `cortex/core.py` stop assembly | Orchestration drift across stop modules | core/stop/integration tests | Preserve stop-path boundaries; reject cross-module leakage. |
| `R-CROSS-003` | P3 | `cortex/cli.py` | CLI growth creates operator confusion | CLI test coverage + explicit command surfaces | Split only if it reduces complexity while preserving behavior. |
| `R-CROSS-004` | P3 | docs authority surfaces | stale docs claim behavior no longer in runtime | direct doc maintenance in same change sets | Keep `todos.md` and atlas synchronized with kernel state. |

## Module Decisions

Legend:
- `KEEP`: load-bearing and mission-aligned.
- `NO_SAFE_CUT`: candidate exists but removal risks contract/regression now.

| Module | Decision | Severity | Why kept |
|---|---|---|---|
| `cortex/core.py` | KEEP | P2 | central orchestrator for all hard gates |
| `cortex/stop_contract.py` | KEEP | P2 | canonical stop normalization/source semantics |
| `cortex/challenges.py` | KEEP | P3 | required challenge-coverage gate |
| `cortex/requirements.py` | KEEP | P2 | requirement-audit/evidence gate |
| `cortex/invariants.py` | KEEP | P2 | external invariant execution boundary |
| `cortex/graveyard.py` | KEEP | P2 | failure-memory loop for repeated mistakes |
| `cortex/stop_policy.py` | KEEP | P3 | deterministic final outcome function |
| `cortex/store.py` | KEEP | P2 | authoritative persistence + atomic retry budget |
| `cortex/adapters.py` | KEEP | P3 | provider normalization seam |
| `cortex/retry.py` | KEEP | P3 | bounded retry classification |
| `cortex/blocklist.py` | KEEP | P3 | deterministic pre-tool safety gate |
| `cortex/packs.py` | KEEP | P3 | pack manifest overlay loader |
| `cortex/genome.py` | KEEP | P3 | typed config and overlay merge |
| `cortex/foundation.py` | KEEP | P3 | non-blocking risk visibility |
| `cortex/repomap.py` | KEEP | P3 | non-blocking repo structure context |

## Recent Decisions

1. Governance layer archived to `_governance_archive/` and removed from active CI/runtime.
2. Shadow-state runtime path (`P6-C`) deferred out of kernel; deferred schema retained at `_governance_archive/deferred/shadow_checkpoints_schema.sql`.
3. P6-A retained primitives kept as mission-aligned surfaces:
- adapter normalization seam,
- bounded retry classifier,
- deterministic tool blocklist policy.

## Hard-Gate Condition

- Kernel tests pass: `pytest -q`.
- Lint passes: `ruff check cortex tests`.
- Install + bootstrap path works on clean clone: `pip install -e .`, `cortex init`, `cortex check`.
