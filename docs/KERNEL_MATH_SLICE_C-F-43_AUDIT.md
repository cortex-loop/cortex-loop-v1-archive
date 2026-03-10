# Kernel Math Slice C-F-43 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-S-26`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/requirements.py`, `cortex/retry.py`, and `cortex/graveyard.py`

## 3. Current Grounded Reality

- `observed`: after `C-S-26`, the branch was back at a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: the returned stop object is smaller than before, but
  `StopPathOutcome` still transports `challenge_report`, `invariant_report`,
  `requirement_audit`, and `truth_claims` together with narrower kernel state
  in `cortex/stop_runtime.py:55-65`.
- `observed`: many outward stop/control and metadata fields are already
  boundary derivations in `cortex/stop_runtime.py:349-451` and
  `cortex/stop_runtime.py:453-539`.
- `observed`: the strongest surviving evidence-family seams are now:
  - outward truth/requirement `gap_entries` compatibility in
    `cortex/requirements.py:217-230`;
  - typed requirement-gap extraction still depending on internal details before
    outcome return in `cortex/stop_signals.py:230-239`;
  - remaining internal evaluation-shape transport in
    `cortex/requirements.py:237-242`.
- `observed`: the main heuristics remain transparent but hand-set in
  `cortex/retry.py:15-21`, `cortex/graveyard.py:121-133`, and
  `cortex/stop_runtime.py:821-822`.

## 4. First-Principles Framing

- `observed`: the target kernel state remains explicit `X_t = (B_t, D_t, M_t)`
  in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: the active plan requires fresh candidate comparison at each clean
  boundary rather than momentum implementation
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `observed`: the campaign rebaseline warns that the next move must come from
  the best bounded whole-kernel gain, not the next available local cleanup
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:238-245`,
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`).
- `inferred`: from this boundary, the next best gain is whichever family most
  directly makes the returned kernel-owned object smaller without weakening the
  humane outward product surface.

## 5. Family Comparison

- `observed`: compared families:
  - `state / object-model structure`
  - `evidence / deficit representation`
  - `heuristic / policy rationalization`
- `observed`: winning family:
  - `state / object-model structure`
- `observed`: strongest exact reason:
  - after `C-S-26`, the broad mixed stop object in `cortex/stop_runtime.py:55-65`
    again becomes the clearest remaining whole-kernel pressure, while the
    nearest evidence seams are weaker residue or broader representation pressure.
- `observed`: strongest losing family:
  - `evidence / deficit representation`, because its nearest surviving seams
    now read more like outward compatibility residue or broader canonicalization
    work than the best bounded move from this clean boundary.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_43.md` now
  records the clean-boundary remaining-area comparison after `C-S-26` and
  selects `state / object-model structure` as the winning family-level next
  move.

## 7. Hardening Review

- `observed`: this slice did not widen into implementation or exact-seam
  selection.
- `observed`: the kernel-truth vs host-envelope-truth rule remained active;
  no host-sensitive latency evidence influenced the family winner.
- `inferred`: the winning family is the one most aligned with the remaining
  pressure to shrink the returned stop-time object toward explicit kernel state.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: no realization-model score change is justified by this slice,
  because runtime/product behavior did not materially change.
- `inferred`: the next Phase C move should be one exact decision artifact
  inside the winning `state / object-model structure` family rather than
  immediate implementation by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`

## 10. Final Verdict

- `observed`: Slice `C-F-43` reopens candidate comparison from the clean
  `C-S-26` boundary and selects `state / object-model structure` as the
  winning remaining family.
- `observed`: the branch remains at a clean slice boundary with no live exact
  implementation artifact selected yet.
