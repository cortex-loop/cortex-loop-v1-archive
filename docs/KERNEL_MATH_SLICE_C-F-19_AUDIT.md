# Kernel Math Slice C-F-19 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-18`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_18.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: `C-F-18` selected `state / object-model structure` as the winning
  family-level next move, but no exact implementation seam had been selected
  yet.
- `observed`: the live stop object still carried `challenge_diagnostics`,
  `recommend_revert`, `stop_attempt_signature`, `loop_similarity`,
  `objective_gap_state`, `objective_gap_unchanged_attempts`, and
  `objective_gap_signature` in `cortex/stop_runtime.py:49-64`.
- `observed`: the current kernel note still treated
  `stop_attempt_signature`, `objective_gap_signature`, and unchanged-attempt
  count as canonical memory-bearing primitives, while classifying
  `loop_similarity` as an inferred quantity
  (`docs/KERNEL_MATH_NOTE.md:232-243`, `docs/KERNEL_MATH_NOTE.md:335-337`).
- `observed`: `loop_similarity` is computed from the prior and current
  `stop_attempt_signature` values in `cortex/stop_runtime.py:249-254`.
- `observed`: `challenge_diagnostics` still carried richer explanatory evidence
  used by repair-target text and assisted prompt composition in
  `cortex/stop_runtime.py:683-707` and
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a local field-removal contest
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-537`, `SOUL.md:29-47`).
- `observed`: the intended mathematical object remains explicit stop-time state
  `X_t = (B_t, D_t, M_t)` rather than overlapping stored transport
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`).
- `observed`: later slices should remove broad mixed outcome transport and
  overlapping projections not truly part of `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: the next honest exact decision had to distinguish an inferred
  scalar already downstream of canonical memory from an evidence surface the
  product still genuinely uses for humane correction.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_20.md`
  - `docs/KERNEL_MATH_SLICE_C-F-19_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared candidates:
  - internal `StopPathOutcome.loop_similarity` transport removal
  - internal `StopPathOutcome.challenge_diagnostics` transport removal
- `observed`: selected winner:
  - `Slice C-S-20 — internal StopPathOutcome.loop_similarity transport removal`
- `observed`: exact primitive expected to disappear if the selected slice is
  real:
  - internal `StopPathOutcome.loop_similarity`
- `observed`: invariants that could not move:
  - outward `loop_similarity`
  - outward `loop_detected`
  - loop threshold `0.85`
  - loop-warning behavior
  - canonical `stop_attempt_signature`
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - internal `StopPathOutcome.challenge_diagnostics`, because it still carries
    richer explanatory evidence needed by humane repair prompts and assisted
    correction surfaces.

## 6. Closure Review

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_20.md` now restores one
  explicit live next-slice artifact after `C-F-18`.
- `observed`: no runtime code moved in this slice.
- `observed`: this decision slice does not justify any realization-model score
  change because no runtime/product behavior changed.
- `inferred`: the branch is ready for one bounded implementation slice again,
  but only for the exact `loop_similarity` transport seam unless a new grounded
  comparison reopens the candidate set first.

## 7. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next loop similarity slice"`

## 8. Final Verdict

- `observed`: Slice `C-F-19` closes the post-`C-F-18` exact-decision gap by
  selecting `C-S-20` as the live next implementation seam.
- `inferred`: this is the right next move for Cortex because it removes one
  stored inferred scalar that is already downstream of canonical stop-attempt
  memory, while avoiding a weaker candidate that would shrink humane outward
  explanation quality.
