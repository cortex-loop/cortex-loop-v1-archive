# Kernel Math Slice C-B-7 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-22`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_7.md`
- live code in `cortex/challenges.py`, `cortex/stop_signals.py`,
  `cortex/stop_runtime.py`, and `cortex/stop_policy.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-22`, the branch had a live exact implementation target
  inside the `evidence / deficit representation` family rather than a fresh
  candidate question.
- `observed`: missing and invalid-shape no-report challenge cases already
  produced structured diagnostic `gap_entries` in `cortex/challenges.py:139-160`.
- `observed`: `build_objective_gap_signature(...)` still accepted a second
  `missing_challenge_coverage` input in `cortex/stop_signals.py:58-80` even
  though `_challenge_gap_entries(...)` already preferred structured challenge
  diagnostic entries in `cortex/stop_signals.py:220-240`.
- `observed`: the local boolean still mattered to the hard verdict law in
  `cortex/stop_policy.py:13-55`, but not to the truthful challenge deficit
  object.
- `inferred`: that made the boolean transport into objective-gap assembly a
  duplicated internal deficit path rather than an irreducible part of `D_t`.

## 4. First-Principles Framing

- `observed`: the ideal formal target still defines irreducible stop-time state
  as `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete parallel deficit-representation paths
  where canonical evidence already exists in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to make no-report challenge deficits
  come only from structured challenge diagnostics inside objective-gap
  assembly, while leaving the local challenge-gate boolean untouched for
  policy.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - `tests/test_stop_signals.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_7.md`
  - `docs/KERNEL_MATH_SLICE_C_B_7_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - internal `missing_challenge_coverage` transport into
    `build_objective_gap_signature(...)`
  - boolean fallback branch inside `_challenge_gap_entries(...)`
- `observed`: invariants that could not move:
  - local `missing_challenge_coverage` boolean for `compute_stop_outcome(...)`
  - outward `challenge_coverage_missing`
  - outward `challenge_diagnostics`
  - missing vs `invalid_shape` challenge taxonomy
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - removing challenge-diagnostic reparsing altogether, because the repo still
    lacks a bounded typed no-report replacement for those same missing/invalid
    challenge cases.

## 6. Implementation

- `observed`: `build_objective_gap_signature(...)` no longer accepts
  `missing_challenge_coverage` in `cortex/stop_signals.py:58-89`.
- `observed`: `_challenge_gap_entries(...)` now reads no-report challenge
  deficits only from structured diagnostics in `cortex/stop_signals.py:220-240`.
- `observed`: stop runtime no longer passes a second missing-coverage boolean
  into objective-gap construction in `cortex/stop_runtime.py:254-264`.
- `observed`: outward `challenge_coverage_missing` remains derived from
  objective-gap signature plus challenge-policy config in
  `cortex/stop_runtime.py:474-478` and `cortex/stop_runtime.py:609-624`.
- `observed`: proof now locks both halves of the seam:
  - structured invalid-shape and missing challenge gaps now drive objective-gap
    construction in `tests/test_stop_signals.py:492-547`
  - outward missing-coverage behavior remains intact in
    `tests/test_stop_runtime.py:559-580` and `tests/test_core.py:831-853`

## 7. Hardening Review

- `observed`: the hard verdict law still uses the local
  `missing_challenge_coverage` boolean in `cortex/stop_policy.py:13-55`; this
  slice only removed its duplicated transport into challenge deficit assembly.
- `observed`: missing and invalid-shape no-report challenge taxonomy stays
  encoded through structured diagnostics from `cortex/challenges.py:139-160`.
- `inferred`: this is a real evidence / deficit representation slice because it
  removes one internal parallel deficit path without weakening humane challenge
  explanation or hard challenge gating.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_7.md` is now consumed
  decision provenance rather than a live next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime behavior did not materially change.
- `inferred`: fresh candidate comparison should reopen before any further Phase
  C implementation rather than assuming the next seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_signals.py tests/test_core.py -k "challenge_coverage or objective_gap or stop_runtime_context"`
  - `23 passed, 82 deselected in 0.50s`
- `python3 -m pytest -q tests/test_stop_runtime.py -k "challenge_coverage_missing or stop_runtime_context"`
  - `1 passed, 15 deselected in 0.05s`
- `python3 -m pytest -q tests/test_core.py -k "challenge_coverage_missing or missing_challenge or challenge_coverage"`
  - `4 passed, 80 deselected in 0.17s`
- `python3 scripts/repo_workflow.py finalize --message "kernel: remove duplicate challenge deficit transport"`

## 10. Final Verdict

- `observed`: Slice C-B-7 removed the duplicated internal
  `missing_challenge_coverage` transport from challenge-deficit assembly while
  preserving outward challenge coverage compatibility.
- `inferred`: this moves the challenge part of `D_t` closer to one canonical
  structured evidence path without widening into challenge-policy or outward
  payload redesign.
