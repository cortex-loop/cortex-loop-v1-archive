Historical context; not active authority.

# Atlas Delta Ledger

Status: Active convergence ledger for Atlas truth-vs-target claims.

Usage:
- `implemented`: claim is fully backed by current code and tests.
- `partially_implemented`: claim direction exists, but scope/wording exceeds current behavior.
- `target_only`: aspiration not yet implemented.

This ledger is the execution backlog for M0-M5 convergence.

v0.1 scope posture:
- One reference pack (`packs/python_service.toml`) is implemented and frozen for v0.1.
- Pack ecosystem expansion remains deferred to v0.2.

## Claim Inventory

| ID | Claim | Status | Owner module(s) | Code evidence | Test evidence |
|---|---|---|---|---|---|
| `ATLAS-001` | Stop path is the product loop (`stop_contract -> challenges -> requirements -> invariants -> graveyard -> stop_policy -> store`). | implemented | `core.py` | `cortex/core.py` | `tests/test_core.py`, `tests/test_integration.py` |
| `ATLAS-002` | `stop_contract` normalizes stop fields and source semantics. | implemented | `stop_contract.py` | `cortex/stop_contract.py`, `cortex/stop_payload.py` | `tests/test_stop_contract.py`, `tests/test_core.py` |
| `ATLAS-003` | `stop_contract` does not compute final pass/fail outcomes. | implemented | `stop_contract.py` | `cortex/stop_contract.py`, `cortex/stop_policy.py` | `tests/test_stop_contract.py`, `tests/test_stop_policy.py` |
| `ATLAS-004` | `challenges` enforces category coverage only. | implemented | `challenges.py` | `cortex/challenges.py` | `tests/test_challenges.py` |
| `ATLAS-005` | `requirements` validates requirement-audit evidence/witness references. | implemented | `requirements.py` | `cortex/requirements.py` | `tests/test_core.py`, `tests/test_requirements.py` |
| `ATLAS-006` | `requirements` grounds generic repo truth claims (e.g., all modified files, all test claims) beyond requirement-audit payload. | target_only | `requirements.py` | n/a | n/a |
| `ATLAS-007` | `invariants` runs external checks outside the model generation path. | implemented | `invariants.py` | `cortex/invariants.py` | `tests/test_invariants.py`, `tests/test_core.py` |
| `ATLAS-008` | `graveyard` is advisory failure-memory and similarity surfacing. | implemented | `graveyard.py`, `core.py` | `cortex/graveyard.py`, `cortex/core.py` | `tests/test_graveyard.py`, `tests/test_core.py` |
| `ATLAS-009` | `stop_policy` is the single decision surface for final stop outcome. | implemented | `stop_policy.py` | `cortex/stop_policy.py`, `cortex/core.py` | `tests/test_stop_policy.py`, `tests/test_core.py` |
| `ATLAS-010` | `stop_policy` weighs graveyard matches directly as a policy input. | target_only | `stop_policy.py` | n/a | n/a |
| `ATLAS-011` | `store` is persistence-only and does not interpret policy semantics. | implemented | `store.py` | `cortex/store.py` | `tests/test_store.py` |
| `ATLAS-012` | `adapters` provide provider-boundary normalization only. | implemented | `adapters.py` | `cortex/adapters.py` | `tests/test_adapters.py` |
| `ATLAS-013` | `foundation` and `repomap` remain advisory and non-blocking. | implemented | `foundation.py`, `repomap.py`, `core.py` | `cortex/foundation.py`, `cortex/repomap.py`, `cortex/core.py` | `tests/test_foundation.py`, `tests/test_repomap.py`, `tests/test_core.py` |
| `ATLAS-014` | Retry classification is bounded and deterministic for corrective retryable vs terminal hard gate. | implemented | `retry.py`, `core.py`, `store.py` | `cortex/retry.py`, `cortex/core.py`, `cortex/store.py` | `tests/test_retry.py`, `tests/test_hooks.py` |
| `ATLAS-015` | Deterministic tool blocklist gates pre-tool execution. | implemented | `blocklist.py`, `core.py` | `cortex/blocklist.py`, `cortex/core.py` | `tests/test_blocklist.py` |
| `ATLAS-016` | Pack interface is declaration-only for challenge/invariant/blocklist overlays. | implemented | `packs.py`, `genome.py` | `cortex/packs.py`, `cortex/genome.py` | `tests/test_genome.py`, `tests/packs/python_service/test_python_service_pack_invariants.py` |
| `ATLAS-017` | Packs can declare code-pattern blocklist policies (AST/file-level bans). | target_only | `packs.py`, `blocklist.py` | n/a | n/a |
| `ATLAS-018` | Governance layer is archived and excluded from active CI/runtime. | implemented | CI + archive boundary | `.github/workflows/ci.yml`, `_governance_archive/`, `MANIFEST.in` | `tests/*` kernel-only suite |
| `ATLAS-019` | Shadow checkpoint runtime path is deferred out of kernel; schema retained for future. | implemented | `store.py` + archive | `cortex/store.py`, `_governance_archive/deferred/shadow_checkpoints_schema.sql` | `tests/test_store.py` |
| `ATLAS-020` | Kernel size trend should decrease over time without reliability loss. | partially_implemented | all kernel modules | current kernel file set under `cortex/` | indirect via full suite; no direct size gate |

