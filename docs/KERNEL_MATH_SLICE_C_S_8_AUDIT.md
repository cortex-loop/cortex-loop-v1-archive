# Slice C-S-8 Audit — internal `objective_gap_reason` primitive removal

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

- `observed`: `classify_objective_gap_state(...)` still returned
  `(state, attempts, reason)` in `cortex/stop_signals.py:124-171`.
- `observed`: `StopPathOutcome` still stored `objective_gap_reason` internally
  in `cortex/stop_runtime.py:48-73`.
- `observed`: runtime only used that prose field for warning text and outward
  payload transport in `cortex/stop_runtime.py:342-349`,
  `cortex/stop_runtime.py:454-458`, and `cortex/stop_runtime.py:506-510`.
- `observed`: the actual prose was fully determined by the current
  `objective_gap_state`.
- `inferred`: this made `objective_gap_reason` a real stored prose primitive
  rather than a load-bearing internal control variable.

## 4. First-principles framing

- `observed`: hard verdict law remained owned by `cortex/stop_policy.py`.
- `observed`: the bounded action set and `stop_stage` remained unchanged.
- `inferred`: the kernel should store the actual objective-gap state and derive
  current explanatory prose from that state, not persist both as separate
  internal primitives.
- `observed`: outward `objective_gap_reason` remains a legitimate compatibility
  field and therefore had to stay visible in outward metadata/response.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - proof in `tests/test_stop_signals.py`, `tests/test_stop_runtime.py`,
    `tests/test_core.py`, and `tests/test_hooks.py`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.objective_gap_reason`
  - direct prose return value from `classify_objective_gap_state(...)`
- `observed`: strongest nearby alternative that lost:
  - broader object/state compression first, because it would widen the seam
    before proving this concrete stored prose primitive could disappear
- `observed`: invariants that could not move:
  - hard verdict law
  - bounded action set and `stop_stage`
  - current objective-gap taxonomy
  - outward `objective_gap_reason` compatibility field
  - warning behavior for `stagnant` and `terminal_identical_gap`

## 6. Implementation

- `observed`: `classify_objective_gap_state(...)` now returns only
  `(state, attempts)` in `cortex/stop_signals.py:124-150`.
- `observed`: `objective_gap_reason_for_state(...)` now owns the current prose
  mapping in `cortex/stop_signals.py:153-176`.
- `observed`: `StopPathOutcome.objective_gap_reason` was removed from
  `cortex/stop_runtime.py:48-72`.
- `observed`: warning emission now derives reason text from the surviving state
  in `cortex/stop_runtime.py:342-349`.
- `observed`: outward metadata and response now derive
  `objective_gap_reason` from the surviving state in
  `cortex/stop_runtime.py:454-458` and `cortex/stop_runtime.py:506-510`.
- `observed`: tests were updated to prove:
  - the classifier no longer transports prose in
    `tests/test_stop_signals.py:217-273`
  - the reason mapping remains exact in
    `tests/test_stop_signals.py:270-291`
  - the runtime outcome no longer stores `objective_gap_reason` in
    `tests/test_stop_runtime.py:137`, `tests/test_stop_runtime.py:175`, and
    `tests/test_stop_runtime.py:266`
  - outward response still exposes the same reason text in
    `tests/test_stop_runtime.py:258-269`

## 7. Hardening review

- `observed`: the old stored prose primitive is really gone from the live
  runtime object.
- `observed`: the classifier no longer transports prose as part of its
  internal return value.
- `observed`: outward `objective_gap_reason` compatibility remains intact
  because it is now derived from `objective_gap_state`.
- `observed`: targeted proof surfaces passed:
  - `python3 -m pytest -q tests/test_stop_signals.py tests/test_stop_runtime.py`
    - result: `25 passed in 0.07s`
  - `python3 -m pytest -q tests/test_core.py -k 'stop_observability or terminal_identical_gap or looped_stop_attempts or gap_change'`
    - result: `5 passed, 79 deselected in 0.51s`
  - `python3 -m pytest -q tests/test_hooks.py -k 'stop'`
    - result: `9 passed, 15 deselected in 0.37s`
- `inferred`: this is a real primitive reduction rather than a wrapper because
  both the stored field and the triple-return seam disappeared and were
  replaced by derivation from the stricter surviving state primitive.

## 8. Closure review

- `observed`: the slice achieved its exact thesis:
  - removed internal `objective_gap_reason`
  - removed the prose return from `classify_objective_gap_state(...)`
  - preserved outward `objective_gap_reason`
  - left hard verdict law and bounded control unchanged
- `observed`: no blocker-level defect remained inside this seam after the proof
  surface passed.
- `observed`: later-phase concerns that do not block closure:
  - broader state/object-model compression
  - evidence / deficit representation
  - heuristic / policy rationalization
- `inferred`: keeping the slice open would widen it beyond the chosen bounded
  prose-transport seam.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_stop_signals.py tests/test_stop_runtime.py`
  - `python3 -m pytest -q tests/test_core.py -k 'stop_observability or terminal_identical_gap or looped_stop_attempts or gap_change'`
  - `python3 -m pytest -q tests/test_hooks.py -k 'stop'`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: derive objective gap reason from state"`

## 10. Final verdict

- `observed`: slice `C-S-8` is closed on the manual branch.
- `observed`: publish/reconcile is not part of this pass.
