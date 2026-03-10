# Kernel Math Slice C-F-47 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-46`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_46.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py` and `cortex/requirements.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-46`, the branch remained at a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: `TruthClaimsEvaluation.report` already carries outward `errors`
  and `warnings` in `cortex/requirements.py:228-239`.
- `observed`: after `run(...)`, `truth_claims.warnings` is read only by
  `_derived_stop_warnings(...)` in `cortex/stop_runtime.py:686`.
- `observed`: post-run `RequirementAuditEvaluation.warnings` is a nearby
  similar seam, but the outward requirement report still does not preserve a
  `warnings` field in `cortex/requirements.py:246-255`.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the closure gate still says a new slice must clearly beat closure
  from the current clean boundary
  (`docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:115-137`).
- `inferred`: from this boundary, the smallest honest move is to choose the
  cleaner of the two remaining post-run warning transports rather than widen
  into outward report redesign or broader requirement/truth object reshaping.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_28.md`
  - `docs/KERNEL_MATH_SLICE_C-F-47_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - post-run `TruthClaimsEvaluation.warnings` transport
  - post-run `RequirementAuditEvaluation.warnings` transport
- `observed`: selected winner:
  - `Slice C-S-28 — remove post-run TruthClaimsEvaluation.warnings transport`
- `observed`: strongest exact reason:
  - the truth report already preserves enough information to reconstruct the
    same warning surface, making the nested truth warnings field the cleaner
    redundant post-run seam.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_28.md` now selects
  `C-S-28` from the clean `C-F-46` boundary and states the exact primitives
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
- `inferred`: the next Phase C move should be implementation of `C-S-28`, not
  another family comparison.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next truth warning slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-47` converts the `C-F-46` family win into one live
  exact implementation artifact: `C-S-28`.
- `inferred`: this is the right bounded next step because it removes the
  cleaner redundant truth-warning seam before revisiting the still-broader
  requirement-warnings candidate.
