# Slice C-S-6 Audit — internal `StopPathOutcome.feedback_mode` removal

## 1. Repo / workflow state

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this was an intentional manual-branch Phase C state, not a
  managed session branch.
- `observed`: the tree was clean before the slice and is clean after finalize.

## 2. Governing authority

- `observed`: active authority surfaces for this slice were:
  - `AGENTS.md`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_NOTE.md`
  - `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION.md`

## 3. Current grounded reality

- `observed`: `StopPathOutcome` stored `feedback_mode` internally in
  `cortex/stop_runtime.py:48-66`.
- `observed`: the runtime built that field by directly transporting
  `verdict.feedback_mode` into the outcome object in
  `cortex/stop_runtime.py:367-384`.
- `observed`: close-session metadata and outward response then forwarded that
  stored field in `cortex/stop_runtime.py:437-458` and
  `cortex/stop_runtime.py:478-506`.
- `observed`: live runtime enforcement already depended on `session_status`,
  `stop_stage`, `objective_gap_state`, and `objective_gap_signature`, not on
  stored `outcome.feedback_mode`.
- `inferred`: this made internal `StopPathOutcome.feedback_mode` a real stored
  compatibility projection rather than a load-bearing runtime primitive.

## 4. First-principles framing

- `observed`: hard verdict law remained owned by `cortex/stop_policy.py`.
- `observed`: outward `feedback_mode` remains a valid compatibility field for
  hooks and bridges.
- `inferred`: the smallest honest move was to remove the internal
  `StopPathOutcome.feedback_mode` field and derive the outward field from the
  stronger surviving runtime primitives `session_status` and `stop_stage`.
- `observed`: this slice did not authorize removal of
  `StopVerdict.feedback_mode`.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - narrow compatibility proof in `tests/test_core.py`
- `observed`: exact primitive to disappear:
  - `StopPathOutcome.feedback_mode`
  - direct internal transport `verdict.feedback_mode -> outcome.feedback_mode`
- `observed`: strongest nearby alternative that lost:
  - broader evidence/representation and heuristic candidates, because this was
    the strongest remaining bounded object-model primitive-disappearance win
- `observed`: invariants that could not move:
  - hard verdict law in `cortex/stop_policy.py`
  - bounded action set and `stop_stage`
  - outward `feedback_mode` field in stop metadata/response
  - stuck detection behavior in hooks/bridges

## 6. Implementation

- `observed`: `StopPathOutcome.feedback_mode` was removed from
  `cortex/stop_runtime.py:48-66`.
- `observed`: outcome construction no longer stores `verdict.feedback_mode` in
  `cortex/stop_runtime.py:367-384`.
- `observed`: close-session metadata now derives outward `feedback_mode` by
  `_derived_feedback_mode(session_status=outcome.session_status,
  stop_stage=outcome.stop_stage)` in `cortex/stop_runtime.py:445-448`.
- `observed`: outward response now derives the same compatibility field in
  `cortex/stop_runtime.py:497-500`.
- `observed`: the bounded helper now lives in
  `cortex/stop_runtime.py:535-541`.
- `observed`: targeted tests were updated in `tests/test_stop_runtime.py`.
- `observed`: narrow kernel-math truth surfaces were synced in
  `docs/KERNEL_MATH_NOTE.md` and `docs/KERNEL_MATH_HARDENING_LEDGER.md`.

## 7. Hardening review

- `observed`: the old internal primitive is really gone from the live outcome
  object.
- `observed`: outward metadata and response still expose `feedback_mode`.
- `observed`: the new helper is the real live seam because both outward payload
  sites call it directly.
- `observed`: targeted proof surfaces passed:
  - `python3 -m pytest -q tests/test_stop_runtime.py`
    - result: `8 passed in 0.04s`
  - `python3 -m pytest -q tests/test_core.py -k 'stop_observability or contract_only_retries_escalate_without_loop_signal or detects_looped_stop_attempts_when_structural_signal_repeats or terminal_identical_gap'`
    - result: `5 passed, 79 deselected in 0.32s`
- `inferred`: this is a real primitive reduction rather than a wrapper because
  the stored runtime field disappeared while the outward compatibility field is
  now derived.

## 8. Closure review

- `observed`: the slice achieved its thesis:
  - removed internal `StopPathOutcome.feedback_mode`
  - preserved outward `feedback_mode`
  - left hard verdict law and bounded control unchanged
- `observed`: no blocker-level defect remained inside this seam after the proof
  surface passed.
- `observed`: later-phase concerns that do not block closure:
  - broader state/object-model compression
  - evidence / deficit representation
  - heuristic / policy rationalization
- `inferred`: keeping the slice open would widen it beyond the chosen bounded
  transport seam.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_stop_runtime.py`
  - `python3 -m pytest -q tests/test_core.py -k 'stop_observability or contract_only_retries_escalate_without_loop_signal or detects_looped_stop_attempts_when_structural_signal_repeats or terminal_identical_gap'`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: remove internal feedback mode transport"`

## 10. Blockers vs non-blockers

- `observed`: no blocker-level defect remained inside this seam.
- `observed`: non-blocking later-phase concerns:
  - broader state/object-model compression
  - evidence / deficit representation
  - heuristic / policy rationalization

## 11. Final verdict

- `observed`: Slice C-S-6 is closed on the manual branch.
- `inferred`: this was the best next small state/object-model move because it
  removed a real stored compatibility projection without widening into stop
  policy or broader runtime redesign.
