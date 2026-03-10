# Kernel Math Slice C-F-49 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-48`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_48.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py` and `cortex/stop_signals.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-48`, the branch remained at a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: `objective_gap_signature` is built before the post-run truth
  object is assembled in `cortex/stop_runtime.py:224-234`.
- `observed`: `_truth_claims_gap_entries(...)` reads canonical typed
  `truth_claims.gap_entries` only while building the objective-gap signature in
  `cortex/stop_signals.py:242-249`.
- `observed`: repo search shows no post-run consumer of
  `outcome.truth_claims.gap_entries`; after `run(...)`, the field is only
  returned inside `TruthClaimsEvaluation`.
- `observed`: `truth_claims.gap` is a nearby similar seam, but it still has
  several live post-run consumers in `cortex/stop_runtime.py:373-374`,
  `cortex/stop_runtime.py:517-518`,
  `cortex/stop_runtime.py:852`, and
  `cortex/core.py:395`.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the closure gate still says a new slice must clearly beat closure
  from the current clean boundary
  (`docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:96-110`,
  `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:117-125`).
- `inferred`: from this boundary, the smallest honest move is to remove the
  dead post-run truth gap-entry transport before attempting weaker booleans or
  broader report redesign.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_29.md`
  - `docs/KERNEL_MATH_SLICE_C-F-49_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - post-run `TruthClaimsEvaluation.gap_entries` transport
  - post-run `TruthClaimsEvaluation.gap` transport
- `observed`: selected winner:
  - `Slice C-S-29 — remove post-run TruthClaimsEvaluation.gap_entries transport`
- `observed`: strongest exact reason:
  - canonical typed truth-claims gap entries have already been consumed into
    `objective_gap_signature`, so the returned nested list is dead transport
    from this boundary.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_29.md` now selects
  `C-S-29` from the clean `C-F-48` boundary and states the exact primitives
  expected to disappear plus abort conditions.

## 7. Hardening Review

- `observed`: this slice kept implementation paused at the clean boundary and
  did not continue by momentum.
- `inferred`: that is the correct move because closure still loses from this
  boundary, but only one exact seam should beat it before implementation
  resumes.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: one live exact implementation artifact is now selected again.
- `inferred`: the next Phase C move should be implementation of `C-S-29`, not
  another family comparison.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next truth gap entry slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-49` converts the `C-F-48` family win into one live
  exact implementation artifact: `C-S-29`.
- `inferred`: this is the right bounded next step because it removes the
  cleaner dead post-run truth-gap-entry transport before revisiting weaker
  post-run truth booleans or broader requirement-warning redesign.
