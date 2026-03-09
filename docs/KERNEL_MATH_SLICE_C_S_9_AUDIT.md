# Slice C-S-9 Audit — internal `structured_stop_violation` primitive removal

## 1. Repo / workflow state

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this was an intentional manual-branch Phase C state, not a
  managed session branch.
- `observed`: the branch began this pass dirty because an unfinished stop-runtime
  transport slice was already in progress.
- `inferred`: the highest-integrity move was to finish that active slice rather
  than open a new candidate.

## 2. Governing authority

- `observed`: active authority surfaces for this slice were:
  - `AGENTS.md`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_NOTE.md`
  - `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current grounded reality

- `observed`: `StopPathOutcome` still stored `structured_stop_violation`
  internally in `cortex/stop_runtime.py` before this slice.
- `observed`: the runtime already had a stricter surviving source for the same
  fact: `contract_diagnostic is not None`.
- `observed`: metadata and outward response only needed the compatibility field
  `structured_stop_violation`; they did not need a second stored copy on the
  internal outcome object.
- `observed`: executive failure recording in `cortex/core.py:388-399` also only
  needed the same derived fact.
- `inferred`: this made `StopPathOutcome.structured_stop_violation` a real
  stored compatibility projection rather than a load-bearing runtime primitive.

## 4. First-principles framing

- `observed`: hard verdict law remained owned by `cortex/stop_policy.py`.
- `observed`: the bounded action set and `stop_stage` law remained unchanged.
- `inferred`: the smallest honest move was to remove internal
  `StopPathOutcome.structured_stop_violation` and derive the outward/internal
  compatibility field from the stricter surviving primitive
  `contract_diagnostic is not None`.
- `observed`: this slice did not authorize any repair-target redesign,
  objective-gap change, runtime-adapter work, or release work.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - proof in `tests/test_stop_runtime.py`, `tests/test_core.py`,
    `tests/test_hooks.py`, and `tests/test_gemini_hooks_bridge.py`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.structured_stop_violation`
  - direct transport of that stored field into executive failure recording,
    close-session metadata, and outward stop response
- `observed`: strongest nearby alternative that lost:
  - bundled removal of `repair_targets`, because it would have widened this
    slice beyond the smaller honesty gain around one derived boolean
- `observed`: invariants that could not move:
  - hard verdict law
  - bounded action set and `stop_stage`
  - outward `structured_stop_violation` compatibility field
  - executive stop-failure recording semantics

## 6. Implementation

- `observed`: `StopPathOutcome.structured_stop_violation` is gone from
  `cortex/stop_runtime.py:48-72`.
- `observed`: outcome construction no longer stores the field in
  `cortex/stop_runtime.py:357-381`.
- `observed`: `_derived_structured_stop_violation(...)` now owns the
  compatibility derivation in `cortex/stop_runtime.py:527-528`.
- `observed`: close-session metadata now derives
  `structured_stop_violation` from `contract_diagnostic` in
  `cortex/stop_runtime.py:422-424`.
- `observed`: outward response now derives `structured_stop_violation` from
  `contract_diagnostic` in `cortex/stop_runtime.py:477-479`.
- `observed`: executive failure recording now derives the same value directly in
  `cortex/core.py:388-399`.
- `observed`: tests were updated to prove:
  - the runtime outcome no longer stores `structured_stop_violation` in
    `tests/test_stop_runtime.py:132-133`,
    `tests/test_stop_runtime.py:182-183`,
    `tests/test_stop_runtime.py:291-292`, and
    `tests/test_stop_runtime.py:340-341`
  - outward metadata/response still expose correct values in
    `tests/test_stop_runtime.py:140`,
    `tests/test_stop_runtime.py:190`,
    `tests/test_stop_runtime.py:293`, and
    `tests/test_stop_runtime.py:342`
  - live core stop observability still exposes the field in
    `tests/test_core.py:650`, `tests/test_core.py:715`,
    `tests/test_core.py:986`, `tests/test_core.py:999`,
    `tests/test_core.py:1019`, `tests/test_core.py:1029`, and
    `tests/test_core.py:1362`

## 7. Hardening review

- `observed`: the old stored primitive is really gone from the runtime outcome
  object.
- `observed`: metadata, response payloads, and executive recording now all use
  the same derived fact instead of a stored runtime copy.
- `observed`: targeted proof surfaces passed:
  - `python3 -m pytest -q tests/test_stop_runtime.py`
    - result: `11 passed in 0.04s`
  - `python3 -m pytest -q tests/test_core.py -k 'structured_stop_violation or stop_observability'`
    - result: `1 passed, 83 deselected in 0.05s`
  - `python3 -m pytest -q tests/test_hooks.py -k 'structured_stop_violation or stop'`
    - result: `9 passed, 15 deselected in 0.28s`
  - `python3 -m pytest -q tests/test_gemini_hooks_bridge.py -k 'structured_stop_violation'`
    - result: `1 passed, 27 deselected in 0.02s`
- `inferred`: this is a real primitive reduction rather than a wrapper because
  the stored outcome field disappeared and no fallback alias survived.

## 8. Closure review

- `observed`: the slice achieved its exact thesis:
  - removed internal `StopPathOutcome.structured_stop_violation`
  - preserved outward `structured_stop_violation`
  - preserved executive recording semantics
  - left hard verdict law and bounded control unchanged
- `observed`: no blocker-level defect remained inside this seam after the proof
  surface passed.
- `observed`: later-phase concerns that do not block closure:
  - broader state/object-model compression
  - evidence / deficit representation
  - heuristic / policy rationalization
- `inferred`: keeping the slice open would widen it beyond the chosen boolean
  transport seam.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_stop_runtime.py`
  - `python3 -m pytest -q tests/test_core.py -k 'structured_stop_violation or stop_observability'`
  - `python3 -m pytest -q tests/test_hooks.py -k 'structured_stop_violation or stop'`
  - `python3 -m pytest -q tests/test_gemini_hooks_bridge.py -k 'structured_stop_violation'`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: derive structured stop violation from contract diagnostic"`

## 10. Final verdict

- `observed`: slice `C-S-9` is closed on the manual branch.
- `observed`: publish/reconcile is not part of this pass.
