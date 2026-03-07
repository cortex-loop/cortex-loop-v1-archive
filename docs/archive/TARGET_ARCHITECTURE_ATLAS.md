Historical context; not active authority.

# Target Architecture Atlas

Status: Target-state architecture document.

Authority rule:
- This file is directional and aspirational.
- `docs/CORTEX_CELL_ATLAS.md` remains the active source of truth.
- Claims from this file are promoted into the active atlas only when implemented and test-backed.

## North Star

The product center is the stop path:

`stop_contract -> challenges -> requirements -> invariants -> graveyard -> stop_policy -> store`

Everything else exists to support this path and keep it legible.

## Target Principles

1. Keep the kernel readable in one afternoon.
2. Preserve hard-gate/advisory/compat boundaries.
3. Keep packs declaration-only and kernel-owned for enforcement.
4. Prefer reliability gain over prose conformance.
5. Remove non-mission scaffolding.
6. Keep one reference pack frozen through v0.1; defer pack ecosystem expansion to v0.2.

## Target Claims (Mapped in Ledger)

- `ATLAS-006`: Expand requirement-grounding capability carefully while preserving module boundaries.
- `ATLAS-010`: Evaluate whether graveyard similarity should influence final stop policy only with measured reliability benefit.
- `ATLAS-017`: Evaluate domain-pattern policy declarations for packs without introducing core-level domain coupling.
- `ATLAS-020`: Continue reliability-neutral readability/compression of hard-gate modules.

See `docs/ATLAS_DELTA_LEDGER.md` for implementation status, owners, and milestone targets.

## Graft Extraction Priorities

- Keep and optimize:
  - SWE-agent: corrective retry taxonomy + bounded retries.
  - Aider: normalization seam + deterministic blocklist + retry classifier seam.
- Defer:
  - LangGraph runtime checkpointing.
- Rule:
  - Any graft surface not improving first-shot correctness or anti-bluff pressure is cut/deferred.

## Anti-Theater Guard

- Do not mark a target claim complete without code + tests.
- Do not promote a claim into the active atlas by wording alone.
- Do not add new process gates unless they directly improve first-shot correctness.
- Do not treat the reference pack as ecosystem readiness before v0.2 scope opens.
