# S1 Final-Minimal Kernel Object Decision

Status: landed decision artifact for the active post-guide S-tier elegance
program

Date: 2026-03-13

Scope: decide the first post-guide returned-boundary compression target without
starting implementation work

## Decision

`S1` selects the signature survival test as the winning first compression seam.

The next honest move is an `S2` deletion slice, not a blocker artifact.

The exact primitive that should disappear first is:

- returned `StopPathKernelBoundary.signature`

That means `StopSignature(stop_attempt_signature)` should stop surviving as a
returned kernel-carried object once `rho(H, D, S, M)` has already produced the
returned transition and next-memory carriers.

## Comparison

### 1. Top-level wrapper reduction

Current top-level shape:

- `StopPathOutcome(kernel, witness)` in `cortex/stop_runtime.py:135-137`

Judgment:

- keep it for now

Why:

- the current top-level wrapper still cleanly separates the canonical kernel
  boundary from the optional witness boundary
- no stronger exact top-level reduction is visible without first removing a
  redundant returned kernel primitive
- collapsing the wrapper now would be naming theater or would blur kernel state
  with witness transport

Result:

- `StopPathOutcome(kernel, witness)` is still the smallest honest top-level
  embodiment on current repo truth

### 2. Signature survival test

Current returned signature path:

- current stop-attempt signature is built in
  `cortex/stop_runtime.py:289-295`
- returned separately on `kernel.signature` in
  `cortex/stop_runtime.py:336-343` and `cortex/stop_runtime.py:378-383`
- copied into `transition.next_memory.previous_stop_signature` in
  `cortex/stop_runtime.py:802-819`

Current downstream use of the separate returned signature:

- loop/warning and payload/metadata projection still read `kernel.signature` in
  `cortex/stop_runtime.py:405-434`, `cortex/stop_runtime.py:457-488`, and
  `cortex/stop_runtime.py:565-593`

Judgment:

- the separate returned signature no longer earns kernel-carried survival

Why:

- `K_t` is defined as `(H_t, D_t, M_t)`, not `(H_t, D_t, S_t, M_t)`
- once the transition is built, the current signature already survives inside
  returned `M_{t+1}` as `transition.next_memory.previous_stop_signature`
- the remaining separate uses are response-edge compatibility and diagnostic
  projection uses, not evidence that `S_t` still needs a dedicated returned
  kernel slot after `rho(...)`

Result:

- this is the clearest redundant returned-boundary primitive and should be the
  first `S2` deletion target

### 3. Claims / state / transition compression test

Current split:

- `transition` carries `objective_gap_state` and `next_memory` in
  `cortex/stop_runtime.py:94-96`
- `claims` carries canonical semantic content in
  `cortex/stop_runtime.py:99-104` and `cortex/stop_runtime.py:823-839`
- `action` is consumed distinctly from claims/transition in
  `cortex/stop_runtime.py:773-799`

Judgment:

- keep the current `A_t / C_t / R_t` split

Why:

- `action`, `claims`, and `transition` still have cleanly distinct ownership
  and projection roles
- no stronger exact compression is visible here without blurring canonical
  claim semantics, bounded control, or transition residue
- compressing these carriers now would be a reshuffle-first move, not an honest
  primitive deletion

Result:

- the current returned `kernel.action`, `kernel.claims`, and
  `kernel.transition` split is still the smallest honest `A_t/C_t/R_t`
  boundary on present repo truth

## S2 Target

The next slice after this should be:

- one exact returned-boundary compression

The `S2` target is:

- remove returned `kernel.signature`

Planned compatibility rule for that slice:

- if outward current-signature compatibility still needs to survive, project it
  from explicit surviving carriers rather than keeping `StopSignature` as a
  returned kernel-owned field

## Not Chosen

- no blocker artifact is needed at `S1`
- no top-level wrapper reduction is selected at `S1`
- no `A_t/C_t/R_t` carrier compression is selected at `S1`
