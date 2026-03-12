# Kernel Math Next Slice Decision C-S-84

Date: 2026-03-13

Status note:

- This note defines the exact Phase 2 carrier boundary from the true post-`A2`
  branch state.
- It is a blocker artifact for `S_t` / `M_t` / `R_t` ownership, not permission
  to start the Phase 2 runtime refactor in the same slice.
- It does not reopen the landed `kernel.action` boundary or move any
  control-bearing value back out of explicit `A_t`.

## 1. Purpose

This note fixes the exact carrier boundary that Phase 2 runtime work must use.

It answers:

- where `StopSignature` lives;
- where current `MemoryState` lives;
- what `MemoryState` owns;
- whether `objective_gap_unchanged_attempts` belongs to `TransitionResult`,
  next-memory, or both;
- which current mixed primitives disappear first;
- whether Phase 2 should now be treated as `active` or remain `open`.

## 2. Grounded Current Reality

- `observed`: the live returned boundary is still
  `StopPathOutcome(kernel, evidence)` with
  `kernel = StopPathKernelBoundary(state, transition, action, claims)`, where
  `transition` still carries both `stop_attempt_signature` and
  `objective_gap_unchanged_attempts`, while `state` still contains only hard
  facts plus deficit signature (`docs/KERNEL_COMPLETION_MASTER_GUIDE.md:87-103`,
  `cortex/stop_runtime.py:68-115`).
- `observed`: the current stop signature is extracted before transition
  construction, but `_build_stop_path_transition(...)` only passes that current
  signature through into `StopPathTransition`; it does not need the current
  signature to compute `objective_gap_state` or the unchanged-attempt counter
  (`cortex/stop_runtime.py:271-318`, `cortex/stop_runtime.py:759-775`).
- `observed`: current memory is not first-class in the returned boundary.
  Previous deficit signature and unchanged-attempt count are read directly from
  session metadata inside `run(...)`, while previous stop signature is read
  separately in `cortex/core.py` and threaded into metadata/response helpers for
  loop comparison (`cortex/stop_runtime.py:309-316`,
  `cortex/core.py:386-466`, `cortex/stop_runtime.py:453-456`,
  `cortex/stop_runtime.py:554-557`).
- `observed`: the active completion guide already requires
  `StopSignature`, `MemoryState`, and
  `TransitionResult(R_t, M_{t+1})`, and it explicitly forbids keeping
  `stop_attempt_signature` inside transition by narration alone
  (`docs/KERNEL_COMPLETION_MASTER_GUIDE.md:175-195`,
  `docs/KERNEL_COMPLETION_MASTER_GUIDE.md:379-381`).
- `observed`: the active formal outline still records
  current `S` as a transition-carried field and previous memory as separate
  session metadata, so the exact carrier boundary is not yet fixed by live docs
  without this note (`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:193-199`).

## 3. Exact Carrier Boundary Decision

### 3.1 `StopSignature`

Chosen location:

- current `StopSignature` lives on the returned kernel boundary as a sibling
  carrier: `kernel.signature`

Why:

- `S_t` is not part of `K_t = (H_t, D_t, M_t)`, so it should not be nested
  inside `kernel.state`;
- `S_t` is an input to `rho(H, D, S, M)`, not part of
  `TransitionResult(R_t, M_{t+1})`, so it should not remain inside
  `kernel.transition`;
- keeping current signature as a boundary sibling cleanly separates current
  signature from prior signature memory.

### 3.2 `MemoryState`

Chosen location:

- current `MemoryState` lives inside returned `kernel.state` as
  `kernel.state.memory`
- next memory lives inside returned `kernel.transition` as
  `kernel.transition.next_memory`

Why:

- `MemoryState` is the `M_t` part of `K_t = (H_t, D_t, M_t)`, so current memory
  belongs inside `kernel.state`, not as a separate sibling next to `state`;
