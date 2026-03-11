# Kernel Math Slice C-S-42 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`.
- `observed`: the slice began from a clean tree at the post-docs-pass
  `C-S-42` decision boundary.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this slice.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_42.md`
- live code in `cortex/stop_policy.py`, `cortex/stop_runtime.py`,
  `cortex/core.py`, and the focused stop-path tests

## 3. First-Principles Framing

- `observed`: after `C-S-41`, the main remaining mismatch was no longer broad
  peer transport but the absence of explicit first-class hard facts in returned
  kernel-owned state.
- `observed`: `objective_gap_signature` already read honestly as `D_t`, while
  verdict formation and downstream stop projections still reconstructed `H_t`
  from loose booleans and local helper paths.
- `inferred`: the bounded winning move was to carry explicit hard facts beside
  deficits in `StopPathKernelState`, without redesigning evidence bundles or
  widening into `C_t` / `O_t` embodiment.

## 4. Decision Artifact

- consumed decision note:
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_42.md`
- chosen seam:
  embody explicit hard facts inside kernel-owned stop state
- primitive expected to disappear:
  loose hard-fact verdict inputs and their repeated downstream re-derivation
  path

## 5. Implementation

- `cortex/stop_policy.py`
  - introduced `StopPathHardFacts`
  - changed `compute_stop_outcome(...)` to consume one explicit hard-fact
    object rather than a loose boolean bundle
- `cortex/stop_runtime.py`
  - extended `StopPathKernelState` to carry `hard_facts` beside
    `objective_gap_signature`
  - built explicit hard facts during `run(...)`
  - routed session-status, revert, contract, stuck, and challenge-missing
    projections through `kernel_state.hard_facts`
  - stopped re-deriving the main hard verdict facts from evidence plus deficits
- `cortex/core.py`
  - switched executive recording and closeout status derivation to the explicit
    hard-fact carrier
- `tests/test_stop_policy.py`
  - updated verdict tests to pass explicit hard facts
- `tests/test_stop_runtime.py`
  - updated the shared stop-outcome fixture to carry explicit hard facts
  - added proof that `run(...)` now returns explicit hard facts in
    `kernel_state`
  - updated projection tests so they mutate `hard_facts` when they are
    intentionally exercising `H_t`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - synced live-code correspondence and field partition rows to the explicit
    hard-fact carrier
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - synced the live implementation mismatch section to the landed `H_t`
    embodiment
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - removed the stale claim that `H_t` is still implicit in live code
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
  - removed the stale claim that the hard-fact seam is still pending

## 6. Strongest Proof

- `observed`: `run(...)` now returns `kernel_state.hard_facts` beside
  `kernel_state.objective_gap_signature`.
- `observed`: `compute_stop_outcome(...)` now consumes one explicit hard-fact
  object, so `nu(H_t)` is no longer fed by loose threaded booleans.
- `observed`: session status, revert, contract diagnostics, stuck state, and
  challenge-missing projections now read the explicit hard-fact carrier instead
  of reconstructing those facts from `objective_gap_signature` plus evidence.
- `observed`: outward payload shape and adapter-facing meaning remained stable
  under the focused core/runtime tests.

## 7. Commands / Verification

- `python3 -m pytest -q tests/test_stop_policy.py tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or requirement_audit or truth_claims or stuck_declared or recommend_revert"`

## 8. Residual Defects

- `observed`: `kernel_state` is now closer to `(H_t, D_t)`, but there is still
  no first-class explicit `K_t`, `C_t`, or `O_t` object.
- `observed`: `rho(...)` remains helper-mediated rather than embodied as one
  explicit semantic transition object.
- `observed`: broad evidence bundles still survive beside kernel state.
- `observed`: outward requirement/truth gap compatibility still keeps a
  string-encoded boundary format for adapters and response payloads.

## 9. Final Verdict

- `observed`: `C-S-42` landed as the smallest honest next slice from the
  post-docs-pass boundary.
- `observed`: the live kernel now carries explicit `H_t` facts beside `D_t`
  residue, and the main stop verdict/projection path reads that carrier.
- `inferred`: this beat closure because it removed a live implementation-shaped
  primitive without widening into evidence redesign, `C_t` / `O_t` embodiment,
  or adapter redesign.
