# Kernel Math Next Slice Decision C-S-40

Date: 2026-03-11

Status note:

- This note records the next exact implementation-slice decision after
  `C-S-39`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_40_AUDIT.md`.
- It is a decision artifact, not permission to widen the kernel.

## 1. Purpose

This note selects one exact `state / object-model structure` implementation
slice from the clean boundary after `C-S-39`.

The decision remains constrained by the locked working semantics:

- `S_t` belongs to `sigma_c(E_t)`, not `K_t`;
- `S_t` is an input to `rho(H_t, D_t, S_t, M_t)`, not top-level post-run kernel
  transport;
- the slice must preserve hard boundary truth, bounded control, humane output,
  and adapter-facing behavior.

## 2. Grounded Current Reality

- `observed`: the returned stop object still transported
  `stop_attempt_signature`, even though the signature is only used after
  `run(...)` to derive loop and progress-related outward projections.
- `observed`: `core.on_stop(...)`, stop metadata, warnings, and response
  payload all already thread prior attempt state explicitly, so a narrow
  transition carrier can own the current `S_t` instead of the broad returned
  stop object.
- `observed`: no stronger bounded seam beat this one without widening into
  evidence-bundle redesign or broader object-theory refactoring.

## 3. Compared Candidates

### Candidate A — remove top-level `stop_attempt_signature` transport

Why it is viable:

- `stop_attempt_signature` belongs to `S_t`, not `K_t`;
- it is not a canonical outward claim in `C_t`;
- it can survive only inside a narrow transition carrier used for persistence
  and outward projection.

What would disappear:

- top-level `stop_attempt_signature` transport on `StopPathOutcome`

What must remain invariant:

- outward metadata and response `stop_attempt_signature` remain unchanged;
- loop detection and loop similarity remain unchanged;
- progress classification remains unchanged;
- no evidence-bundle redesign occurs.

### Candidate B — remove a richer evidence bundle

Why it is tempting:

- `challenge_report`, `invariant_report`, `requirement_audit`, and
  `truth_claims` still keep the returned stop object broad.

Why it loses:

- each of those is more entangled with `E_t` and `W`;
- removing them now would widen into evidence or witness redesign rather than
  one exact primitive disappearance.

### Candidate C — closure

Why closure is tempting:

- the locked semantics are now sharper and `session_status` plus progress
  transport are already gone from the returned stop object.

Why closure loses:

- `stop_attempt_signature` remains a top-level semantic residue that belongs to
  `S_t`, not `K_t`;
- this slice still clearly beats closure from the current boundary.

## 4. Decision

The winning next slice is:

- `C-S-40 — move stop-attempt signature into transition state`

Reason:

- it is the highest-leverage surviving top-level mismatch under the locked
  semantics;
- it makes the `rho(H_t, D_t, S_t, M_t)` path more explicit in implementation
  without widening scope;
- it shrinks the returned stop object while preserving all outward behavior.

## 5. Exact Implementation Seam

Target files:

- `cortex/stop_runtime.py`
- `cortex/core.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_40.md`
- `docs/KERNEL_MATH_SLICE_C_S_40_AUDIT.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

Primitive expected to disappear:

- post-run top-level `stop_attempt_signature` transport on `StopPathOutcome`

Expected proof shape:

- `run(...)` returns a stop outcome with no `stop_attempt_signature` field;
- a narrow transition carrier preserves the same current signature for
  persistence and outward projection;
- outward metadata, response, warning, and adapter-facing behavior remain
  unchanged.

Abort condition:

- if removing top-level `stop_attempt_signature` requires a broader evidence
  object split or hidden state beyond a narrow transition carrier, reject the
  slice and reopen exact candidate selection honestly.
