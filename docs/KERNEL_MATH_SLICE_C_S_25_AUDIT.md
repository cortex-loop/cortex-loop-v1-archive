# Kernel Math Slice C-S-25 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-40`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_25.md`
- live code in `cortex/requirements.py`, `cortex/stop_signals.py`,
  `cortex/stop_runtime.py`, `tests/test_stop_runtime.py`,
  `tests/test_stop_signals.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-40`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: requirement gap truth was already consumed into
  `objective_gap_signature` before outcome assembly in
  `cortex/stop_runtime.py:224-233` through `_requirement_gap_entries(...)` in
  `cortex/stop_signals.py:233-239`.
- `observed`: after `run(...)`, the only live read of
  `RequirementAuditEvaluation.details` was `details["ok"]` in
  `cortex/stop_runtime.py:403`.
- `observed`: outward requirement truth already remained available through
  `RequirementAuditEvaluation.report` in `cortex/requirements.py:235-244`.
- `inferred`: that made post-run `details` transport redundant stop-object
  state rather than irreducible kernel state.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains bounded in
  `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains unchanged in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to keep typed requirement details
  only long enough to build the canonical gap signature, then strip them from
  the returned outcome and derive metadata `requirement_audit_ok` from
  surviving outward/report or missing-state truth.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_25.md`
  - `docs/KERNEL_MATH_SLICE_C_S_25_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - post-run transport of `RequirementAuditEvaluation.details` through
    `StopPathOutcome`
  - reliance on `details.get("ok")` after `run(...)`
- `observed`: invariants that could not move:
  - outward `requirement_audit_report`
  - outward `requirement_audit_diagnostics`
  - requirement gap taxonomy
  - requirement warnings
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - removing `StopPathOutcome.invariant_report`, because it still carries live
    outward report, warning, executive-memory, repair-target, and policy input.

## 6. Implementation

- `observed`: `StopPathRunner.run(...)` now sanitizes the returned requirement
  audit to `details=None` after gap assembly in
  `cortex/stop_runtime.py:299-316`.
- `observed`: `close_session_metadata(...)` now derives
  `requirement_audit_ok` from surviving report/missing truth through
  `_derived_requirement_audit_ok(...)` in `cortex/stop_runtime.py:403` and
  `cortex/stop_runtime.py:764-769`.
- `observed`: the requirement-gap path used for `objective_gap_signature`
  remains unchanged before outcome assembly in
  `cortex/stop_runtime.py:224-233` and `cortex/stop_signals.py:233-239`.
- `observed`: focused proof now locks both key consequences:
  - returned outcomes from `run(...)` no longer carry requirement details in
    `tests/test_stop_runtime.py:707-738`
  - outward metadata still preserves `requirement_audit_ok=False` on both real
    audit gaps and missing required audits in `tests/test_core.py:1438-1492`

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. No live
  post-run consumer still required requirement-only internals beyond report,
  gap, missing, diagnostics, and warnings.
- `observed`: outward requirement report compatibility remains unchanged
  because `RequirementAuditEvaluation.report` still carries public truth at the
  boundary.
- `observed`: requirement gap extraction continues to use typed internal
  `details["gap_entries"]` before the outcome is returned, so the slice did
  not widen into requirement-gap redesign.
- `inferred`: this is a real state/object compression slice because the
  returned stop object no longer transports nested requirement internals that
  cease to be kernel state after gap assembly.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_25.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not
  materially change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-25`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "requirement_audit or stop_runtime_context or challenge_diagnostics or objective_gap"`
  - `16 passed, 90 deselected in 0.96s`
- `python3 -m pytest -q tests/test_stop_signals.py tests/test_requirements.py`
  - `43 passed in 0.08s`

## 10. Final Verdict

- `observed`: Slice `C-S-25` removed post-run
  `RequirementAuditEvaluation.details` transport from the returned stop
  outcome.
- `observed`: `requirement_audit_ok` now derives from surviving report/missing
  truth instead of nested details transport.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
