# Kernel Math Final Core Plan

Date: 2026-03-11

## 1. Purpose

This note defines the late-phase kernel target for Phase C.

It exists because the current hardening method has succeeded at removing a
large amount of residue, but is now close enough to diminishing returns that
late slices need a stronger standard than "another removable field exists."

The purpose of this plan is to make the remaining direction explicit:

- keep Cortex as one humane executive-layer product with a hard
  completion-boundary enforcement kernel;
- move the kernel toward a decently small formal core;
- keep adapter-preservation inside the closure standard;
- prefer object-shape reduction over residue-only cleanup.

## 2. Grounded Current Reality

- `observed`: the bounded control law is already explicit in
  `cortex/stop_policy.py`.
- `observed`: the current deficit abstraction is already explicit in
  `cortex/stop_signals.py`.
- `observed`: the returned stop object is still broad and mixed in
  `cortex/stop_runtime.py:55-65`.
- `observed`: many humane and adapter-facing stop outputs are already derived
  at the boundary in `cortex/stop_runtime.py:349-616`.
- `observed`: the branch has reached the point where some valid slices remove
  real residue but only barely reduce overall kernel shape.

That means the late-phase question is no longer:

- what nested field can disappear next?

It is now:

- what remaining move most clearly turns the kernel into a smaller explicit
  object while preserving humane and adapter-facing truth?

## 3. Research Basis

This plan is grounded in two primary mathematical frames.

### 3.1 Abstract Interpretation Pressure

Patrick Cousot and Radhia Cousot's lattice-model framing of abstract
interpretation gives the right pressure for Cortex's deficit state:

- concrete observations should be separated from the abstract state used for
  control;
- the kernel should reason over an explicit abstraction of evidence rather than
  a mixed bag of carriers.

Research anchor:

- Cousot and Cousot, *Abstract interpretation: a unified lattice model for
  static analysis of programs by construction or approximation of fixpoints*
  (POPL 1977)

### 3.2 Supervisory Control Pressure

The Ramadge-Wonham supervisory-control framework gives the right pressure for
bounded action:

- the controller should stay finite and bounded;
- it should restrict behavior honestly rather than widening into planner
  supervision;
- the right question is not "what global plan is optimal?" but "what bounded
  control action is justified by the current abstract state?"

Research anchors:

- Ramadge and Wonham, *The control of discrete event systems* (1989)
- Wonham and Ramadge, *Modular supervisory control of discrete-event systems*
  (1988)

Official source locations verified for this plan:

- `https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml`
- `https://www.control.utoronto.ca/~wonham/Publications.html`
- `https://collaborate.princeton.edu/en/publications/modular-supervisory-control-of-discrete-event-systems/`

### 3.3 Cortex-Specific Product Pressure

Those research frames are necessary but not sufficient.

Cortex is not only a controller. It is a shipped humane product through
adapters. So humane explanation and adapter-facing stop summaries must remain:

- truthful;
- subordinate to the hard kernel boundary;
- projections from canonical kernel state and evidence, not a second hidden
  kernel philosophy.

## 4. Final Mathematical Target

The final late-phase target is:

- `E_t`: concrete stop-time evidence;
- `H_t = eta_c(E_t)`: hard-gate / boundary fact surface;
- `D_t = alpha_c(E_t)`: canonical unresolved-deficit state;
- `S_t = sigma_c(E_t)`: current stop-attempt signature;
- `M_t`: minimal persisted memory needed for bounded non-memoryless control;
- `K_t = (H_t, D_t, M_t)`: canonical kernel state;
- `B_t = nu(H_t)`: hard verdict;
- `(R_t, M_{t+1}) = rho(H_t, D_t, S_t, M_t)`: bounded progress / memory update;
- `A_t = pi(c, H_t, D_t, M_t, R_t)`: finite control output;
- `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)`: canonical semantic claims;
- `Omega(C_t, E_t)`: humane and adapter-facing output projection.

The key late-phase pressure is:

- `E_t` should not be mistaken for `K_t`;
- `C_t` should remain the claim-bearing semantic surface;
- `Omega(...)` should not be stored as extra kernel-owned state if it can be
  projected honestly from `C_t` and `E_t`.

The paper-ready formal object and map layer for this target is now recorded in
`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`.
The current narrative paper scaffold built from that layer is now recorded in
`docs/KERNEL_MATH_PAPER_DRAFT.md`.

## 5. Structural Target In Code

Late Phase C should move the code toward a clearer internal split between:

- one small kernel-owned state object, equivalent to `K_t = (H_t, D_t, M_t)`;
- one bounded evidence boundary object carrying the surviving concrete
  evidence needed for outward explanation and adapter payloads.

The exact class names are not fixed by this note. The structural requirement
is.

What matters is that the repo becomes able to point to:

- canonical kernel state;
- canonical evidence boundary;
- projection helpers that turn canonical semantic claims plus evidence into
  runtime-facing outputs.

The live broad returned object in `cortex/stop_runtime.py:55-65` should become
smaller by making that split explicit.

## 6. Strategy Pivot

From this note forward, late Phase C should use a stricter standard.

A slice only beats closure if it does at least one of these:

- removes a top-level transport from the returned stop object;
- collapses an entire projection path rather than another nested leaf;
- makes humane/adaptor-facing explanation more clearly a projection from
  canonical kernel state and evidence;
- preserves adapter truth with direct proof.

A slice should lose to closure if it:

- removes only one more nested leaf while adding comparable projection
  scaffolding;
- leaves the top-level returned object shape materially unchanged;
- improves local neatness without making the kernel easier to explain in one
  pass.

## 7. Execution Plan

The late-phase plan is:

### Step 1 — Clean-Boundary Comparison Against Closure

From each clean boundary:

- compare closure against the strongest remaining bounded structural move;
- do not assume another slice wins simply because one exists.

### Step 2 — Final-Core Decision Pass

Before more residue slicing, compare:

- closure;
- continued micro-slicing;
- one bounded kernel-state / evidence-boundary structural move.

If the structural move does not clearly beat closure, stop slicing.

### Step 3 — First Bounded Structural Slice

If the structural move wins:

- implement one bounded state/evidence split seam only;
- preserve outward adapter and humane behavior;
- prove that at least one top-level mixed transport or projection path became
  smaller or disappeared.

### Step 4 — Projection Normalization

Only after the first structural seam lands:

- move more humane/adaptor-facing explanation onto explicit projection helpers
  from kernel state plus evidence;
- do not widen into adapter redesign.

### Step 5 — Adapter and Closure Audit

Before final closure:

- re-run adapter-preservation proof;
- run the explicit closure gate;
- close only if no stronger bounded next slice still beats closure.

## 8. Non-Goals

This plan does not authorize:

- a broad rewrite of the kernel;
- a second kernel or second philosophy;
- planner or supervisor drift;
- scalar completion scores;
- probabilistic truth policy;
- moving kernel meaning into adapters.

## 9. Success Condition For This Plan

This plan succeeds when the repo can honestly say:

- the kernel is now visibly explainable as canonical state plus evidence plus
  projections;
- humane and adapter-facing stop behavior are increasingly outputs of that
  same canonical kernel reality;
- remaining issues are weaker residue or later-cycle redesign pressure rather
  than one obvious current-cycle primitive that should still disappear.
