# Kernel Math Slice C-F-44 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-43`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_43.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py` and `cortex/requirements.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-43`, the branch remained at a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: `RequirementAuditEvaluation.report` already carries outward
  diagnostics in `cortex/requirements.py:246-255`.
- `observed`: `RequirementAuditEvaluation.diagnostics` still rides through the
  returned stop object and is consumed post-run by metadata, response, and
  repair-target helpers in `cortex/stop_runtime.py:299-305`,
  `cortex/stop_runtime.py:410-411`,
  `cortex/stop_runtime.py:510-511`, and
  `cortex/stop_runtime.py:1082-1085`.
- `observed`: `RequirementAuditEvaluation.warnings` is a nearby similar seam,
  but it is still read directly by `_derived_stop_warnings(...)` in
  `cortex/stop_runtime.py:685` and is not preserved by the outward requirement
  report in `cortex/requirements.py:246-255`.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`).
- `inferred`: from this boundary, the smallest honest next move is to choose
  the cleaner of the two remaining requirement-audit nested transports rather
  than widen into outward report redesign or broader requirement-object
  reshaping.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_27.md`
  - `docs/KERNEL_MATH_SLICE_C-F-44_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - post-run `RequirementAuditEvaluation.diagnostics` transport
  - post-run `RequirementAuditEvaluation.warnings` transport
- `observed`: selected winner:
  - `Slice C-S-27 — remove post-run RequirementAuditEvaluation.diagnostics transport`
- `observed`: strongest exact reason:
  - the requirement report already carries outward diagnostics, making the
    nested diagnostics field the cleaner redundant post-run seam.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_27.md` now selects
  `C-S-27` from the clean `C-F-43` boundary and states the exact primitives
  expected to disappear plus abort conditions.

## 7. Hardening Review

- `observed`: this slice kept implementation paused at the clean boundary and
  did not continue by momentum.
- `inferred`: that is the correct move because the strongest remaining gain is
  now exact seam selection inside the winning family, not immediate code.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: one live exact implementation artifact is now selected again.
- `inferred`: the next Phase C move should be implementation of `C-S-27`, not
  another family comparison.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next requirement diagnostics slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-44` converts the `C-F-43` family win into one live
  exact implementation artifact: `C-S-27`.
- `inferred`: this is the right bounded next step because it removes the
  cleaner redundant nested diagnostics seam before revisiting the still-mixed
  requirement warnings candidate.
