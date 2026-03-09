# Kernel Math Slice C-B-3 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this is an intentional non-session manual branch, so the correct
  workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-83`).
- `observed`: the tree was clean before this slice and is clean after finalize.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: `ChallengeReport.gap_entries` was still stored internally as
  `list[str]` in `cortex/challenges.py:27-37`.
- `observed`: `_challenge_gap_entries(...)` reparsed those strings back into
  `ObjectiveGapEntry` values in `cortex/stop_signals.py:224-246`.
- `observed`: `ChallengeReport.to_dict()` already serialized outward payloads
  separately in `cortex/challenges.py:39-50`.
- `inferred`: that made the internal string list a real representation
  weakness, not a necessary outward-compatibility seam.

## 4. First-Principles Framing

- `observed`: the hard stop verdict law remained unchanged in
  `cortex/stop_policy.py:15-79`.
- `observed`: the bounded action set remained unchanged in
  `cortex/stop_policy.py:114-118`.
- `inferred`: the smallest honest move was to carry challenge gap entries
  internally as `ObjectiveGapEntry` and serialize only when producing outward
  report payloads.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/challenges.py`
  - `cortex/stop_signals.py`
  - `cortex/objective_gap_entries.py`
- `observed`: exact primitive to disappear:
  - internal `ChallengeReport.gap_entries: list[str]`
  - reparsing of live `challenge_report.gap_entries` inside
    `_challenge_gap_entries(...)`
- `observed`: invariants that must not move:
  - outward `ChallengeReport.to_dict()["gap_entries"]` stays string-encoded
  - challenge gap taxonomy
  - objective-gap relation semantics
  - repair-target taxonomy
- `observed`: strongest nearby alternative that lost:
  - broader typed `gap_entries` changes across challenge + requirement + truth
    surfaces at once, because that would widen the slice before proving this
    concrete live seam could be removed.

## 6. Implementation

- `observed`: `ChallengeReport.gap_entries` is now typed internally as
  `list[ObjectiveGapEntry]` in `cortex/challenges.py:27-37`.
- `observed`: `ChallengeReport.to_dict()` now serializes through
  `serialize_gap_entries(...)` in `cortex/challenges.py:39-50`.
- `observed`: the enforcer now emits `ObjectiveGapEntry(...)` directly in
  `cortex/challenges.py:110-137`.
- `observed`: `_challenge_gap_entries(...)` now consumes typed entries through
  `normalize_gap_entries(...)` instead of reparsing strings in
  `cortex/stop_signals.py:224-246`.
- `observed`: helper support was added in `cortex/objective_gap_entries.py`:
  `normalize_gap_entries(...)` and `serialize_gap_entries(...)`.

## 7. Hardening Review

- `observed`: the live internal string transport is gone from
  `ChallengeReport.gap_entries`.
- `observed`: `_challenge_gap_entries(...)` no longer reparses
  `challenge_report.gap_entries` strings.
- `observed`: outward compatibility remains unchanged because
  `ChallengeReport.to_dict()` still emits encoded strings.
- `observed`: direct proof now distinguishes internal typedness from outward
  serialization in `tests/test_challenges.py:27-36`,
  `tests/test_challenges.py:96-111`, and `tests/test_challenges.py:134-148`.

## 8. Closure Review

- `observed`: the targeted primitive is gone and the outward contract is
  preserved.
- `observed`: no blocker-level defect remains inside this seam.
- `inferred`: this slice is closed because further work would widen into
  broader evidence algebra rather than continue the bounded challenge-report
  representation seam.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_challenges.py tests/test_stop_signals.py tests/test_stop_runtime.py`
  - `36 passed in 0.11s`
- `python3 -m pytest -q tests/test_core.py -k 'objective_gap or stop_observability or stop_runtime'`
  - `5 passed, 79 deselected in 0.48s`

## 10. Final Verdict

- `observed`: Slice C-B-3 is closed on the manual branch.
- `inferred`: the branch is back at a clean slice boundary and ready for the
  next candidate-selection pass.
