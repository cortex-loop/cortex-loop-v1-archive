# Kernel Math Slice C-S-29 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-49`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_29.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-49`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: canonical truth-claim gap entries already fed
  `objective_gap_signature` before the returned outcome was built in
  `cortex/stop_runtime.py:224-234`.
- `observed`: `_truth_claims_gap_entries(...)` read `truth_claims.gap_entries`
  only while assembling objective gaps in `cortex/stop_signals.py:242-249`.
- `observed`: repo search showed no post-run consumer of
  `outcome.truth_claims.gap_entries`.
- `inferred`: that made post-run `truth_claims.gap_entries` dead transport on
  the returned stop object rather than irreducible stop-time kernel state.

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
- `inferred`: the smallest honest move was to keep canonical typed truth gap
  entries only long enough to build `objective_gap_signature`, then strip the
  nested list from the returned outcome.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_29.md`
  - `docs/KERNEL_MATH_SLICE_C_S_29_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - post-run transport of `TruthClaimsEvaluation.gap_entries` through
    `StopPathOutcome`
  - reliance on the nested `truth_claims.gap_entries` field after
    `objective_gap_signature` assembly
- `observed`: invariants that could not move:
  - truth-claims taxonomy
  - canonical pre-return `objective_gap_signature`
  - outward `truth_claims_report`
  - outward `truth_claims_diagnostics`
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - removing post-run `TruthClaimsEvaluation.gap`, because that boolean still
    has several live post-run consumers.

## 6. Implementation

- `observed`: `StopPathRunner.run(...)` now sanitizes the returned truth-claims
  evaluation to `gap_entries=[]` after objective-gap assembly in
  `cortex/stop_runtime.py:307-312`.
- `observed`: the canonical pre-return truth-gap path remains unchanged:
  `objective_gap_signature` still consumes typed truth gap entries before the
  post-run outcome is assembled in `cortex/stop_runtime.py:224-234` and
  `cortex/stop_signals.py:242-249`.
- `observed`: focused proof now locks both key consequences:
  - the returned outcome from `run(...)` no longer carries truth gap entries in
    `tests/test_stop_runtime.py`
  - `objective_gap_signature["truth_claims"]` remains unchanged in
    `tests/test_stop_runtime.py`

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. No live
  post-run consumer needed `truth_claims.gap_entries` after
  `objective_gap_signature` assembly.
- `observed`: outward truth-claims report compatibility remains unchanged.
- `observed`: outward truth diagnostics and warnings remain unchanged because
  they derive from the report, not the nested gap-entry list.
- `inferred`: this is a real state/object compression slice because the
  returned stop object no longer transports canonical truth gap entries after
  they have already been consumed into the kernel deficit state.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_29.md` is now consumed
  decision provenance after implementation.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-29`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py -k "truth_claims or stop_runtime_context"`
- `python3 -m pytest -q tests/test_core.py -k "truth_claims or objective_gap or stop_runtime_context or requirement_audit"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: remove post-run truth gap entries"`

## 10. Final Verdict

- `observed`: Slice `C-S-29` removed post-run
  `TruthClaimsEvaluation.gap_entries` transport from the returned stop outcome.
- `observed`: canonical truth gap entries still feed `objective_gap_signature`
  before the returned outcome is sanitized.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
