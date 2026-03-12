# C-S-74 Audit — omit empty top-level `StopPathEvidence` envelope

## Status

- landed on `codex/kernel-math-method-hardening`
- bounded explicit-kernel / returned-object compression slice

## Repo / workflow state

- `observed`: branch at slice start was `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was
  `bd4b683b601ea103901d34fca57ba1be914125b0`
- `observed`: this remained the explicit non-session manual branch, so
  `finalize` was the correct closeout path

## Authority surfaces read

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NOTE.md`

## Seam

- `observed`: the returned stop object still transported
  `StopPathOutcome.evidence` even when every evidence carrier was already
  absent in `cortex/stop_runtime.py:345-356`
- `observed`: active authority still ranked removal of one real top-level
  transport above another nested cleanup in
  `docs/KERNEL_MATH_FINAL_CORE_PLAN.md:283-316`
- chosen seam:
  - omit the whole `StopPathEvidence` envelope when challenge, invariant,
    requirement, and truth witness carriers are all absent

## Implementation

- `StopPathOutcome` now stores `evidence: StopPathEvidence | None` in
  `cortex/stop_runtime.py:108-110`
- `run(...)` now calls `_build_stop_path_evidence(...)` and returns `None`
  instead of an empty envelope in `cortex/stop_runtime.py:345-356` and
  `cortex/stop_runtime.py:700-719`
- response, metadata, warning, and repair-target projection now treat absent
  `evidence` exactly like an empty envelope in
  `cortex/stop_runtime.py:367-395`, `cortex/stop_runtime.py:406-493`,
  `cortex/stop_runtime.py:504-580`, and `cortex/stop_runtime.py:797-860`
- `cortex/core.py:396-474` now reads the optional evidence envelope without
  changing outward payload shape

## Strongest proof

- `tests/test_stop_runtime.py:1941-2000` proves response and close-session
  outputs are identical for explicit-empty versus omitted evidence envelopes
- `tests/test_stop_runtime.py:2611-2650` proves `run(...)` omits the whole
  envelope when no witness surface survives
- `python3 -m pytest -q tests/test_stop_runtime.py` and
  `python3 -m pytest -q tests/test_core.py` both passed after the runtime
  change

## Residual defect

- the returned stop object is smaller but still not the final explicit kernel
  object
- surviving evidence carriers still cross the boundary when they carry live
  witness/report content
- control-core compression remains blocked by the `recommend_revert`
  policy-state ownership seam

## Verdict

- `C-S-74` is a real top-level returned-object reduction
- it does not solve the broader explicit-kernel family, but it removes the
  empty evidence envelope honestly and keeps outward behavior unchanged
