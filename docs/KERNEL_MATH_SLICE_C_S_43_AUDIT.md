# Kernel Math Slice C-S-43 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`.
- `observed`: the slice began from a clean tree at the post-`C-S-42` boundary.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this slice.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_42.md`
- `docs/KERNEL_MATH_SLICE_C_S_42_AUDIT.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_policy.py`,
  `cortex/stop_signals.py`, and `cortex/core.py`

## 3. First-Principles Framing

- `observed`: after `C-S-42`, `kernel_state` already carried explicit hard
  facts beside deficits, and `nu(H_t)` already read that explicit carrier.
- `observed`: the remaining exact implementation-shaped primitive was the
  helper-mediated `rho(...)` path. `run(...)` computed
  `objective_gap_state/objective_gap_unchanged_attempts`, but payload, warning,
  and metadata builders still re-derived that same transition from prior memory
  plus current state.
- `observed`: `docs/KERNEL_MATH_FINAL_CORE_PLAN.md` still had one localized
  stale block describing `kernel_state` as `D_t` residue and `H_t` as implicit,
  even though later sections already reflected post-`C-S-42` truth.
- `inferred`: that contradiction was real but not selection-blocking, because
  the formal spec, paper scaffold, ideal formalism, ledger, and live code all
  still made the post-`C-S-42` boundary legible enough to judge the next slice
  honestly.

## 4. Clean-Boundary Decision

- winning candidate:
  first bounded explicit `rho` / transition embodiment
- losing candidate:
  first bounded explicit canonical-claim embodiment
- losing candidate:
  closure
- losing candidate:
  docs-only authority sync first

Why `rho` won:

- it removes one live primitive rather than adding a parallel abstraction;
- it makes `rho(H_t, D_t, S_t, M_t)` more explicit with one narrow carrier that
  already has a natural home in `StopPathTransition`;
- it preserves `StopPathEvidence`, outward payload shape, and adapter-facing
  meaning.

Why `C_t` lost:

- the live claim-bearing surface still depends on transition outputs like
  `objective_gap_state`, `stop_stage`, and `recommend_revert`;
- introducing a first `C_t` carrier before making `R_t` explicit would either
  leave the same transition primitive alive underneath or widen into broader
  claim/output redesign.

Why closure lost:

- one bounded semantic-object seam still clearly beat closure from the current
  boundary;
- the helper-mediated transition re-derivation path was still a concrete live
  primitive that obviously should disappear next.

Why docs-only sync first lost:

- the stale `FINAL_CORE_PLAN` block was real, but localized and not blocking;
- the slice fixed that authority drift in the same bounded pass.

Primitive expected to disappear:

- repeated helper-mediated objective-gap transition re-derivation and the
  internal threading of prior objective-gap memory into outward projection
  builders

## 5. Implementation

- `cortex/stop_runtime.py`
  - extended `StopPathTransition` to carry `objective_gap_state` and
    `objective_gap_unchanged_attempts` beside `stop_attempt_signature`
  - introduced one explicit transition builder inside `run(...)`
  - removed repeated `_derived_objective_gap_transition(...)` use from
    warning/payload/metadata builders
- `cortex/core.py`
  - stopped threading previous objective-gap signature and unchanged-attempt
    counters into the outward stop projection path
- `tests/test_stop_runtime.py`
  - updated the shared transition fixture to carry explicit `rho` outputs
  - added proof that `run(...)` now returns explicit objective-gap transition
    state
  - updated payload/metadata tests so they exercise the explicit transition
    carrier instead of forcing local re-derivation
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - synced live-code correspondence and field partition rows to the explicit
    transition carrier
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - synced the live implementation mismatch section to the landed `rho`
    embodiment
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - removed stale deletion pressure toward a transition re-derivation path that
    is now gone
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
  - removed the stale post-`C-S-42` contradiction and recorded that first
    bounded `rho` embodiment is now live

## 6. Strongest Proof

- `observed`: `run(...)` now returns `StopPathTransition` with
  `stop_attempt_signature`, `objective_gap_state`, and
  `objective_gap_unchanged_attempts`.
- `observed`: response payload and close-session metadata now read the explicit
  transition carrier instead of recomputing `rho(...)` from prior memory inputs.
- `observed`: the outward stop result still reports the same
  `objective_gap_state`, `objective_gap_unchanged_attempts`, `stop_stage`,
  `feedback_mode`, and `terminate_session` behavior under the focused runtime
  and core tests.

## 7. Commands / Verification

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "objective_gap or stop_runtime_context or stop_attempt_signature or stop_observability"`

## 8. Residual Defects

- `observed`: there is still no first-class explicit `K_t`, `C_t`, or `O_t`
  object.
- `observed`: claim-bearing stop semantics are still distributed across
  payload/metadata helpers rather than embodied as one explicit canonical claim
  carrier.
- `observed`: broad evidence bundles still survive beside kernel state and
  transition.
- `observed`: closure still requires a fresh adapter-preservation and
  current-boundary audit rather than assumption from earlier slices.

## 9. Final Verdict

- `observed`: `C-S-43` landed as the strongest bounded move from the true
  post-`C-S-42` boundary.
- `observed`: the live stop path now carries explicit `H_t`, `D_t`, `S_t`, and
  first bounded `rho` outputs without widening into evidence redesign or
  canonical-claim redesign.
- `inferred`: future candidate selection must now reopen from the true
  post-`C-S-43` boundary, where explicit `C_t` embodiment and closure are the
  clearest surviving challengers.
