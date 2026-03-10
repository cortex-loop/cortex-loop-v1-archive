# Kernel Math Slice C-F-42 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-41`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_41.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/requirements.py` and `cortex/stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-41`, the branch remained at a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: `TruthClaimsEvaluation.report` already carries outward
  diagnostics in `cortex/requirements.py:228-239`.
- `observed`: `TruthClaimsEvaluation.diagnostics` still rides through the
  returned stop object and is consumed post-run in metadata, response, and
  repair-target helpers in `cortex/stop_runtime.py:407-409`,
  `cortex/stop_runtime.py:503-506`, and `cortex/stop_runtime.py:1115-1118`.
- `observed`: `RequirementAuditEvaluation.diagnostics` is a nearby similar seam
  but the requirement object still retains more non-report post-run truth.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from this boundary, the smallest honest next move is to choose
  the cleaner of the two duplicated nested diagnostics transports rather than
  widen into a broader report-object redesign.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_26.md`
  - `docs/KERNEL_MATH_SLICE_C-F-42_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - post-run `TruthClaimsEvaluation.diagnostics` transport
  - post-run `RequirementAuditEvaluation.diagnostics` transport
- `observed`: selected winner:
  - `Slice C-S-26 — remove post-run TruthClaimsEvaluation.diagnostics transport`
- `observed`: strongest exact reason:
  - the truth-claims report already carries outward diagnostics and warnings,
    making the nested diagnostics field the cleaner redundant post-run seam.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_26.md` now selects
  `C-S-26` from the clean `C-F-41` boundary and states the exact primitives
  expected to disappear plus abort conditions.

## 7. Hardening Review

- `observed`: this slice kept implementation paused at the clean boundary and
  did not continue by momentum.
- `inferred`: that is the correct move because the strongest remaining gain is
  now exact seam selection inside the winning family, not immediate code.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: one live exact implementation artifact is now selected again.
- `inferred`: the next Phase C move should be implementation of `C-S-26`, not
  another family comparison.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next truth diagnostics slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-42` converts the `C-F-41` family win into one live
  exact implementation artifact: `C-S-26`.
- `inferred`: this is the right bounded next step because it removes the
  cleaner redundant nested diagnostics seam before revisiting the slightly more
  mixed requirement-audit candidate.
