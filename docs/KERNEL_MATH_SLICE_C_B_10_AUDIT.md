# Kernel Math Slice C-B-10 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-34`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_10.md`
- live code in `cortex/challenges.py`, `cortex/stop_signals.py`,
  `cortex/stop_runtime.py`, and `cortex/stop_policy.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-34`, the branch had one live exact implementation
  target inside the `evidence / deficit representation` family rather than a
  fresh candidate question.
- `observed`: `ChallengeEnforcer.evaluate(...)` already emitted canonical typed
  `ChallengeReport.gap_entries` on the report-present path in
  `cortex/challenges.py:126-136`.
- `observed`: `_challenge_gap_entries(...)` still carried a report-present
  fallback that recomputed challenge deficits from `missing_categories`,
  `unverified_categories`, and `uncheckable_categories` when
  `challenge_report.gap_entries` was empty in `cortex/stop_signals.py:226-239`.
- `observed`: outward `challenge_report`, `challenge_diagnostics`, and
  no-report challenge fallback still mattered to humane stop explanation and
  repair-target guidance in `cortex/stop_runtime.py:372-525` and
  `cortex/stop_runtime.py:711-717`.
- `inferred`: that made the report-present category-list fallback a live
  duplicated derivation seam in the challenge side of `D_t`, not merely a
  defensive edge case.

## 4. First-Principles Framing

- `observed`: the ideal formal target still defines irreducible stop-time state
  as `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove reparsing/duplicated deficit
  derivation where canonical typed state already exists in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to make the report-present challenge
  path read only from canonical typed `ChallengeReport.gap_entries`, while
  leaving outward challenge explanation and the no-report fallback untouched.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_signals.py`
  - `tests/test_challenges.py`
  - `tests/test_stop_signals.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_10.md`
  - `docs/KERNEL_MATH_SLICE_C_B_10_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - the report-present category-based fallback branch in
    `_challenge_gap_entries(...)`
  - internal use of `missing_categories`, `unverified_categories`, and
    `uncheckable_categories` as a secondary challenge-deficit carrier into `D_t`
    when `ChallengeReport.gap_entries` is already canonical
- `observed`: invariants that could not move:
  - outward `challenge_report.gap_entries`
  - outward `challenge_diagnostics`
  - no-report challenge fallback behavior
  - challenge taxonomy
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - the truth-claims `report["errors"]` invalid-shape fallback, because that
    seam is narrower and more edge-case than the report-present challenge
    fallback derivation.

## 6. Implementation

- `observed`: `_challenge_gap_entries(...)` now reads the report-present
  challenge side only from canonical typed `challenge_report.gap_entries` in
  `cortex/stop_signals.py:218-228`.
- `observed`: the report-present fallback branch that recomputed challenge
  deficits from category lists is gone from `cortex/stop_signals.py`.
- `observed`: proof now locks both sides of the seam:
  - `ChallengeEnforcer.evaluate(...)` still emits canonical typed report
    entries for missing categories in `tests/test_challenges.py:24-54`
  - `build_objective_gap_signature(...)` now ignores report-present category
    summaries when `gap_entries` are empty in
    `tests/test_stop_signals.py:538-568`

## 7. Hardening Review

- `observed`: outward challenge report serialization still uses
  `ChallengeReport.to_dict()` and preserves outward `gap_entries` compatibility
  in `cortex/challenges.py:37-50`.
- `observed`: outward `challenge_diagnostics` behavior and the no-report
  challenge fallback remain unchanged in `cortex/stop_runtime.py:379-483` and
  `cortex/stop_runtime.py:711-717`.
- `inferred`: this is a real evidence / deficit representation slice because it
  removes one duplicated report-present challenge-deficit derivation without
  changing stop-policy verdict semantics or humane outward challenge
  explanation.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_10.md` is now consumed
  decision provenance rather than a live next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime behavior did not materially change.
- `inferred`: fresh candidate comparison should reopen before any further Phase
  C implementation rather than assuming the next seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_challenges.py tests/test_stop_signals.py`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "challenge_diagnostics or challenge_coverage or objective_gap or stop_runtime_context"`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: remove report gap fallback derivation"`

## 10. Final Verdict

- `observed`: Slice `C-B-10` removed the report-present category-based fallback
  branch in `_challenge_gap_entries(...)` and stopped using challenge category
  summary lists as a secondary challenge-deficit carrier into `D_t`.
- `inferred`: this makes the report-present challenge side of `D_t` more
  canonical without widening into challenge-object redesign or outward contract
  churn.
