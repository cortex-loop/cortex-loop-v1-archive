# Kernel Math Slice C-S-15 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass started from a clean tree on the manual branch.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_15.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_contract.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_15.md:68-126`
  identified one remaining stored stop-object transport field:
  internal `StopPathOutcome.stuck_declaration`.
- `observed`: the decision note required preserving outward
  `stuck_declared` / `stuck_declaration` while deleting the internal field, and
  required rejection if preservation needed raw payload reparsing or duplicate
  stuck normalization
  (`docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_15.md:183-190`).
- `observed`: the live stop contract already normalizes `stuck_declaration`
  once in `cortex/stop_contract.py:82-99` and
  `cortex/stop_contract.py:151-175`, and controller decisions already consume
  only the boolean fact directly from `stop_contract` in
  `cortex/stop_runtime.py:285-316` and `cortex/stop_runtime.py:319-334`.

## 4. First-Principles Framing

- `observed`: the ideal formalism still defines irreducible stop-time state as
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete broad mixed outcome transport outside
  that state where possible in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:336-350`.
- `observed`: the campaign rebaseline still identifies state/object-model
  structure as the main remaining elegance gap in
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:285-292`.
- `inferred`: `stuck_declaration` is already normalized contract state, not a
  second stop-time state primitive, so the honest move is to reuse
  `stop_contract` at the boundary rather than store the object on
  `StopPathOutcome`.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_15.md`
  - `docs/KERNEL_MATH_SLICE_C_S_15_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.stuck_declaration`
- `observed`: invariants that could not move:
  - outward response/metadata `stuck_declared`
  - outward response/metadata `stuck_declaration`
  - hard verdict law
  - bounded action set
  - stop-contract stuck normalization
  - objective-gap-state semantics for truthful stuck declarations
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]` compatibility removal,
    because it remained compatibility drift rather than internal stop-object
    compression.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `stuck_declaration` in
  `cortex/stop_runtime.py:49-66`.
- `observed`: `run(...)` still uses `stop_contract.stuck_declaration is not None`
  directly for verdict and objective-gap-state classification in
  `cortex/stop_runtime.py:285-316` and `cortex/stop_runtime.py:319-334`, but no
  longer stores the normalized object on the returned outcome in
  `cortex/stop_runtime.py:345-361`.
- `observed`: close-session metadata now derives outward
  `stuck_declared` / `stuck_declaration` from the existing `stop_contract` in
  `cortex/stop_runtime.py:378-416`.
- `observed`: stop response payload now derives the same outward stuck fields
  from `stop_contract` in `cortex/stop_runtime.py:454-475`.
- `observed`: focused proof now locks that the internal field is absent while
  outward metadata/response still preserve the stuck declaration object in
  `tests/test_stop_runtime.py:101-172`,
  `tests/test_stop_runtime.py:175-216`, and
  `tests/test_core.py:1866-1914`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not reparse raw payload fields and did not duplicate
  `_resolve_stuck_declaration(...)`.
- `observed`: the surviving outward stuck surfaces now derive from the existing
  normalized contract object that both boundary methods already receive, so the
  slice adds no new transport path.
- `observed`: the broader stop/core/bridge suite passed after the field
  removal, which is strong evidence that no hidden consumer still depends on
  internal `StopPathOutcome.stuck_declaration`.
- `inferred`: this is a real state/object-model compression slice because one
  stored stop-object field disappeared and the surviving outward behavior is
  now sourced from already-carried contract state.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_15.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary instead of assuming another stop-object seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "stuck_declaration or stop_runtime_context"`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive stuck declaration at the boundary"`

## 10. Final Verdict

- `observed`: Slice C-S-15 removed internal
  `StopPathOutcome.stuck_declaration` storage while preserving outward
  `stuck_declared` / `stuck_declaration` compatibility by reusing the existing
  normalized `stop_contract`.
- `inferred`: this moves the stop runtime closer to the target model where the
  stop object carries less overlapping transport outside irreducible `B_t`,
  `D_t`, and `M_t`, without widening into stop-contract redesign or outward
  response drift.
