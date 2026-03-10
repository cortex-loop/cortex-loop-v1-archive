# Kernel Math Slice C-F-57 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-56`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_56.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/invariants.py`,
  `cortex/core.py`, and related tests

## 3. Current Grounded Reality

- `observed`: after `C-F-56`, the branch remained at a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: the returned stop object still transported `invariant_report`
  unchanged in `cortex/stop_runtime.py:314-317`.
- `observed`: inside that nested report, `had_errors` still serialized
  outward in `cortex/invariants.py:44-52`.
- `observed`: no post-run kernel reader in `cortex/stop_runtime.py` or
  `cortex/core.py` consumed `outcome.invariant_report.had_errors`.
- `observed`: `InvariantRunner.run(...)` already computed the same truth from
  invariant `results` in `cortex/invariants.py:100-120`.
- `inferred`: from this boundary, `had_errors` had become the cleanest
  surviving nested invariant transport that still clearly beat closure.

## 4. First-Principles Framing

- `observed`: the target remains explicit stop-time state
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: closure again competed from this clean boundary and lost because
  one stronger bounded stop-object seam still remained.
- `inferred`: the smallest honest next cut was the invariant-side nested
  boolean with no live post-run kernel reader, not the broader invariant `ok`
  or `recommend_revert` seams.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_33.md`
  - `docs/KERNEL_MATH_SLICE_C-F-57_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - post-run `InvariantReport.had_errors` transport
  - post-run `InvariantReport.ok` transport
  - post-run `InvariantReport.recommend_revert` transport
- `observed`: selected winner:
  - `Slice C-S-33 — remove post-run InvariantReport.had_errors transport`
- `observed`: strongest exact reason:
  - `had_errors` is already derivable from canonical invariant `results`, and
    unlike `ok` or `recommend_revert`, it has no live post-run kernel reader.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: no realization-model surface changed.
- `observed`: this slice only records the exact next implementation decision
  from the clean `C-F-56` boundary.

## 7. Hardening Review

- `observed`: this slice kept implementation paused at the clean boundary and
  did not continue by momentum.
- `inferred`: that is correct because closure still loses from this boundary,
  but only one exact seam should beat it before implementation resumes.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: one live exact implementation artifact is now selected again.
- `inferred`: the next Phase C move should be implementation of `C-S-33`, not
  another family comparison.

## 9. Verification Commands

- `git status --short --branch`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next invariant error slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-57` converts the `C-F-56` family win into one live
  exact implementation artifact: `C-S-33`.
- `inferred`: this is the right bounded next step because it removes the
  cleanest surviving nested invariant transport before revisiting the broader
  invariant `ok` or `recommend_revert` seams.