- `TransitionResult` must carry `(R_t, M_{t+1})`, so the same memory type must
  also appear as `next_memory` on transition;
- using one memory carrier type in those two positions is the smallest honest
  way to represent current memory and next memory without inventing a second
  memory object family.

### 3.3 `MemoryState` field ownership

Chosen exact fields:

- `previous_stop_signature`
- `previous_objective_gap_signature`
- `objective_gap_unchanged_attempts`

Why:

- these are the exact live memory-bearing primitives already used by current
  stop dynamics and loop detection;
- the completion guide already names them as prior signature, prior deficits,
  and unchanged-gap count;
- Phase 2 does not yet earn broader memory growth beyond those three fields.

### 3.4 `TransitionResult`

Chosen location and field ownership:

- Phase 2 should redefine `kernel.transition` as
  `TransitionResult(objective_gap_state, next_memory)`
- `objective_gap_state` is the surviving `R_t` field
- `next_memory: MemoryState` is the surviving `M_{t+1}` carrier

`objective_gap_unchanged_attempts` decision:

- it belongs to `next_memory` only
- it may continue to be projected outward as a compatibility scalar, but it
  should not survive as a second bare kernel field beside `next_memory`

Why:

- the unchanged-attempt count is next-step memory, not independent transition
  residue;
- duplicating it both as `transition.objective_gap_unchanged_attempts` and
  inside `next_memory` would preserve the current ambiguity rather than remove
  it;
- the only `R_t` field the current code has actually earned is
  `objective_gap_state`.

## 4. Chosen Returned Boundary After Phase 2

The exact target boundary is:

- `StopPathOutcome(kernel, evidence)`
- `kernel = StopPathKernelBoundary(state, signature, transition, action, claims)`
- `state = (hard_facts, objective_gap_signature, memory)`
- `signature = StopSignature`
- `memory = MemoryState(previous_stop_signature, previous_objective_gap_signature, objective_gap_unchanged_attempts)`
- `transition = TransitionResult(objective_gap_state, next_memory)`
- `action = ControlAction`
- `claims = StopPathClaims(session_status)`

This means:

- current `S_t` is a returned sibling carrier, not embedded in transition;
- current `M_t` lives inside returned kernel state;
- next memory lives inside transition result;
- `kernel.action` and `kernel.claims` remain unchanged from Phase 1.

## 5. First Implementation Slice

The first Phase 2 implementation slice should be `M1`:

- introduce `kernel.signature: StopSignature`
- delete `StopPathTransition.stop_attempt_signature`
- delete `_build_stop_path_transition(..., stop_attempt_signature=...)`
- rewire current-signature projections and serializers to read
  `kernel.signature` instead of `transition.stop_attempt_signature`

Exact current primitives that disappear first:

- the `stop_attempt_signature` field on `StopPathTransition`
- the `stop_attempt_signature` argument on `_build_stop_path_transition(...)`
- direct reads of current signature from `transition.stop_attempt_signature` in
  `close_session_metadata(...)` and `response_payload(...)`

What does not disappear first:

- the threaded `previous_stop_attempt_signature` input from `cortex/core.py`;
- direct session-metadata reads for prior deficit signature and unchanged count

Those belong to `M2`, where `MemoryState` becomes first-class on the returned
boundary and as the explicit input/output memory carrier around `rho`.

## 6. Consequence

Phase 2 should now be marked `active`, not `open`.

Why:

- the remaining blocker was exact carrier ownership, and this note resolves it
  from live repo truth;
- the first disappearing mixed primitive is now explicit, so the next runtime
  slice has a concrete seam;
- no stronger blocker still beats this object-model boundary from the post-`A2`
  state.

This does not mean:

- Phase 2 implementation is already landed;
- `TransitionResult` should temporarily keep `stop_attempt_signature`;
- `objective_gap_unchanged_attempts` should be duplicated both as bare
  transition residue and as next-memory state;
- Phase 3 `C_t` work is now opened in the same slice.
