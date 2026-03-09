# Kernel Math Slice C-S-5 Audit

Date: 2026-03-10

## 1. Purpose

This document is the audit record for Slice C-S-5.

It exists to answer one question:

- Did the slice remove redundant internal `terminate_session` transport while
  preserving the bounded stop-control contract and outward compatibility?

## 2. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`.
- `observed`: this is an explicit non-session manual branch, not canonical
  `main`.
- `observed`: the tree was clean before the slice started.
- `observed`: `HEAD` at slice start was `bbf2d6c71eb7ef49a31f9a88bd11aecbadb6ffbb`.

## 3. Authority Surfaces Used

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

No required authority surface was missing.

## 4. Current Grounded Reality Before The Slice

- `observed`: `StopVerdict` still stored `terminate_session` in
  `cortex/stop_policy.py:6-13`.
- `observed`: `StopPathOutcome` still stored `terminate_session` in
  `cortex/stop_runtime.py:48-76`.
- `observed`: the bounded action primitive `stop_stage` already encoded
  terminal halt semantics in `cortex/stop_policy.py:112-124`.
- `observed`: outward metadata/response still needed `terminate_session` for
  compatibility in `cortex/stop_runtime.py:413-516`.
- `inferred`: internal `terminate_session` was a redundant stored primitive
  because the same terminal-control fact was already carried more canonically by
  `stop_stage == "halt"`.

## 5. First-Principles Framing

- `observed`: the hard verdict law and bounded action set remain owned by
  `cortex/stop_policy.py:15-85` and `cortex/stop_policy.py:112-124`.
- `inferred`: the kernel should not carry a second internal terminal-control
  primitive when the bounded action primitive already determines it exactly.
- `observed`: outward `terminate_session` remains a legitimate compatibility
  field; removing it from outward responses would widen scope and break runtime
  contracts.

## 6. Decision Artifact

### Thesis

Remove internal `terminate_session` from stop verdict/outcome transport and make
`stop_stage` the sole internal terminal-control primitive, while preserving
outward derived `terminate_session`.

### Exact seam

- `cortex/stop_policy.py`
- `cortex/stop_runtime.py`
- `tests/test_stop_policy.py`
- `tests/test_stop_runtime.py`

### Primitive expected to disappear

- internal `StopVerdict.terminate_session`
- internal `StopPathOutcome.terminate_session`
- direct transport of those stored fields into metadata/response payloads

### Invariants that must not move

- hard verdict law
- bounded action set / `stop_stage`
- outward `terminate_session`
- outward `proceed`
- runtime and hook compatibility

### Strongest nearby alternative that lost

- broader state/object split first; it would widen the seam before proving this
  concrete primitive can disappear
- feedback-mode removal first; still plausible later, but less canonical than
  making `stop_stage` the sole internal terminal-control primitive

### Deliberately not touched

- objective-gap relation logic
- threshold behavior
- repair-target taxonomy
- adapters, runtime docs, release surfaces

## 7. Implementation

### Exact seams changed

- `observed`: `StopVerdict` no longer declares `terminate_session` in
  `cortex/stop_policy.py:6-12`.
- `observed`: `compute_stop_outcome(...)` no longer stores
  `terminate_session` in `cortex/stop_policy.py:79-85`.
- `observed`: `StopPathOutcome` no longer declares `terminate_session` in
  `cortex/stop_runtime.py:48-75`.
- `observed`: metadata now derives outward `terminate_session` from
  `stop_stage` in `cortex/stop_runtime.py:451-452`.
- `observed`: outward stop response now derives `terminate_session` from
  `stop_stage` in `cortex/stop_runtime.py:500-501`.
- `observed`: outward `proceed` now derives from `session_status`,
  `recommend_revert`, and `stop_stage` in `cortex/stop_runtime.py:511-515` and
  `cortex/stop_runtime.py:526-533`.

## 8. Hardening Review

- `observed`: the old internal primitive is really gone from live code.
- `observed`: no fallback or alias survives in `StopVerdict` or
  `StopPathOutcome`.
- `observed`: targeted proof surfaces:
  - `python3 -m pytest -q tests/test_stop_policy.py tests/test_stop_runtime.py`
    - result: `14 passed in 0.04s`
  - `python3 -m pytest -q tests/test_core.py -k 'terminate_session or stop_observability'`
    - result: `6 passed, 78 deselected in 0.18s`
  - `python3 -m pytest -q tests/test_hooks.py -k 'terminate_session or stop'`
    - result: `9 passed, 15 deselected in 0.16s`
- `inferred`: this is a real primitive reduction, not "same complexity in
  prettier clothes," because the stored field disappeared and only a derived
  outward compatibility field remains.

## 9. Closure Review

- `observed`: the slice achieved its exact thesis:
  - removed redundant internal `terminate_session`
  - preserved outward `terminate_session`
  - preserved `proceed` semantics
  - left hard verdict law and bounded action set untouched
- `observed`: no blocker-level defect remains inside this seam.
- `observed`: later-phase concerns remain:
  - broader state/object-model compression
  - heuristic/policy rationalization
  - evidence/deficit representation
- `inferred`: stopping here is integrity, not fatigue, because keeping the
  slice open would broaden it into larger object-model redesign.

## 10. Verdict

- `status`: closed on manual branch
- `inferred`: this slice is a real state/object-model simplification and fits
  the current Phase C campaign standard.