## Delta Backlog (Target Claims)

| ID | Gap | Priority | Owner | Target milestone |
|---|---|---|---|---|
| `ATLAS-006` | Broaden requirements from requirement-audit validation to generic claim-grounding assertions (without policy bloat). | medium | `requirements.py` | M2 |
| `ATLAS-010` | Decide whether graveyard similarity should influence final stop policy (currently advisory-only). | low | `stop_policy.py`, `core.py` | deferred until reliability evidence |
| `ATLAS-017` | Evaluate scoped code-pattern policy support for packs without violating declaration-only + no-break constraints. | low | `packs.py`, `blocklist.py` | deferred |
| `ATLAS-020` | Define non-governance method for tracking readability/compression trend. | medium | `core.py`, stop-path modules | M4 |

v0.2 staging:
- `ATLAS-010` and `GO-003` remain deferred until post-v0.1 reliability baselines are stable.
- `ATLAS-017` and `GO-004` remain deferred until v0.2 pack-scope opens.

## Graft Optimization Track (Evidence-Gated)

| ID | Owners | Mission hypothesis | Non-goals | Required tests | Promotion criteria | Kill criteria |
|---|---|---|---|---|---|---|
| `GO-001` | `retry.py`, `core.py`, `store.py` | Better retry precision reduces avoidable reprompts while preserving deterministic bounded retries via objective-delta-only evidence, persistent no-delta suppression, and atomic reason ceilings. | No unbounded retry loops; no new hard-gate classes without evidence. | `tests/test_retry.py`, `tests/test_hooks.py`, `tests/test_core.py`, `tests/test_store.py` | Reduced avoidable terminal outcomes for recoverable failures with no regression in determinism/budget semantics. | Any increase in non-determinism, budget bypass, or compatibility regression. |
| `GO-002` | `adapters.py`, `blocklist.py`, `core.py` | Stronger normalization + denylist determinism lowers provider-shape drift and unsafe tool variance. | No provider-specific policy forks; no semantic broadening beyond normalization/safety determinism. | `tests/test_adapters.py`, `tests/test_blocklist.py`, `tests/test_core.py` | Alias/shape handling improves without changing hook contract expectations. | Any provider coupling, false blocks increase, or hook contract breakage. |
| `GO-003` | `stop_policy.py`, `core.py`, `graveyard.py` | Advisory policy signals from graveyard may reduce repeat failures without over-blocking. | No default hard gate from graveyard matches; no immediate policy coupling without evidence. | `tests/test_graveyard.py`, `tests/test_core.py`, `tests/test_stop_policy.py`, replay evaluation set | Meets `ATLAS-010` protocol thresholds and preserves compatibility. | Fails thresholds or causes false-stop increase/compat regressions. |
| `GO-004` | `packs.py`, `genome.py`, onboarding docs | Deterministic declaration-only pack behavior improves adoption without kernel bloat. | No pack-driven core orchestration changes; no new policy engine semantics in packs. | `tests/test_packs.py`, `tests/test_genome.py`, `tests/packs/python_service/test_python_service_pack_invariants.py` | Deterministic merges/warnings and improved onboarding clarity with unchanged pack schema. | Any move toward imperative pack logic or core-path mutation from packs. |

## `ATLAS-010` Experiment Protocol (Evidence-Gated)

- Baseline window: fixed replay-session set with known graveyard matches.
- Candidate behavior: advisory-weighted policy signal only (no default hard gate).
- Promote only if all pass:
  1. Repeat-failure rate decreases by at least 15%.
  2. No material increase in false-stop rate (<=2%).
  3. No hook/API compatibility regressions.
- Otherwise remain deferred.

## `ATLAS-017` Deferral Guard

- Keep `ATLAS-017` explicitly deferred.
- Do not introduce AST/pattern block rules until declaration-only pack behavior proves insufficient via concrete, repeated failure evidence.

## Ownership Notes

- Hard-gate boundary owner set: `stop_contract.py`, `challenges.py`, `requirements.py`, `invariants.py`, `stop_policy.py`, `store.py`.
- Advisory boundary owner set: `graveyard.py`, `foundation.py`, `repomap.py`, `retry.py`.
- Compat boundary owner set: `adapters.py`, `genome.py`, `packs.py`, `cli.py`, `hooks/*`.
