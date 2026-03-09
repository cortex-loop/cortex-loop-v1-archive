# Kernel Math Slice Audit: C-H-2

Date: 2026-03-09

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

- `observed`: before this slice, the objective-gap classifier emitted
  `misaligned` after three identical failed gaps at
  `cortex/stop_signals.py:157-165`.
- `observed`: runtime termination still keyed on that label in
  `cortex/stop_runtime.py:330-349`.
- `observed`: the state label was carried through downstream contract tests in
  `tests/test_core.py`, `tests/test_openai_app_server_bridge.py`,
  `tests/test_gemini_hooks_bridge.py`, and `tests/test_hooks.py`.
- `inferred`: the code only observed repeated identical unresolved-gap
  signatures, not goal misalignment in a stronger semantic sense.

## 4. First-principles framing

- `observed`: this slice is about honest stop-boundary naming and bounded
  terminal control, not threshold redesign.
- `observed`: the hard truth boundary remains owned by `cortex/stop_policy.py`
  and was not a valid target for this slice (`cortex/stop_policy.py:16-88`,
  `cortex/stop_policy.py:115-127`).
- `inferred`: after three identical unresolved gaps, the kernel honestly knows
  that the gap is still identical and that bounded terminal control now
  applies.
- `inferred`: it does not honestly know that the agent is goal-misaligned in a
  broader semantic sense.
- `observed`: the slice was not allowed to alter thresholds, objective-gap
  relation categories, repair-target taxonomy, runtime philosophy, or public
  release surfaces.

## 5. Slice decision artifact

- `observed`: chosen seam = terminal unchanged-gap state naming and runtime
  consumption in:
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
- `observed`: target files were:
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - targeted downstream contract tests
  - active-authority truth surfaces only where they still described
    `misaligned` as a current live concern
  - slice-local audit/ledger docs
- `observed`: primitive expected to disappear = the live `misaligned` terminal
  state label and its direct runtime-control dependency.
- `observed`: invariants that had to remain unchanged:
  - objective-gap relation taxonomy already landed in Candidate A
  - hard verdict law in `cortex/stop_policy.py:16-88`
  - bounded action set in `cortex/stop_policy.py:115-127`
  - truthful stuck suppression
  - unchanged-gap thresholds and bounded escalation structure
  - runtime/public behavior beyond the state label and its explanatory reason
- `observed`: strongest nearby alternatives that lost:
  - graveyard weighting first, because it is still heuristic but less directly
    tied to the stop-boundary control language
  - retry-budget/no-delta rationalization first, because it is broader and more
    branchy than the current naming seam
  - state/object-model split first, because it is cleaner-looking but not the
    best next small honesty gain

## 6. Implementation

- `observed`: the objective-gap classifier now emits
  `terminal_identical_gap` after three identical failed gaps in
  `cortex/stop_signals.py:157-165`.
- `observed`: runtime reconsideration/termination still use the same bounded
  threshold in `cortex/stop_runtime.py:330-349`, but now key on the new label.
- `observed`: the explanatory reason now says exactly what the kernel observes:
  the unresolved gap is still identical and bounded terminal control is
  triggered.
- `observed`: exact files changed in the implementation seam were:
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - `tests/test_stop_signals.py`
  - `tests/test_core.py`
  - `tests/test_openai_app_server_bridge.py`
  - `tests/test_gemini_hooks_bridge.py`
  - `tests/test_hooks.py`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 7. Hardening review

- `observed`: the new primitive is the real live seam:
  - `classify_objective_gap_state(...)` now emits
    `terminal_identical_gap` in `cortex/stop_signals.py:157-165`
  - runtime control consumes that label in
    `cortex/stop_runtime.py:330-349`
- `observed`: the old live `misaligned` label no longer appears in `cortex/` or
  the active unit / bridge proof tests; a legacy captured assisted-preview
  evidence artifact still preserves the pre-H2 label in
  `tests/fixtures/adapter_validation/openai/assisted_preview.json:66-69`, so it
  should not be read as current taxonomy proof.
- `inferred`: this is not decorative renaming on top of the same live
  primitive; the controller itself now terminates on the observation-faithful
  label.
- `observed`: targeted proof surfaces passed:
  - `python3 -m pytest -q tests/test_stop_signals.py tests/test_core.py -k 'objective_gap or terminal_identical or stagnant'`
    - result: `17 passed, 82 deselected in 0.65s`
  - `python3 -m pytest -q tests/test_openai_app_server_bridge.py -k 'terminal or substituted or objective_gap_state'`
    - result: `2 passed, 32 deselected in 0.11s`
  - `python3 -m pytest -q tests/test_gemini_hooks_bridge.py -k 'terminal_identical or stopReason'`
    - result: `1 passed, 27 deselected in 0.09s`
  - `python3 -m pytest -q tests/test_hooks.py -k 'terminal_stop_output'`
    - result: `1 passed, 37 deselected in 0.09s`

## 8. Closure review

- `observed`: the slice did the exact job it claimed:
  - it removed the overclaiming terminal state label;
  - it replaced it with an observation-faithful terminal identical-gap label;
  - it kept the same bounded escalation threshold and hard truth boundary.
- `observed`: remaining concerns are later-phase, not slice-local blockers:
  - graveyard weighting
  - retry-budget/no-delta rationalization
  - broader state/object-model compression
- `inferred`: stopping here is integrity, not fatigue, because keeping the
  slice open would widen it beyond the chosen naming/control seam.

## 9. Publish / reconcile verdict

- `observed`: publish/reconcile is not part of this pass.
- `observed`: the correct workflow endpoint for the manual branch is local
  `finalize`, not PR publication by momentum.

## 10. Commands and proof

- `observed`: targeted objective-gap proof:
  - `python3 -m pytest -q tests/test_stop_signals.py tests/test_core.py -k 'objective_gap or terminal_identical or stagnant'`
  - result: `17 passed, 82 deselected in 0.65s`
- `observed`: downstream bridge proof:
  - `python3 -m pytest -q tests/test_openai_app_server_bridge.py -k 'terminal or substituted or objective_gap_state'`
  - result: `2 passed, 32 deselected in 0.11s`
- `observed`: gemini hook bridge proof:
  - `python3 -m pytest -q tests/test_gemini_hooks_bridge.py -k 'terminal_identical or stopReason'`
  - result: `1 passed, 27 deselected in 0.09s`
- `observed`: claude native hook proof:
  - `python3 -m pytest -q tests/test_hooks.py -k 'terminal_stop_output'`
  - result: `1 passed, 37 deselected in 0.09s`

## 11. Final scope verdict

- `observed`: this slice stayed inside one heuristic/policy seam.
- `observed`: release work remained parked.
- `observed`: no broader Candidate B/C/D/E redesign was pulled in.
- `inferred`: Slice C-H-2 is ready for local finalize and later manual-branch
  publication/reconciliation if desired.
