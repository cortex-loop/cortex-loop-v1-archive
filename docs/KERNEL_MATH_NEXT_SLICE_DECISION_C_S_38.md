# Kernel Math Next Slice Decision C-S-38

Date: 2026-03-11

Status note:

- This note records the next exact implementation-slice decision after the
  H/D/S/M authority sync in `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_38_AUDIT.md`.
- It is a decision artifact, not permission to widen the kernel.

## 1. Purpose

This note selects one exact `state / object-model structure` implementation
slice from the clean boundary after the formal-semantics authority sync.

The decision is constrained by the active closure gate:

- a new slice must still beat closure from the current boundary;
- it must remove one live primitive;
- it must preserve the hard boundary, bounded action set, humane support, and
  adapter-facing truth;
- it must make the returned stop object look more like kernel state plus
  evidence, and less like a mixed transport bundle.

## 2. Grounded Current Reality

- `observed`: the canonical working semantics now treats hard verdict as a
  derived claim `B_t = nu(H_t)`, not as kernel-owned post-run state, in
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:17-40`.
- `observed`: the live returned stop object in `cortex/stop_runtime.py:55-62`
  still transports mixed post-run state after stop-time reasoning.
- `observed`: `session_status` is still computed during `run(...)` via
  `compute_stop_outcome(...)` and fed into post-run readers, but it is
  semantically a canonical claim, not evidence or memory, in
  `cortex/stop_runtime.py:249-281`, `cortex/stop_runtime.py:357-603`, and
  `cortex/core.py:432-444`.
- `observed`: the same outward `session_status` can be derived from surviving
  contract/challenge/requirement/truth/invariant facts plus config through the
  existing stop-policy law in `cortex/stop_policy.py:9-43`.

## 3. Compared Candidates

### Candidate A — remove post-run `session_status` transport

Why it is viable:

- `session_status` now belongs to canonical claim surface `C_t`, not kernel
  state `K_t`;
- the returned stop object does not need to own it if metadata and response
  helpers can derive it from surviving post-run state plus config;
- it is top-level, high leverage, and removes one of the clearest remaining
  mixed transport fields.

What would disappear:

- post-run `session_status` transport through the returned stop object.

What must remain invariant:

- outward `session_status` in response payload remains unchanged;
- close-session status remains unchanged;
- adapter-facing payloads remain unchanged;
- hard verdict law and bounded action set remain unchanged.

### Candidate B — remove post-run `objective_gap_state` transport

Why it is tempting:

- it is also a top-level field on the returned stop object.

Why it loses:

- under the adopted semantics, `R_t` is still part of canonical post-stop
  state and control dynamics, so removing it now would force a broader
  semantics/implementation shift than this boundary justifies.

### Candidate C — closure

Why closure is tempting:

- the H/D/S/M authority sync made the kernel mathematically sharper.

Why closure loses:

- one clearer bounded top-level field still remains;
- `session_status` is now visibly claim-level transport that can be projected
  from surviving state rather than stored on the returned kernel object.

## 4. Decision

The winning next slice is:

- `C-S-38 — remove post-run session_status transport`

Reason:

- it is the highest-leverage top-level field that is now clearly derivable from
  the adopted semantics;
- it reduces the mixed returned stop object without widening into broader
  report or evidence redesign;
- it improves the match between live code and the new `H/D/S/M` working
  semantics.

## 5. Exact Implementation Seam

Target files:

- `cortex/stop_runtime.py`
- `cortex/core.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_38.md`
- `docs/KERNEL_MATH_SLICE_C_S_38_AUDIT.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

Primitive expected to disappear:

- post-run `session_status` transport on the returned `StopPathOutcome`

Expected proof shape:

- `run(...)` returns a stop outcome with no `session_status` field;
- outward `session_status` in close-session metadata and response payload stays
  unchanged;
- adapter-facing result surfaces stay unchanged.

Abort condition:

- if deriving outward `session_status` requires hidden post-run state outside
  surviving hard facts, deficits, current stop signature, or bounded memory,
  reject the slice and reopen exact candidate selection honestly.
