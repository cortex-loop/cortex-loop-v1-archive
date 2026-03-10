# Kernel Math Next Slice Decision C-S-39

Date: 2026-03-11

Status note:

- This note records the next exact implementation-slice decision after
  `C-S-38`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_39_AUDIT.md`.
- It is a decision artifact, not permission to widen the kernel.

## 1. Purpose

This note selects one exact `state / object-model structure` implementation
slice from the clean boundary after `C-S-38`.

The decision remains constrained by the active closure gate:

- a new slice must still beat closure from the current boundary;
- it must remove one live primitive;
- it must preserve the hard boundary, bounded action set, humane support, and
  adapter-facing truth;
- it must make the returned stop object look more like kernel state plus
  evidence, and less like a mixed transport bundle.

## 2. Grounded Current Reality

- `observed`: under the locked working semantics,
  `(R_t, M_{t+1}) = rho(H_t, D_t, S_t, M_t)` and `R_t` is claim-bearing rather
  than kernel-owned post-run transport.
- `observed`: the live returned stop object still transported
  `objective_gap_state` and `objective_gap_unchanged_attempts`, even though
  post-run readers only used them to build outward metadata, response claims,
  warnings, and repair targets.
- `observed`: the same outward progress claims can be derived from surviving
  previous gap signature, previous unchanged count, current
  `objective_gap_signature`, and hard-gate termination facts through the
  existing progress classifier.

## 3. Compared Candidates

### Candidate A — remove post-run `objective_gap_state` transport

Why it is viable:

- `objective_gap_state` belongs to `R_t`, not `K_t`;
- the returned stop object does not need to own it if outward readers can
  derive it from surviving semantic residues;
- the paired unchanged count is tightly coupled to the same transition.

What would disappear:

- post-run `objective_gap_state` transport on the returned stop object;
- if cleanly coupled, post-run `objective_gap_unchanged_attempts` transport.

What must remain invariant:

- outward metadata and response `objective_gap_state` remain unchanged;
- outward metadata and response `objective_gap_unchanged_attempts` remain
  unchanged;
- warning and repair-target behavior remain unchanged;
- hard verdict law and bounded action set remain unchanged.

### Candidate B — remove a broader top-level evidence bundle

Why it is tempting:

- `challenge_report` and `invariant_report` still help make the returned object
  broad.

Why it loses:

- those remain closer to `E_t` / `W` and are more adapter- and humane-facing;
- removing them now would widen into a broader redesign rather than one exact
  primitive disappearance.

### Candidate C — closure

Why closure is tempting:

- the `H/D/S/M + Sigma/Omega` semantics sharpened the kernel greatly.

Why closure loses:

- `objective_gap_state` remained a top-level post-run transport that is now
  clearly claim-level rather than kernel-owned state;
- this is still a stronger bounded slice than closure from this boundary.

## 4. Decision

The winning next slice is:

- `C-S-39 — derive objective-gap progress at the boundary`

Reason:

- it is the highest-leverage surviving top-level mismatch under the locked
  semantics;
- it makes `rho(H_t, D_t, S_t, M_t)` more explicit in implementation;
- it removes two tightly coupled transports without widening into evidence or
  adapter redesign.

## 5. Exact Implementation Seam

Target files:

- `cortex/stop_runtime.py`
- `cortex/core.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_39.md`
- `docs/KERNEL_MATH_SLICE_C_S_39_AUDIT.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

Primitive expected to disappear:

- post-run `objective_gap_state` transport on `StopPathOutcome`

Coupled primitive allowed to disappear in the same seam:

- post-run `objective_gap_unchanged_attempts` transport on `StopPathOutcome`

Expected proof shape:

- `run(...)` returns a stop outcome with no `objective_gap_state` field;
- `run(...)` returns a stop outcome with no
  `objective_gap_unchanged_attempts` field;
- outward metadata and response still carry the same progress claims by
  derivation;
- warnings and repair targets remain unchanged.

Abort condition:

- if the outward progress claims cannot be derived from surviving
  `(previous objective-gap signature, previous unchanged count, current
  objective-gap signature, hard-gate termination facts)` without hidden state,
  reject the slice and reopen exact candidate selection honestly.
