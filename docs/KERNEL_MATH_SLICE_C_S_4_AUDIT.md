# Slice C-S-4 Audit — internal `FailureVerdict.retryable` primitive removal

## 1. Repo / workflow state

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: tree was clean before the slice and remained clean after finalize.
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

- `observed`: `FailureVerdict` still stored `retryable` in
  `cortex/retry.py:28-32`.
- `observed`: the live kernel used only `reason` and `hard_stop` from
  `FailureVerdict` in `cortex/retry.py:54-90`.
- `observed`: repo search found `.retryable` reads only in `tests/test_retry.py`.
- `inferred`: the stored `retryable` field was a redundant internal primitive
  because it carried no live decision information beyond `hard_stop`.

## 4. First-principles framing

- `observed`: the retry layer should not store a second internal classification
  primitive when the live kernel already decides from a stricter surviving field.
- `observed`: `hard_stop` remains the load-bearing retry terminality primitive.
- `inferred`: the smallest honest improvement is to remove `retryable` and keep
  `reason` plus `hard_stop`.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/retry.py`
  - `tests/test_retry.py`
- `observed`: exact primitive to disappear:
  - internal `FailureVerdict.retryable`
- `observed`: strongest nearby alternative that lost:
  - retry-budget redesign first, because it widens behavior and policy before
    removing this concrete redundant primitive
  - broader state/object split first, because it is larger than the actual live
    redundancy
- `observed`: invariants that must not move:
  - failure classification taxonomy by `reason`
  - hard-stop retry behavior
  - retry decision codes
  - retry budget behavior
  - outward retry payload shape

## 6. Implementation

- `observed`: `FailureVerdict` no longer contains `retryable` in
  `cortex/retry.py:28-31`.
- `observed`: `classify_failure(...)` now returns only `reason` plus `hard_stop`
  semantics in `cortex/retry.py:285-298`.
- `observed`: targeted tests were updated in `tests/test_retry.py` to prove the
  field is gone while hard-stop semantics remain unchanged.

## 7. Hardening review

- `observed`: the old internal primitive is really gone from the live retry
  object.
- `observed`: the live kernel still consumes only `reason` and `hard_stop`.
- `inferred`: this is a real primitive reduction because the kernel lost a field
  without needing any compensating helper, alias, or wrapper.

## 8. Closure review

- `observed`: the slice achieved its thesis:
  - removed redundant internal `FailureVerdict.retryable`
  - preserved hard-stop retry semantics
  - preserved outward retry behavior and payload shape
- `inferred`: keeping the slice open would require broadening it into retry
  policy redesign rather than completing this exact seam.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_retry.py`
    - result: `43 passed in 0.97s`
  - `python3 -m pytest -q tests/test_core.py -k 'retry'`
    - result: `1 passed, 83 deselected in 0.26s`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: remove retryable failure primitive"`

## 10. Blockers vs non-blockers

- `observed`: no blocker-level defect remained inside this seam.
- `observed`: later-phase concerns that did not block closure:
  - retry-budget rationalization
  - graveyard weighting
  - broader state/object-model compression

## 11. Final verdict

- `observed`: Slice C-S-4 is closed on the manual branch.
- `inferred`: this was the best next small move because it removed a real
  internal primitive at equal honesty and without widening retry behavior.
