# Slice C-S-7 Audit — internal `StopVerdict.feedback_mode` removal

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

## 3. Current grounded reality

- `observed`: `StopVerdict` still stored `feedback_mode` internally in
  `cortex/stop_policy.py:6-10`.
- `observed`: `compute_stop_outcome(...)` still populated that field directly
  in `cortex/stop_policy.py:59-81`.
- `observed`: no live runtime code consumed `verdict.feedback_mode`; runtime
  metadata and response had already moved to derived `feedback_mode` in
  `cortex/stop_runtime.py:445-449` and `cortex/stop_runtime.py:497-501`.
- `observed`: the remaining direct uses were stop-policy tests asserting the
  verdict field.
- `inferred`: this made `StopVerdict.feedback_mode` a real stored compatibility
  projection rather than a load-bearing internal control primitive.

## 4. First-principles framing

- `observed`: hard verdict law remained owned by `cortex/stop_policy.py`.
- `observed`: outward `feedback_mode` remains a valid compatibility field for
  hooks and bridges.
- `inferred`: the smallest honest move was to remove internal
  `StopVerdict.feedback_mode` and keep outward `feedback_mode` derived from the
  stronger surviving stop primitives.
- `observed`: this slice did not authorize stop-runtime rewrite, bridge
  updates, or broader object-model redesign.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/stop_policy.py`
  - `tests/test_stop_policy.py`
  - bounded compatibility proof in `tests/test_stop_runtime.py`,
    `tests/test_core.py`, and `tests/test_hooks.py`
- `observed`: exact primitive to disappear:
  - `StopVerdict.feedback_mode`
- `observed`: strongest nearby alternative that lost:
  - broader evidence/representation and heuristic candidates, because this was
    the strongest remaining bounded state/object-model primitive-disappearance
    win after `C-S-6`
- `observed`: invariants that could not move:
  - hard verdict law in `cortex/stop_policy.py`
  - bounded action set and `stop_stage`
  - outward `feedback_mode` field in stop metadata/response
  - stuck detection behavior in hooks/bridges

## 6. Implementation

- `observed`: `StopVerdict.feedback_mode` was removed from
  `cortex/stop_policy.py:6-9`.
- `observed`: `compute_stop_outcome(...)` no longer stores the field in
  `cortex/stop_policy.py:59-79`.
- `observed`: stop-policy tests now derive compatibility `feedback_mode` from
  the surviving verdict fields in `tests/test_stop_policy.py:13-20`.
- `observed`: stop-policy tests now assert the internal field is absent in
  `tests/test_stop_policy.py:31-38`, `tests/test_stop_policy.py:54-58`,
  `tests/test_stop_policy.py:99-103`, `tests/test_stop_policy.py:123-127`,
  `tests/test_stop_policy.py:148-152`, and `tests/test_stop_policy.py:172-176`.
- `observed`: narrow kernel-math truth surfaces were synced in
  `docs/KERNEL_MATH_NOTE.md`,
  `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`, and
  `docs/KERNEL_MATH_HARDENING_LEDGER.md`.

## 7. Hardening review

- `observed`: the old internal primitive is really gone from the live verdict
  object.
- `observed`: outward metadata and response still expose `feedback_mode`
  through stop-runtime derivation.
- `observed`: targeted proof surfaces passed:
  - `python3 -m pytest -q tests/test_stop_policy.py`
    - result: `7 passed in 0.02s`
  - `python3 -m pytest -q tests/test_stop_runtime.py`
    - result: `8 passed in 0.02s`
  - `python3 -m pytest -q tests/test_core.py -k 'stop_observability'`
    - result: `1 passed, 83 deselected in 0.06s`
  - `python3 -m pytest -q tests/test_hooks.py -k 'stop'`
    - result: `9 passed, 15 deselected in 0.08s`
- `inferred`: this is a real primitive reduction rather than a wrapper because
  the stored verdict field disappeared and no live runtime code required a
  replacement internal alias.

## 8. Closure review

- `observed`: the slice achieved its thesis:
  - removed internal `StopVerdict.feedback_mode`
  - preserved outward `feedback_mode`
  - left hard verdict law and bounded control unchanged
- `observed`: no blocker-level defect remained inside this seam after the proof
  surface passed.
- `observed`: later-phase concerns that do not block closure:
  - broader state/object-model compression
  - evidence / deficit representation
  - heuristic / policy rationalization
- `inferred`: keeping the slice open would widen it beyond the chosen bounded
  stop-policy transport seam.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_stop_policy.py`
  - `python3 -m pytest -q tests/test_stop_runtime.py`
  - `python3 -m pytest -q tests/test_core.py -k 'stop_observability'`
  - `python3 -m pytest -q tests/test_hooks.py -k 'stop'`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: remove verdict feedback mode primitive"`
