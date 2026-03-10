# Kernel Math Slice C-S-17 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md`
- live code in `cortex/stop_runtime.py` and `tests/test_stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md:59-204`
  identified one remaining stored control projection inside the stop object:
  internal `StopPathOutcome.stop_stage`.
- `observed`: the decision note required preserving outward `stop_stage`,
  `terminate_session`, `feedback_mode`, `proceed`, repair-target taxonomy, the
  hard verdict law, and the bounded action set, and required rejection if the
  slice duplicated stop-stage semantics or kept parallel internal transport.
- `observed`: before implementation, the decision note grounded that the live
  stop object still stored `stop_stage` and that its post-`run(...)` role was
  later control projection and repair-target gating
  (`docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md:71-120`).

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete broad mixed outcome transport outside
  that state where possible in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`.
- `observed`: the decision note already established that `stop_stage` is a
  bounded consequence of `session_status` plus objective-gap reconsider/terminate
  state, while `recommend_revert` still encodes policy-sensitive information.
- `inferred`: the honest implementation move was to derive `stop_stage` from
  surviving stop-time state and reuse that derived value everywhere the stored
  field had been consumed.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md`
  - `docs/KERNEL_MATH_SLICE_C_S_17_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.stop_stage`
- `observed`: invariants that could not move:
  - outward `stop_stage`
  - outward `terminate_session`
  - outward `feedback_mode`
  - outward `proceed`
  - repair-target taxonomy
  - hard verdict law
  - bounded action set
  - objective-gap taxonomy
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - internal `StopPathOutcome.recommend_revert`, because it still required
    policy replay or broader transport rather than bounded state derivation.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `stop_stage` in
  `cortex/stop_runtime.py:49-64`.
- `observed`: `run(...)` still computes the full `StopVerdict`, but the
  returned outcome now omits `stop_stage` in `cortex/stop_runtime.py:343-358`.
- `observed`: `cortex/stop_runtime.py` now derives `stop_stage` from surviving
  `session_status` plus `objective_gap_state` via `_derived_stop_stage(...)` in
  `cortex/stop_runtime.py:565-572`.
- `observed`: close-session metadata and stop response payload now preserve
  outward `stop_stage`, `terminate_session`, `feedback_mode`, and `proceed`
  from the derived stage in `cortex/stop_runtime.py:378-441` and
  `cortex/stop_runtime.py:449-503`.
- `observed`: repair-target gating now also uses the derived stage in
  `cortex/stop_runtime.py:588-602`.
- `observed`: focused proof now locks that the internal field is absent while
  outward stop-stage semantics still hold in `tests/test_stop_runtime.py:113-160`
  and `tests/test_stop_runtime.py:225-311`.
- `observed`: stop-response/control integration still preserves outward stage
  semantics in `tests/test_core.py:1077-1152`, `tests/test_core.py:1242-1248`,
  and `tests/test_core.py:1328-1331`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not keep `stop_stage` in parallel with a newly derived field.
- `observed`: the slice did not widen `recommend_revert` or `session_status`
  transport in order to preserve outward behavior.
- `observed`: the derivation is bounded and local to `stop_runtime.py`; it does
  not add a new abstraction layer or broaden the policy law.
- `inferred`: this is a real state/object-model compression slice because one
  stored stop-object control projection disappeared and the surviving outward
  semantics are now derived from already-canonical state.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than assume another state/object seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive stop stage from gap state"`

## 10. Final Verdict

- `observed`: Slice C-S-17 removed internal `StopPathOutcome.stop_stage`
  storage while preserving outward `stop_stage`, `terminate_session`,
  `feedback_mode`, `proceed`, and repair-target behavior from derived
  stop-time state.
- `inferred`: this moves the stop runtime closer to the intended `B_t`, `D_t`,
  `M_t` object by deleting one stored control projection without weakening the
  hard boundary law or widening runtime behavior.
