# Kernel Math Slice Audit: C-H-3

Date: 2026-03-10

## 1. Repo / workflow state

- `observed`: the slice ran on the explicit manual branch
  `codex/kernel-math-method-hardening`, not on canonical `main`.
- `observed`: the branch started from a clean tree and stayed inside one bounded
  heuristic/policy seam.
- `observed`: local `main` was behind `origin/main` at slice start, so staying
  on the explicit manual branch was the correct workflow choice under
  `AGENTS.md`.

## 2. Authority surfaces read / missing

- `observed`: read:
  - `AGENTS.md`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_NOTE.md`
  - `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: no required authority file for this slice was missing.
- `observed`: no material doc-vs-code contradiction was found for the chosen
  seam.

## 3. Current grounded reality

- `observed`: before this slice, the retry seam emitted the decision code
  `no_delta` in `cortex/retry.py:110`.
- `observed`: the live kernel warning still said "no delta detected" in
  `cortex/core.py:339-340`.
- `observed`: that branch only fired when a delta-sensitive failure repeated
  with no `changed_files` or `updated_files` payload entries in both the
  previous and current failure path (`cortex/retry.py:65-110`).
- `inferred`: the code did not observe generic "no delta"; it observed absence
  of objective file delta in the current retry payload seam.

## 4. First-principles framing

- `observed`: this slice is about honest retry suppression naming inside the
  humane support layer, not retry-budget redesign.
- `observed`: the hard truth boundary remains owned by `cortex/stop_policy.py`
  and was not a valid target for this slice (`cortex/stop_policy.py:16-88`,
  `cortex/stop_policy.py:115-127`).
- `inferred`: if the branch only knows that repeated delta-sensitive failures
  arrived without objective file delta, then the retry primitive should say
  exactly that.
- `observed`: the slice was not allowed to alter retry budgets, failure
  classification, storage schema, or stop-boundary control law.

## 5. Slice decision artifact

- `observed`: chosen seam = retry objective-file-delta suppression naming and
  live kernel warning surface in:
  - `cortex/retry.py`
  - `cortex/core.py`
- `observed`: target files were:
  - `cortex/retry.py`
  - `cortex/core.py`
  - `tests/test_retry.py`
  - `tests/test_core.py`
  - active-authority truth surfaces only where they still described
    `no_delta` as a current live concern
  - slice-local audit/ledger docs
- `observed`: primitive expected to disappear = the live retry decision code
  `no_delta` and the generic "no delta detected" warning text.
- `observed`: invariants that had to remain unchanged:
  - retry budgets and reason-specific ceilings
  - hard-stop retry behavior
  - failure classification taxonomy
  - retry storage schema and persistence semantics
  - stop-boundary verdict/control law
- `observed`: strongest nearby alternatives that lost:
  - graveyard weighting first, because it is still heuristic but less directly
    tied to a literal overclaiming primitive
  - broader retry-budget redesign first, because it is real later work but
    wider than the current naming-honesty seam
  - state/object-model work first, because it is cleaner-looking but not the
    best next small honesty gain

## 6. Implementation

- `observed`: the retry seam now emits `no_objective_file_delta` in
  `cortex/retry.py:105-113`.
- `observed`: the live kernel warning now says "no objective file delta
  detected" in `cortex/core.py:339-341`.
- `observed`: helper and constant vocabulary inside the retry seam now names
  objective file delta explicitly in `cortex/retry.py:22-23`,
  `cortex/retry.py:65-68`, and `cortex/retry.py:241-310`.
- `observed`: exact files changed in the implementation seam were:
  - `cortex/retry.py`
  - `cortex/core.py`
  - `tests/test_retry.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_NOTE.md`

## 7. Hardening review

- `observed`: the new primitive is the real live seam:
  - `compute_retry_verdict(...)` now emits `no_objective_file_delta` in
    `cortex/retry.py:105-113`
  - `on_post_tool_use(...)` now warns on that exact decision code in
    `cortex/core.py:339-341`
- `observed`: the old live decision code `no_delta` no longer appears in
  `cortex/` or `tests/`.
- `inferred`: this is not decorative renaming on top of the same live
  primitive; the live retry decision and the human-facing warning both now say
  what the branch actually observes.
- `observed`: targeted proof surface passed:
  - `python3 -m pytest -q tests/test_retry.py tests/test_core.py -k 'retry or objective_file_delta'`
    - result: `44 passed, 83 deselected in 1.52s`

## 8. Closure review

- `observed`: the slice did the exact job it claimed:
  - it removed the overclaiming retry decision code;
  - it replaced it with an objective-file-delta-specific retry primitive;
  - it kept retry budgets, reason-sensitive behavior, and hard-stop retry
    behavior unchanged.
- `observed`: remaining concerns are later-phase, not slice-local blockers:
  - retry-budget rationalization
  - graveyard weighting
  - broader state/object-model compression
- `inferred`: stopping here is integrity, not fatigue, because keeping the
  slice open would widen it beyond the chosen retry naming seam.

## 9. Publish / reconcile verdict

- `observed`: publish/reconcile is not part of this pass.
- `observed`: the correct workflow endpoint for the manual branch is local
  `finalize`, not PR publication by momentum.

## 10. Commands and proof

- `observed`: targeted retry/core proof:
  - `python3 -m pytest -q tests/test_retry.py tests/test_core.py -k 'retry or objective_file_delta'`
  - result: `44 passed, 83 deselected in 1.52s`

## 11. Final scope verdict

- `observed`: this slice stayed inside one heuristic/policy seam.
- `observed`: release work remained parked.
- `observed`: no broader retry redesign, state/object-model work, or release
  work was pulled in.
- `inferred`: Slice C-H-3 is ready for local finalize and later manual-branch
  publication/reconciliation if desired.
