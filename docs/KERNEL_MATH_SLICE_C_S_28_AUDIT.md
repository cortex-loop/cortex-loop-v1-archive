# Kernel Math Slice C-S-28 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-47`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_28.md`
- live code in `cortex/requirements.py`, `cortex/stop_runtime.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-47`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: outward truth-claims report data already carried `errors` and
  `warnings` in `cortex/requirements.py:228-239`.
- `observed`: after `run(...)`, post-run `truth_claims.warnings` was read only
  by `_derived_stop_warnings(...)` in `cortex/stop_runtime.py:686`.
- `inferred`: that made post-run `truth_claims.warnings` redundant stop-object
  transport rather than irreducible kernel state, because the same warning
  wording can be reconstructed from the report.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains bounded in
  `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains unchanged in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to keep truth-claims warning
  ingredients only inside the canonical report after gap assembly, then strip
  the composed warnings list from the returned outcome and derive post-run
  warning usage from the report.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_28.md`
  - `docs/KERNEL_MATH_SLICE_C_S_28_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - post-run transport of `TruthClaimsEvaluation.warnings` through
    `StopPathOutcome`
  - reliance on `truth_claims.warnings` after `run(...)`
- `observed`: invariants that could not move:
  - outward `truth_claims_report`
  - truth-claims warning wording
  - warning ordering
  - truth-claims taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - removing post-run `RequirementAuditEvaluation.warnings`, because outward
    requirement reports still do not preserve warnings.

## 6. Implementation

- `observed`: `StopPathRunner.run(...)` now sanitizes the returned truth-claims
  evaluation to `warnings=[]` after gap assembly in
  `cortex/stop_runtime.py:307-312`.
- `observed`: `_derived_stop_warnings(...)` now derives truth-claims warning
  text from the surviving truth report via
  `_derived_truth_claims_warnings(...)` in
  `cortex/stop_runtime.py:686` and
  `cortex/stop_runtime.py:802-819`.
- `observed`: focused proof now locks both key consequences:
  - the returned outcome from `run(...)` no longer carries truth warnings in
    `tests/test_stop_runtime.py:798-831`
  - outward stop warnings still preserve the same truth-warning wording from
    report-derived state in `tests/test_stop_runtime.py:260-276`

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. No live
  post-run consumer still needed warning text unavailable from
  `truth_claims.report["errors"]` plus `truth_claims.report["warnings"]`.
- `observed`: outward truth-claims report compatibility remains unchanged.
- `observed`: warning ordering remains stable because the derived helper
  reconstructs the same "reported gaps" prefix first and then "note" warnings.
- `inferred`: this is a real state/object compression slice because the
  returned stop object no longer transports nested truth warnings once report
  assembly is complete.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_28.md` is now consumed
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-28`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "truth_claims or stop_runtime_context or objective_gap or requirement_audit"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive truth warnings at the boundary"`

## 10. Final Verdict

- `observed`: Slice `C-S-28` removed post-run
  `TruthClaimsEvaluation.warnings` transport from the returned stop outcome.
- `observed`: outward stop warnings now derive the same truth warning wording
  from `truth_claims.report["errors"]` plus `truth_claims.report["warnings"]`
  instead of the nested field.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
