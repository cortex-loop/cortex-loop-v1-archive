# Kernel Math Slice C-F-5 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-S-12`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_SLICE_C_S_12_AUDIT.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/requirements.py`, `cortex_ops_cli/gemini_hooks.py`, and
  `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: `C-S-12` returned the branch to a clean slice boundary, but the
  ledger still required a fresh candidate comparison before more
  implementation.
- `observed`: the main remaining structural pressure is still the broad
  `StopPathOutcome` surface in `cortex/stop_runtime.py:49-69`.
- `observed`: one surviving stop-object field,
  `strict_message_fallback_violation`, is currently stored internally even
  though the stop path already normalizes the same strict-fallback fact into
  `contract_diagnostic` and contract objective-gap taxonomy in
  `cortex/stop_runtime.py:123-131` and `cortex/stop_signals.py:214-220`.
- `observed`: the strongest nearby evidence-side competitor is now outward
  `requirement_audit_report["gap_entries"]` compatibility in
  `cortex/requirements.py:246-255`, which no longer improves internal deficit
  state.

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
- `inferred`: after `C-S-12`, the best next move is still more likely to come
  from bounded stop-object compression than from outward report-shape drift,
  provided the candidate removes a real primitive and preserves existing truth
  behavior.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_13.md`
  - `docs/KERNEL_MATH_SLICE_C-F-5_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared candidates:
  - internal `StopPathOutcome.strict_message_fallback_violation` transport
    removal
  - outward `requirement_audit_report["gap_entries"]` compatibility removal
- `observed`: selected winner:
  - `Slice C-S-13 — internal StopPathOutcome.strict_message_fallback_violation transport removal`
- `observed`: exact primitive expected to disappear if the selected slice is
  real:
  - internal `StopPathOutcome.strict_message_fallback_violation`
- `observed`: invariants that could not move:
  - outward metadata `strict_message_fallback_violation`
  - contract repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no stop-contract redesign
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]`, because it is now mainly
    outward compatibility drift rather than internal kernel compression.

## 6. Closure Review

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_13.md` now restores one
  explicit live next-slice artifact after `C-S-12`.
- `observed`: no runtime code moved in this slice.
- `observed`: this decision slice does not justify any realization-model score
  change because no runtime/product behavior changed.
- `inferred`: the branch is ready for one bounded implementation slice again,
  but only for the exact strict-message-fallback transport seam unless a new
  grounded comparison reopens the candidate set first.

## 7. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next stop contract slice"`

## 8. Final Verdict

- `observed`: Slice C-F-5 closes the post-`C-S-12` decision gap by selecting
  `C-S-13` as the live next implementation seam.
- `inferred`: this keeps Phase C moving by first-principles comparison instead
  of local momentum and keeps the next implementation target on one exact
  state/object-model primitive.
