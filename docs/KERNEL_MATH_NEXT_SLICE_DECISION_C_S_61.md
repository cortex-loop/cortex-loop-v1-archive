# Kernel Math Next Slice Decision C-S-61

Date: 2026-03-12

Status note:

- This note records the next exact Gap-2 decision from the clean boundary after
  `C-S-60`.
- It is a blocker decision artifact, not permission to widen the kernel.
- It does not authorize evidence redesign, adapter redesign, or theorem-family
  drift.

## 1. Purpose

This note judges the strongest remaining bounded semantic-compression candidate
from the true post-`C-S-60` boundary.

The decision remains constrained by the active kernel-first pre-critique goal:

- the returned kernel boundary should become smaller only by removing a real
  live primitive;
- a move loses if it only repackages the boundary without shrinking it;
- if the strongest apparent compression move requires importing policy inputs
  into the returned kernel or re-deriving canonical claims from external
  configuration, the move is blocked rather than widened.

## 2. Grounded Current Reality

- `observed`: the returned stop boundary is still
  `StopPathOutcome(kernel=StopPathKernelBoundary(state, transition, claims), evidence=...)`
  in `cortex/stop_runtime.py`.
- `observed`: `kernel.claims` now stores only `session_status` and
  `recommend_revert`.
- `observed`: `stop_stage`, `feedback_mode`, `terminate_session`, `proceed`,
  and `enforcement_pass` are already projected from that smaller claim core plus
  explicit transition residue.
- `observed`: no remaining field in `kernel.transition` or `kernel.state`
  reads as a mere compatibility summary; those carriers now line up with
  explicit `H`, `D`, `S`, and `rho` residue more honestly than earlier
  boundaries.

## 3. Compared Candidates

### Candidate A — remove a remaining reducible claim-core field

Strongest exact pressure point:

- `recommend_revert` is now the only stored claim-core field that still appears
  compressible in principle.

Why it is tempting:

- outward `recommend_revert` is projected at the boundary, so a smaller claim
  carrier would be attractive if the same value were derivable from returned
  kernel state alone.

Why it blocks:

- `recommend_revert` is computed by `compute_stop_outcome(...)` from:
  - `hard_facts`
  - `mode`
  - `fail_on_missing_challenge_coverage`
  - `fail_on_requirement_audit_gap`
  - `require_requirement_audit`
- those policy inputs are not currently owned by the returned kernel boundary.
- removing stored `recommend_revert` would therefore require one of two bad
  moves:
  - re-deriving the claim from external hook/config state at projection time,
    which weakens kernel-owned truth;
  - importing those policy inputs into returned kernel-owned state, which
    broadens the kernel object instead of compressing it.

### Candidate B — remove a remaining reducible transition/state field

Why it loses:

- `kernel.state.hard_facts` and `kernel.state.objective_gap_signature` remain
  the explicit `H` / `D` carrier;
- `kernel.transition.stop_attempt_signature`,
  `kernel.transition.objective_gap_state`, and
  `kernel.transition.objective_gap_unchanged_attempts` remain the explicit `S`
  plus bounded `rho` / `M_{t+1}` residue carrier;
- no field there is now a simple compatibility summary that can disappear
  without either losing explicit semantics or widening other structures.

### Candidate C — collapse the state/transition/claims decomposition itself

Why it loses:

- removing the whole `claims` subcarrier would still run into the same
  `recommend_revert` blocker;
- folding `claims` into `state` or `transition` would rename structure rather
  than remove a real primitive;
- that would leave the returned kernel boundary no smaller in a way a serious
  reviewer would respect.

### Candidate D — compress the returned kernel-boundary composition directly

Why it loses:

- no stronger whole-boundary redundancy remains once the only live pressure
  point is the stored `recommend_revert` field;
- the next honest whole-boundary compression step is therefore blocked on the
  claim-core issue above rather than independently selectable.

## 4. Decision

The winning Gap-2 candidate at this boundary is:

- remaining reducible claim-core fields

The exact blocker is:

- stored `recommend_revert` cannot be removed honestly from `kernel.claims`
  without crossing into external policy dependence or widening returned kernel
  state with stop-policy inputs.

## 5. Exact Blocker Boundary

Blocking code path:

- `compute_stop_outcome(...)` in `cortex/stop_policy.py`

Blocking fact:

- `recommend_revert` is not a pure function of returned `kernel.state` plus
  returned `kernel.transition` alone.

Required extra inputs that are currently outside the returned kernel boundary:

- `mode`
- `fail_on_missing_challenge_coverage`
- `fail_on_requirement_audit_gap`
- `require_requirement_audit`

Why that matters:

- if `recommend_revert` were dropped from `kernel.claims`, then the returned
  kernel boundary would no longer carry its own canonical stop-claim core;
- recomputing it from external hook/config state would make the kernel less
  explicit;
- carrying those policy inputs inside the returned kernel would make the kernel
  object larger, not smaller.

## 6. Consequence

The next honest move is not another fake compression slice on this exact seam.

From this boundary:

- Gap-2 is blocked on claim-core reduction at `recommend_revert`;
- any further progress requires a new decision about whether policy inputs
  should remain external to the returned kernel boundary or be represented in a
  different bounded way;
- that decision should be reopened explicitly rather than smuggled in as a
  “small” compression edit.
