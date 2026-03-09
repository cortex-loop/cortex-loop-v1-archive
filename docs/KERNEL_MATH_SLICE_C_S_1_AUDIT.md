# Slice C-S-1 Audit — internal stop `proceed` primitive removal

## 1. Repo / workflow state

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: tree was clean before and after the slice.
- `observed`: this is an intentional manual-branch Phase C state, not a managed
  session branch.

## 2. Governing authority

- `observed`: active authority surfaces for this slice were:
  - `AGENTS.md`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_NOTE.md`
  - `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current grounded reality

- `observed`: `StopVerdict` stored `proceed` in `cortex/stop_policy.py:6-13`.
- `observed`: `compute_stop_outcome(...)` assigned `proceed` in
  `cortex/stop_policy.py:81-88`.
- `observed`: `StopPathOutcome` stored `proceed` in
  `cortex/stop_runtime.py:48-79`.
- `observed`: internal transport of that primitive was limited to
  `verdict.proceed -> outcome.proceed` and then outward response emission in
  `cortex/stop_runtime.py:371-401`, `cortex/stop_runtime.py:474-519`.
- `observed`: runtime/hook compatibility still depended on outward
  `result["proceed"]`, especially in `cortex/hooks/_shared.py:96-103`.

## 4. First-principles framing

- `observed`: the hard stop verdict already had stricter state/control fields:
  `session_status`, `recommend_revert`, `feedback_mode`, `terminate_session`,
  and `stop_stage`.
- `inferred`: internal `proceed` was redundant because it was derivable from the
  stronger fields, while the outward compatibility field could still be derived
  at response time.
- `observed`: this slice did not require broader object splitting, adapter
  changes, or release-surface changes.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/stop_policy.py`
  - `cortex/stop_runtime.py`
- `observed`: exact primitive to disappear:
  - `StopVerdict.proceed`
  - `StopPathOutcome.proceed`
  - direct `verdict.proceed -> outcome.proceed` transport
- `observed`: strongest nearby alternative that lost:
  - broader object split first, because it would widen the seam before proving a
    real internal primitive can disappear
- `observed`: invariants that must not move:
  - hard verdict law
  - bounded action set
  - outward response `proceed`
  - hook/runtime compatibility

## 6. Implementation

- `observed`: `StopVerdict` no longer contains `proceed` in
  `cortex/stop_policy.py:6-12`.
- `observed`: `compute_stop_outcome(...)` no longer assigns `proceed` in
  `cortex/stop_policy.py:60-87`.
- `observed`: `StopPathOutcome` no longer contains `proceed` in
  `cortex/stop_runtime.py:48-78`.
- `observed`: response payload now derives outward `proceed` through
  `_derived_stop_response_proceed(...)` in `cortex/stop_runtime.py:474-533`.
- `observed`: targeted tests were updated in:
  - `tests/test_stop_policy.py`
  - `tests/test_stop_runtime.py`

## 7. Hardening review

- `observed`: the old internal primitive is really gone from the live stop
  dataclasses.
- `observed`: the controller still exposes outward `proceed` in the stop
  response payload.
- `observed`: repo search over `cortex/` and `tests/` returned no live
  `verdict.proceed`, `outcome.proceed`, or internal `proceed: bool` declarations
  after the slice.
- `inferred`: this is a real primitive reduction, not “same complexity in
  prettier clothes,” because the redundant stored field no longer exists in the
  internal stop objects.
- `observed`: hooks still read outward `result["proceed"]` unchanged in
  `cortex/hooks/_shared.py:96-103`.

## 8. Closure review

- `observed`: the slice achieved its thesis:
  - removed redundant internal `proceed`
  - preserved outward `proceed`
  - left hard verdict law and bounded control untouched
- `inferred`: keeping the slice open would require broadening it into later
  state/object-model work, which is outside this exact seam.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_stop_policy.py tests/test_stop_runtime.py`
    - result: `11 passed in 0.04s`
  - `python3 -m pytest -q tests/test_hooks.py -k 'stop'`
    - result: `9 passed, 15 deselected in 0.25s`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: remove internal stop proceed primitive"`

## 10. Blockers vs non-blockers

- `observed`: no blocker-level defect remained inside this seam.
- `observed`: later-phase concerns that did not block closure:
  - broader state/object-model compression
  - heuristic/policy rationalization
  - evidence/deficit representation

## 11. Final verdict

- `observed`: Slice C-S-1 is closed on the manual branch.
- `inferred`: this was the best small state/object-model move because it removed
  a real internal primitive without widening the product or changing public
  behavior.
