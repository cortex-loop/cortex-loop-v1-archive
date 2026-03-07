Historical context; not active authority.

# Cortex Cell Atlas

Status: Active kernel architecture authority.

Scope:
- Product boundary: `cortex/` runtime and hook surfaces.
- Archived boundary: legacy governance artifacts in `_governance_archive/`.
- Claim trace authority: `docs/ATLAS_DELTA_LEDGER.md` (IDs `ATLAS-001+`).
- Target-state vision: `docs/TARGET_ARCHITECTURE_ATLAS.md`.

## Policy Classes
- `hard_gate`: can change whether a session is allowed to complete.
- `advisory`: adds risk/quality pressure but does not decide final completion.
- `compat_only`: transport, parsing, config, or operator surface; no policy authority.

## Claim Trace Lock
- Claim inventory and implementation status are tracked in `docs/ATLAS_DELTA_LEDGER.md`.
- Active atlas claims must map to `implemented` or `partially_implemented` ledger entries with code/test evidence.
- `target_only` claims remain in `docs/TARGET_ARCHITECTURE_ATLAS.md` until promoted by code + tests.

## Product Loop (Load-Bearing)
`stop_contract` -> `challenges` -> `requirements` -> `invariants` -> `graveyard` -> `stop_policy` -> `store`

This is the product. Every kernel change is evaluated against whether it makes this path more reliable.

## Runtime Module Map

| Module | Policy class | Responsibility | Explicit non-responsibility |
|---|---|---|---|
| `cortex/core.py` | `hard_gate` | Orchestrates hook lifecycle and composes final stop decision inputs/outputs. | Does not implement provider-specific payload semantics or replace subsystem logic. |
| `cortex/stop_contract.py` | `hard_gate` | Normalizes stop payload fields and source semantics. | Does not decide final pass/fail outcome. |
| `cortex/challenges.py` | `hard_gate` | Enforces required challenge-category coverage and records results. | Does not validate requirement evidence or parse stop payload source. |
| `cortex/requirements.py` | `hard_gate` | Validates requirement-audit completeness and evidence traceability. | Does not run invariants or challenge coverage checks. |
| `cortex/invariants.py` | `hard_gate` | Executes external invariant suites and reports pass/fail/revert signal. | Does not decide session status. |
| `cortex/graveyard.py` | `advisory` | Persists failed approaches and returns similar historical failures. | Does not block completion directly. |
| `cortex/stop_policy.py` | `hard_gate` | Computes deterministic final session status/revert recommendation from gate outputs. | Does not run tests, parse payloads, or persist data. |
| `cortex/store.py` | `hard_gate` | Authoritative SQLite persistence for sessions/events/challenges/invariants/retry budget. | Does not interpret policy meaning or classify quality outcomes. |
| `cortex/adapters.py` | `compat_only` | Normalizes provider event names/payload shapes at the boundary. | Does not enforce policy; normalization only. |
| `cortex/core_helpers.py` | `compat_only` | Shared witness/session metadata extraction utilities for stop path. | Does not make stop decisions. |
| `cortex/blocklist.py` | `hard_gate` | Deterministic tool deny/allow verdicts in pre-tool phase. | Does not inspect post-tool outcomes or code quality. |
| `cortex/retry.py` | `advisory` | Classifies tool failures into corrective-retryable vs terminal hard-gate classes. | Does not consume retry slots or close sessions itself. |
| `cortex/foundation.py` | `advisory` | Computes repository churn/instability warnings. | Does not hard-stop completion. |
| `cortex/repomap.py` | `advisory` | Produces repository structure artifact and ranked files. | Does not decide correctness/completion truth. |
| `cortex/genome.py` | `compat_only` | Loads typed `cortex.toml` config and pack overlays. | Does not execute runtime policy by itself. |
| `cortex/packs.py` | `compat_only` | Loads the reference pack manifest and merges domain declarations into genome overlays. | Does not run stop-path policy directly. |
| `cortex/utils.py` | `compat_only` | Shared primitive coercion/list helpers. | No policy authority. |
| `cortex/cli.py` | `compat_only` | Operator entrypoint (`init`, `check`, `hook`, `repomap`, etc.). | Does not bypass kernel enforcement logic. |
| `cortex/hooks/_shared.py` | `compat_only` | Shared stdin/arg wrapper for hook scripts. | Does not implement policy decisions. |
| `cortex/hooks/session_start.py` | `compat_only` | `SessionStart` hook wrapper. | No policy logic. |
| `cortex/hooks/pre_tool_use.py` | `compat_only` | `PreToolUse` hook wrapper. | No policy logic. |
| `cortex/hooks/post_tool_use.py` | `compat_only` | `PostToolUse` hook wrapper. | No policy logic. |
| `cortex/hooks/stop.py` | `compat_only` | `Stop` hook wrapper. | No policy logic. |

## Stop Path Boundaries (Must Preserve)
- `stop_contract` normalizes stop input and source semantics.
- `challenges` validates category coverage.
- `requirements` validates requirement-level evidence and required IDs.
- `invariants` executes external checks and reports outcomes.
- `graveyard` records failure memory and offers advisory matches.
- `stop_policy` decides outcome from normalized gate outputs.
- `store` persists facts and history; policy interpretation stays outside.

If any one of these starts doing another module's job, kernel readability and correctness degrade.

## Graft Audit Snapshot
- `P6-B` (SWE-agent corrective retry): kept in kernel (`cortex/retry.py` + atomic budget in `cortex/store.py`).
- `P6-C` (LangGraph shadow checkpoints): deferred out of runtime; schema retained at `_governance_archive/deferred/shadow_checkpoints_schema.sql`.
- `P6-A` (Aider retained primitives): kept where mission-aligned:
  - adapter normalization seam (`cortex/adapters.py`),
  - bounded retry classification (`cortex/retry.py`),
  - deterministic blocklist gate (`cortex/blocklist.py`).
- Optimization posture: retained graft primitives are optimized through evidence-gated backlog items (`GO-*`) before any new graft expansion.
- Pack posture: one reference pack is implemented and frozen for v0.1; ecosystem expansion is deferred to v0.2.

## Explicit Non-Responsibility Boundaries
- Kernel runtime (`cortex/`) does not depend on governance tooling.
- Pack declarations extend challenge/invariant/blocklist inputs only; packs do not modify core orchestration and do not imply ecosystem maturity at v0.1.
- Advisory modules (`foundation`, `repomap`, `graveyard`, retry classification) may pressure behavior but do not replace hard-gate decisions.
- Hard-gate logic stays explicit and deterministic in stop path modules.
