# Kernel Math Slice C-S-30 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-51`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_30.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-51`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: the canonical truth report already preserved outward boolean
  truth through `report["ok"]` in `cortex/requirements.py:217-242`.
- `observed`: when truth claims are absent, `evaluate_truth_claims_payload(...)`
  already returned `report=None` and `gap=False` in `cortex/requirements.py:106-113`.
- `observed`: post-run `truth_claims.gap` was still read only by metadata,
  response payloads, `requirements_gate_gap`, and post-run verdict
  recomputation in
  `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:414-417`,
  `cortex/stop_runtime.py:515-518`,
  `cortex/stop_runtime.py:852`, and
  `cortex/core.py:394-396`.
- `inferred`: that made post-run `truth_claims.gap` redundant stop-object
  transport once the same truth was derived from the report.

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
- `inferred`: the smallest honest move was to keep pre-return truth-gap
  semantics untouched, then strip the nested post-run boolean and derive
  post-run truth from the already-canonical report surface.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_30.md`
  - `docs/KERNEL_MATH_SLICE_C_S_30_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - post-run transport of `TruthClaimsEvaluation.gap` through
    `StopPathOutcome`
  - reliance on `truth_claims.gap` after `run(...)` when the same post-run
    truth is derivable from `truth_claims.report`
- `observed`: invariants that could not move:
  - outward `truth_claims_report`
  - outward `truth_claims_gap`
  - `requirements_gate_gap` semantics
  - truth-claims taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - removing post-run `RequirementAuditEvaluation.gap`, because the requirement
    booleans remain more entangled with the surviving `missing` state.

## 6. Implementation

- `observed`: `StopPathRunner.run(...)` now sanitizes the returned truth-claims
  evaluation to `gap=False` after objective-gap assembly in
  `cortex/stop_runtime.py:307-312`.
- `observed`: post-run metadata and response payloads now derive
  `truth_claims_gap` from `truth_claims.report["ok"]` through
  `_derived_truth_claims_gap(...)` in `cortex/stop_runtime.py:803-807`.
- `observed`: post-run verdict recomputation now uses the same derived truth
  gap in `cortex/stop_runtime.py:852-853`.
- `observed`: `core.on_stop(...)` now derives post-run truth-gap state from the
  same helper in `cortex/core.py:394-396`.
- `observed`: focused proof now locks both key consequences:
  - the returned outcome from `run(...)` no longer carries truth-gap state in
    `tests/test_stop_runtime.py`
  - outward metadata and response surfaces still preserve
    `truth_claims_gap` through existing assertions in
    `tests/test_stop_runtime.py` and `tests/test_core.py`

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. All post-run
  readers now use report-derived truth rather than the nested boolean.
- `observed`: no-report behavior remains unchanged because
  `report is None -> gap False` is preserved by `_derived_truth_claims_gap(...)`.
- `observed`: outward truth-claims report, diagnostics, and warnings remain
  unchanged.
- `inferred`: this is a real state/object compression slice because the
  returned stop object no longer transports a post-run truth boolean that is
  already preserved by the report.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_30.md` is now consumed
  decision provenance after implementation.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-30`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "truth_claims or stop_runtime_context or objective_gap or requirement_audit"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive truth gap at the boundary"`

## 10. Final Verdict

- `observed`: Slice `C-S-30` removed post-run
  `TruthClaimsEvaluation.gap` transport from the returned stop outcome.
- `observed`: post-run truth-gap metadata, response payloads, and verdict
  recomputation now derive from the existing truth report.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
