# Kernel Math Slice C-F-12 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-11`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_11.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: `C-F-11` selected `state / object-model structure` as the winning
  family-level next move, but no exact implementation seam had been selected
  yet.
- `observed`: the live stop object still carries `session_status`,
  `recommend_revert`, and `stop_stage` in `cortex/stop_runtime.py:58-60`.
- `observed`: `stop_stage` is currently consumed only by derived outward/control
  projections and repair-target gating after `run(...)`
  (`cortex/stop_runtime.py:425-430`, `cortex/stop_runtime.py:483-501`,
  `cortex/stop_runtime.py:581-608`).
- `observed`: `recommend_revert` remains policy-sensitive because the same
  `session_status` can map to different revert advice under different mode/gate
  inputs (`tests/test_stop_policy.py:22-66`).

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a local field-removal contest
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:30-40`, `SOUL.md:29-47`).
- `observed`: the intended mathematical object remains explicit stop-time state
  `X_t = (B_t, D_t, M_t)` rather than overlapping stored control projections
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`).
- `observed`: a later slice wins only if it makes one live primitive disappear
  and moves the code toward `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:365-379`).
- `inferred`: the next honest exact decision had to compare which surviving
  terminal/control field is truly derivable from already-canonical state and
  which still encodes irreducible policy information.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md`
  - `docs/KERNEL_MATH_SLICE_C-F-12_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared candidates:
  - internal `StopPathOutcome.stop_stage` transport removal
  - internal `StopPathOutcome.recommend_revert` transport removal
- `observed`: selected winner:
  - `Slice C-S-17 — internal StopPathOutcome.stop_stage transport removal`
- `observed`: exact primitive expected to disappear if the selected slice is
  real:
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
  - internal `StopPathOutcome.recommend_revert`, because it is still policy- and
    mode-sensitive rather than a bounded projection of surviving stop-time state.

## 6. Closure Review

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md` now restores one
  explicit live next-slice artifact after `C-F-11`.
- `observed`: no runtime code moved in this slice.
- `observed`: this decision slice does not justify any realization-model score
  change because no runtime/product behavior changed.
- `inferred`: the branch is ready for one bounded implementation slice again,
  but only for the exact `stop_stage` transport seam unless a new grounded
  comparison reopens the candidate set first.

## 7. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next stop stage slice"`

## 8. Final Verdict

- `observed`: Slice C-F-12 closes the post-`C-F-11` exact-decision gap by
  selecting `C-S-17` as the live next implementation seam.
- `inferred`: this is the right next move for Cortex because it removes one
  stored control projection that is already implied by surviving stop-time
  state, while avoiding a weaker policy-replay candidate.
