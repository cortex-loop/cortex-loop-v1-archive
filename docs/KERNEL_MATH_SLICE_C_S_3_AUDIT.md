# Slice C-S-3 Audit — internal `enforcement_pass` primitive removal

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

- `observed`: `StopPathOutcome` stored `enforcement_pass` in
  `cortex/stop_runtime.py:48-77`.
- `observed`: the live value was set from `verdict.session_status == "completed"`
  in `cortex/stop_runtime.py:355`.
- `observed`: metadata and outward response both transported that stored field in
  `cortex/stop_runtime.py:416-519`.
- `inferred`: the stored field was redundant because it had no independent
  information beyond `session_status`.

## 4. First-principles framing

- `observed`: the kernel should not store a duplicate internal primitive when the
  same information can be derived from a stricter surviving field.
- `observed`: outward `enforcement_pass` remains a valid compatibility/reporting
  field.
- `inferred`: the smallest honest improvement is to remove the internal field and
  derive the outward field from `session_status`.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
- `observed`: exact primitive to disappear:
  - `StopPathOutcome.enforcement_pass`
  - direct response/metadata transport of that stored field
- `observed`: strongest nearby alternative that lost:
  - broader state/object split first, because it would widen the seam before this
    real redundancy was removed
- `observed`: invariants that must not move:
  - hard verdict law
  - bounded action set and stop-stage law
  - outward metadata/response `enforcement_pass`
  - runtime/hook compatibility

## 6. Implementation

- `observed`: `StopPathOutcome` no longer contains `enforcement_pass` in
  `cortex/stop_runtime.py:48-76`.
- `observed`: close-session metadata now derives `enforcement_pass` from
  `_derived_enforcement_pass(outcome.session_status)` in
  `cortex/stop_runtime.py:416-467`.
- `observed`: outward stop response now derives `enforcement_pass` from the same
  helper in `cortex/stop_runtime.py:478-519`.
- `observed`: targeted tests were updated in `tests/test_stop_runtime.py`.

## 7. Hardening review

- `observed`: the old internal primitive is really gone from the live outcome
  object.
- `observed`: outward metadata and response still expose `enforcement_pass`.
- `inferred`: this is a real primitive reduction because the stored field is
  gone while the compatibility surface is preserved by derivation.

## 8. Closure review

- `observed`: the slice achieved its thesis:
  - removed redundant internal `enforcement_pass`
  - preserved outward `enforcement_pass`
  - left hard verdict law and bounded stop control untouched
- `inferred`: keeping the slice open would require broadening it into later
  state/object-model work.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_stop_runtime.py`
  - `python3 -m pytest -q tests/test_core.py -k 'stop_observability'`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: remove internal enforcement pass primitive"`

## 10. Blockers vs non-blockers

- `observed`: no blocker-level defect remained inside this seam.
- `observed`: later-phase concerns that did not block closure:
  - broader state/object-model compression
  - heuristic/policy rationalization
  - evidence/deficit representation

## 11. Final verdict

- `observed`: Slice C-S-3 is closed on the manual branch.
- `inferred`: this was the best next small state/object-model move because it
  removed a real redundant internal primitive without changing outward behavior.
