# Kernel Math Slice C-S-27 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-45`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_27.md`
- live code in `cortex/requirements.py`, `cortex/stop_runtime.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-45`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: outward requirement diagnostics already lived in
  `RequirementAuditEvaluation.report["diagnostics"]` at
  `cortex/requirements.py:246-255`.
- `observed`: after `run(...)`, post-run `requirement_audit.diagnostics` was
  read only by outward metadata, outward response, and requirement repair-target
  helpers in `cortex/stop_runtime.py:410-411`,
  `cortex/stop_runtime.py:510-511`, and
  `cortex/stop_runtime.py:1082-1085`.
- `inferred`: that made post-run `requirement_audit.diagnostics` redundant
  stop-object transport rather than irreducible kernel state.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit
  `X_t = (B_t, D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains bounded in
  `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains unchanged in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to keep requirement diagnostics only
  inside the canonical report after gap assembly, then strip them from the
  returned outcome and derive all post-run outward/repair-target usage from the
  report.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_27.md`
  - `docs/KERNEL_MATH_SLICE_C_S_27_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - post-run transport of `RequirementAuditEvaluation.diagnostics` through
    `StopPathOutcome`
  - reliance on `requirement_audit.diagnostics` after `run(...)`
- `observed`: invariants that could not move:
  - outward `requirement_audit_report`
  - outward `requirement_audit_diagnostics`
  - requirement taxonomy
  - requirement warnings
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - removing post-run `RequirementAuditEvaluation.warnings`, because warnings
    still carry unique outward humane text not preserved by the public report.

## 6. Implementation

- `observed`: `StopPathRunner.run(...)` now sanitizes the returned requirement
  evaluation to `diagnostics=[]` after gap assembly in
  `cortex/stop_runtime.py:299-324`.
- `observed`: `close_session_metadata(...)` and `response_payload(...)` now
  derive `requirement_audit_diagnostics` from the surviving requirement report
  via `_derived_requirement_audit_diagnostics(...)` in
  `cortex/stop_runtime.py:410-411`,
  `cortex/stop_runtime.py:510-511`, and
  `cortex/stop_runtime.py:779-788`.
- `observed`: requirement repair-target gap descriptions now read from the same
  derived report diagnostics in `cortex/stop_runtime.py:1082-1085`.
- `observed`: focused proof now locks both key consequences:
  - the returned outcome from `run(...)` no longer carries requirement
    diagnostics in `tests/test_stop_runtime.py:743-789`
  - outward metadata/response still preserve requirement diagnostics from the
    report in `tests/test_stop_runtime.py:115-199` and
    `tests/test_stop_runtime.py:202-255`

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. No live
  post-run consumer still needed diagnostics only available on
  `requirement_audit.diagnostics`.
- `observed`: outward requirement report compatibility remains unchanged because
  `RequirementAuditEvaluation.report` still carries the public diagnostic
  surface.
- `observed`: requirement gap extraction remains canonical before outcome
  assembly, so the slice did not widen into requirement report redesign.
- `inferred`: this is a real state/object compression slice because the
  returned stop object no longer transports nested requirement diagnostics once
  report assembly is complete.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_27.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-27`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
  - `24 passed in 0.45s`
- `python3 -m pytest -q tests/test_core.py -k "requirement_audit or stop_runtime_context or objective_gap or truth_claims"`
  - `19 passed, 65 deselected in 1.30s`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
  - `63 passed in 0.31s`

## 10. Final Verdict

- `observed`: Slice `C-S-27` removed post-run
  `RequirementAuditEvaluation.diagnostics` transport from the returned stop
  outcome.
- `observed`: outward requirement diagnostics and requirement repair-target
  wording now derive from `requirement_audit.report["diagnostics"]` instead of
  the nested field.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
