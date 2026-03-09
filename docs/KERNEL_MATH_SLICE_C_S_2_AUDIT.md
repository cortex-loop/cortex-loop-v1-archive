# Slice C-S-2 Audit — internal `loop_detected` primitive removal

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

- `observed`: `StopPathOutcome` stored `loop_detected` in
  `cortex/stop_runtime.py:48-77`.
- `observed`: runtime computed `loop_detected` from `loop_similarity >= 0.85`
  in `cortex/stop_runtime.py:264-268`.
- `observed`: metadata and outward response both transported that stored field in
  `cortex/stop_runtime.py:418-469` and `cortex/stop_runtime.py:480-521`.
- `inferred`: the stored field was redundant because it had no independent
  information beyond `loop_similarity` and the fixed threshold.

## 4. First-principles framing

- `observed`: the kernel should not store a duplicate internal primitive when the
  same information can be derived from a stricter surviving field.
- `observed`: outward `loop_detected` remains a valid compatibility/reporting
  field.
- `inferred`: the smallest honest improvement is to remove the internal field and
  derive the outward field from `loop_similarity`.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
- `observed`: exact primitive to disappear:
  - `StopPathOutcome.loop_detected`
  - direct response/metadata transport of that stored field
- `observed`: strongest nearby alternative that lost:
  - broader state/object split first, because it would widen the seam before this
    real redundancy was removed
- `observed`: invariants that must not move:
  - loop threshold `0.85`
  - warning behavior
  - outward metadata/response `loop_detected`
  - bounded stop control law

## 6. Implementation

- `observed`: `StopPathOutcome` no longer contains `loop_detected` in
  `cortex/stop_runtime.py:48-76`.
- `observed`: close-session metadata now derives `loop_detected` from
  `_derived_loop_detected(outcome.loop_similarity)` in
  `cortex/stop_runtime.py:418-469`.
- `observed`: outward stop response now derives `loop_detected` from the same
  helper in `cortex/stop_runtime.py:480-521`.
- `observed`: targeted tests were updated in `tests/test_stop_runtime.py`.

## 7. Hardening review

- `observed`: the old internal primitive is really gone from the live outcome
  object.
- `observed`: outward metadata and response still expose `loop_detected`.
- `inferred`: this is a real primitive reduction because the stored field is
  gone while the compatibility surface is preserved by derivation.

## 8. Closure review

- `observed`: the slice achieved its thesis:
  - removed redundant internal `loop_detected`
  - preserved outward `loop_detected`
  - left loop threshold and warning behavior untouched
- `inferred`: keeping the slice open would require broadening it into later
  state/object-model work.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_stop_runtime.py`
  - `python3 -m pytest -q tests/test_core.py -k 'loop_detected'`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: remove internal loop detected primitive"`

## 10. Blockers vs non-blockers

- `observed`: no blocker-level defect remained inside this seam.
- `observed`: later-phase concerns that did not block closure:
  - broader state/object-model compression
  - heuristic/policy rationalization
  - evidence/deficit representation

## 11. Final verdict

- `observed`: Slice C-S-2 is closed on the manual branch.
- `inferred`: this was the best next small state/object-model move because it
  removed a real redundant internal primitive without changing outward behavior.
