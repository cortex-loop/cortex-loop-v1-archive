# Kernel Math Slice C-S-31 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-53`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_31.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-53`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: the returned stop object still carried
  `RequirementAuditEvaluation.gap` post-run in `cortex/stop_runtime.py:299-305`.
- `observed`: after `run(...)`, `requirement_audit.gap` was read only by
  metadata, response payloads, and `requirements_gate_gap` composition in
  `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:412-413`,
  `cortex/stop_runtime.py:516-518`, and
  `cortex/core.py:394-396`.
- `observed`: the outward requirement report already preserved the same audit
  truth via `report["ok"]` in `cortex/requirements.py:246-255`.
- `observed`: `_derived_requirement_audit_ok(...)` already derived the same
  report-based truth plus missing-state behavior in
  `cortex/stop_runtime.py:771-776`.
- `inferred`: that made post-run `requirement_audit.gap` redundant stop-object
  transport once the same truth could be derived from the report.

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
- `inferred`: the smallest honest move was to keep pre-return requirement-gap
  semantics untouched, then strip the nested post-run boolean and derive every
  post-run requirement-gap surface from the already-canonical report.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_31.md`
  - `docs/KERNEL_MATH_SLICE_C_S_31_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - post-run transport of `RequirementAuditEvaluation.gap` through
    `StopPathOutcome`
  - reliance on `requirement_audit.gap` after `run(...)` when the same post-run
    truth is derivable from `requirement_audit.report`
- `observed`: invariants that could not move:
  - outward `requirement_audit_report`
  - outward `requirement_audit_gap`
  - outward `requirements_gate_gap`
  - outward `requirement_audit_missing`
  - requirement taxonomy
  - requirement warnings
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternatives that lost:
  - removing post-run `RequirementAuditEvaluation.missing`, because the
    no-report requirement state is still more entangled
  - removing post-run `RequirementAuditEvaluation.warnings`, because warnings
    still carry unique outward humane text

## 6. Implementation

- `observed`: `StopPathRunner.run(...)` now sanitizes the returned requirement
  evaluation to `gap=False` after objective-gap assembly in
  `cortex/stop_runtime.py:299-307`.
- `observed`: post-run metadata now derives `requirement_audit_gap` from the
  report through `_derived_requirement_audit_gap(...)` in
  `cortex/stop_runtime.py:373-375` and `cortex/stop_runtime.py:780-783`.
- `observed`: response payloads now derive both `requirement_audit_gap` and
  `requirements_gate_gap` from the same helper in
  `cortex/stop_runtime.py:516-518`.
- `observed`: post-run verdict recomputation now uses the same derived
  requirement gap in `cortex/stop_runtime.py:858-865`.
- `observed`: `core.on_stop(...)` now derives post-run requirement-gap state
  from the same helper in `cortex/core.py:394-398`.
- `observed`: focused proof now locks both key consequences:
  - the returned outcome from `run(...)` no longer carries requirement-gap
    state in `tests/test_stop_runtime.py:743-790`
  - outward metadata and response surfaces still preserve
    `requirement_audit_gap` through existing assertions in
    `tests/test_stop_runtime.py:150-173`,
    `tests/test_stop_runtime.py:229-238`, and
    `tests/test_core.py:1434-1453`

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. All post-run
  readers now use report-derived truth rather than the nested boolean.
- `observed`: the no-report requirement case remains unchanged because
  `_derived_requirement_audit_gap(...)` returns `False` when `report is None`,
  preserving the prior semantics where missing requirement audits affect
  `requirement_audit_missing` rather than `requirement_audit_gap`.
- `observed`: outward requirement report and diagnostics remain unchanged.
- `inferred`: this is a real state/object compression slice because the
  returned stop object no longer transports a post-run requirement boolean that
  is already preserved by the report.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_31.md` is now consumed
  decision provenance after implementation.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-31`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py -k "requirement_audit or stop_runtime_context"`
- `python3 -m pytest -q tests/test_core.py -k "requirement_audit or stop_runtime_context or objective_gap or truth_claims"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive requirement gap at the boundary"`

## 10. Final Verdict

- `observed`: Slice `C-S-31` removed post-run
  `RequirementAuditEvaluation.gap` transport from the returned stop outcome.
- `observed`: post-run requirement-gap metadata, response payloads, and verdict
  recomputation now derive from the existing requirement report.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
