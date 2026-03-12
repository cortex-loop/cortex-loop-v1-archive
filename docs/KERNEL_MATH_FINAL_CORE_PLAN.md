# Kernel Math Final Core Plan

Date: 2026-03-11

## 1. Purpose

This note defines the late-phase kernel target that the old Phase C hardening
campaign reached and that the current kernel-first pre-critique program now
continues to pressure-test.

It exists because the current hardening method has succeeded at removing a
large amount of residue, but is now close enough to diminishing returns that
late slices need a stronger standard than "another removable field exists."

The purpose of this plan is to make the remaining direction explicit:

- keep Cortex as one humane executive-layer product with a hard
  completion-boundary enforcement kernel;
- move the kernel toward a decently small formal core;
- keep adapter-preservation inside the governing kernel standard;
- prefer object-shape reduction over residue-only cleanup.

Status note (2026-03-11):

- `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md` now records a passing Phase C closure
  audit from the true post-`C-S-44` boundary;
- `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` remains true as the immediate
  post-closure governance sync under that old threshold;
- this note remains active as the technical target/bar the branch should still
  pressure against;
- current governing kernel-program authority now lives in
  `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`, not in the old
  closure/disposition threshold alone.

## 2. Grounded Current Reality

- `observed`: the bounded control law is already explicit in
  `cortex/stop_policy.py`.
- `observed`: the current deficit abstraction is already explicit in
  `cortex/stop_signals.py`.
- `observed`: the returned stop path is now split into
  `StopPathOutcome(kernel=..., evidence=...)`, but the top-level `evidence`
  transport is now absent when no witness carrier survives; `kernel` carries
  explicit `state`, `transition`, and `claims` in
  `cortex/stop_runtime.py:61-110` and `cortex/stop_runtime.py:345-355`.
- `observed`: `kernel.state` now carries explicit hard facts beside
  `objective_gap_signature`, so the returned kernel-owned state is closer to
  `(H_t, D_t)` than it was at the post-`C-S-41` boundary.
- `observed`: `kernel.transition` now carries the current
  `stop_attempt_signature`
  plus explicit `objective_gap_state` and
  `objective_gap_unchanged_attempts`, so the first bounded `rho` embodiment is
  also live.
- `observed`: claim-bearing stop semantics are now concentrated in
  `kernel.claims`, an explicit `StopPathClaims` carrier in
  `cortex/stop_runtime.py:82-106`, and the main stop path now builds that
  carrier once in `run(...)` rather than returning a separate transition and
  helper-rebuilding claims on demand.
- `observed`: many humane and adapter-facing stop outputs are already derived
  at the boundary in `cortex/stop_runtime.py:363-605`.
- `observed`: requirement/truth evidence now keeps typed internal
  `gap_entries` continuity inside the returned evidence boundary, while outward
  report compatibility stays string-encoded only at the response projection
  edge.
- `observed`: `run(...)` and `canonical_claims(...)` now share one explicit
  post-transition verdict helper over returned hard facts plus transition, and
  focused tests prove canonical claims stay fixed when evidence and deficit
  bundles change while those explicit kernel inputs stay fixed.
- `observed`: challenge deficit canonicality is now tighter: a report-present
  challenge surface can no longer erase canonical challenge deficits merely by
  omitting typed `gap_entries` while still declaring missing, unverified, or
  uncheckable categories.
- `observed`: requirement/truth deficit canonicality is now tighter: canonical
  requirement and truth deficits no longer disappear merely because a parallel
  helper field is absent when typed internal report entries already carry the
  surviving deficit witness surface.
- `observed`: contract/invariant deficit canonicality is now tighter as a
  theorem-facing proof surface: canonical contract deficits are fixed only by
  typed structured-stop facts, and canonical invariant deficits are fixed only
  by typed invariant result state rather than warnings/diagnostics prose.
- `observed`: the live stop runtime no longer needs a synthetic
  `unknown_stop_failure` fallback: the current non-`completed`,
  non-`stuck` verdict producers already induce canonical deficits directly.
- `observed`: the current `failed_requirements` family is now tighter as a
  bounded completeness proof surface: requirement-audit gap,
  requirement-audit missing when required, and truth-claims gap each induce
  direct canonical deficits without post-`alpha_c(E)` repair.
- `observed`: the bounded `rho / pi` surface is now tighter as a proof surface:
  when prior gap memory and the current gap state match, changing only the
  prior stop-attempt signature can change outward loop diagnostics without
  changing transition residue or bounded control posture.
- `observed`: that bounded `rho / pi` determinacy surface is now wider than the
  original stagnant-branch proof: the reduced branch and the completed/stuck
  reset branch are also explicitly proved insensitive to changed prior
  stop-attempt signature when their bounded inputs match.
- `observed`: the same bounded determinacy surface now explicitly covers the
  `expanded` and `substituted` branches as well, so every currently embodied
  non-identical non-terminal memory-update branch is runtime-proved
  insensitive to changed prior stop-attempt signature when its bounded inputs
  match.
- `observed`: the current embodied `compute_stop_outcome(...)` law is now also
  explicitly test-proved over its declared policy inputs, hard facts, and
  bounded stage flags across the currently embodied verdict/control family.
- `observed`: returned challenge evidence is now tighter as a packaging
  surface: post-run `missing_categories`, `unverified_categories`,
  `uncheckable_categories`, and `ok` no longer cross the returned evidence
  boundary and are derived only at warning/metadata/response projection time
  from surviving challenge results plus `hard_facts.challenge_ok`.
- `observed`: the strict `missing_challenge_coverage` family is now tighter as
  a bounded completeness proof surface: missing challenge coverage and the
  current invalid-shape sibling case each induce direct canonical challenge
  deficits without post-`alpha_c(E)` repair.
- `observed`: `kernel.claims` is now smaller again: `stop_stage` no longer
  crosses the returned kernel boundary as stored claim state and is instead
  projected from `session_status` plus explicit transition state.
- `observed`: returned requirement/truth evidence no longer carries the broader
  post-run `RequirementAuditEvaluation` / `TruthClaimsEvaluation` scaffolding,
  and returned invariant evidence no longer carries the broader post-run
  `InvariantReport` compatibility scaffold; the returned evidence boundary now
  keeps only the surviving report/warning/result witness surface that still
  feeds outward repair and report projection.
- `observed`: returned requirement/truth evidence no longer crosses as empty
  shells when no surviving witness/report surface exists; those carriers are
  now absent from the returned evidence boundary and outward
  `requirement_audit_report` / `truth_claims_report` compatibility stays
  derived as `None` at projection time.
- `observed`: when no challenge/invariant/requirement/truth witness carrier
  survives, `StopPathOutcome.evidence` is now omitted entirely rather than
  crossing the returned boundary as an empty envelope.
- `observed`: returned challenge evidence no longer carries canonical
  `challenge_report.gap_entries` transport; the returned evidence boundary now
  keeps only the surviving challenge witness surface, while outward
  `challenge_report.gap_entries` compatibility is derived from canonical
  challenge deficits at the projection edge.
- `observed`: the old Phase C closure contest reached the point where
  residue-only slices no longer clearly beat closure.
- `observed`: the active successor program now reopens the remaining `K_t` /
  `O_t`, proof, and packaging pressure under a stricter pre-critique goal
  rather than treating those residuals as deferred by default.

That means the late-phase question is no longer "what nested field can
disappear next?"

It is now:

- what remaining move most clearly turns the kernel into a smaller explicit
  object while preserving humane and adapter-facing truth?
- what proof surface most honestly needs tightening before outside critique?
- and which residuals still materially block critique of the real kernel rather
  than merely sounding inelegant in prose?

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

Late kernel hardening should move the code toward a clearer internal split
between:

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

The next bounded structural compression seam is now also live:

- `StopPathOutcome(kernel=..., evidence=...)`
- `StopPathKernelBoundary(state=..., transition=..., claims=...)`
- with the further bounded reduction that `StopPathOutcome.evidence` is now
  absent when no witness carrier survives.

The first bounded hard-fact embodiment seam is now also live.
`kernel.state` now carries explicit hard facts beside
`objective_gap_signature`, so the stop kernel state is closer to
`K_t = (H_t, D_t, M_t)` than it was at the post-`C-S-41` boundary.

The first bounded transition embodiment seam is now also live.
`kernel.transition` now carries the current `S_t` carrier plus explicit
progress/memory-update residue from `rho(H_t, D_t, S_t, M_t)`.

The first bounded canonical-claim embodiment seam is now also live.
`kernel.claims` now concentrates the irreducible bounded verdict/control core:

- `session_status`
- `recommend_revert`

`kernel.transition` remains the explicit carrier for
`objective_gap_state` and `objective_gap_unchanged_attempts`, and outward
`objective_gap_reason` is projected from that transition rather than stored as a
second claim copy. `stop_stage` is now also projected from
`session_status + objective_gap_state` rather than stored inside
`kernel.claims`. The terminal/control compatibility summaries
`feedback_mode`, `terminate_session`, `proceed`, and `enforcement_pass` are
projected from that smaller returned claim core rather than stored inside
`kernel.claims` as overlapping summaries.

## 6. Current Program Standard

From this note forward under the active kernel-first pre-critique program, a
kernel move should justify itself by doing at least one of these:

- removes a top-level transport from the returned stop object;
- collapses an entire projection path rather than another nested leaf;
- makes one explicit `K_t` pressure materially smaller rather than only neater in
  prose;
- makes `nu(H_t)` explicit by carrying hard facts with kernel-owned state
  instead of reconstructing them from `D_t` plus evidence;
- makes `Sigma(H_t, D_t, M_t, R_t, A_t)` more explicit by carrying canonical
  stop claims in one bounded claim surface instead of spreading them across
  multiple payload/metadata helpers;
- makes humane/adaptor-facing explanation more clearly a projection from
  canonical kernel state and evidence;
- makes the main claim-bearing outward stop fields come from one explicit shared
  projection over returned `kernel.claims` plus `kernel.transition` rather than
  being reassembled independently across response and close-session builders;
- removes post-run evidence scaffolding that no longer changes kernel meaning,
  instead of preserving sanitized evaluation objects inside the returned
  evidence boundary;
- materially tightens one real theorem/proof surface instead of only naming it
  again;
- preserves adapter truth with direct proof.

A move should lose if it:

- removes only one more nested leaf while adding comparable projection
  scaffolding;
- leaves the top-level returned object shape materially unchanged;
- adds packaging without removing a real primitive or tightening a real proof
  obligation;
- only introduces a local helper while leaving `kernel_state` semantically as
  `D_t` residue;
- improves local neatness without making the kernel easier to explain in one
  pass.

## 7. Historical Phase C Execution Result

The old late-phase Phase C plan resolved as follows:

### Step 1 — Clean-Boundary Comparison Against Closure

From each clean boundary:

- compare closure against the strongest remaining bounded structural move;
- do not assume another slice wins simply because one exists.

### Step 2 — Final-Core Decision Pass

This decision is now resolved:

- `C-S-42` implemented one bounded hard-fact embodiment seam while preserving
  the current `kernel_state/evidence/transition` split.

### Step 3 — Next Bounded Structural Slice

That slice is now landed:

- `kernel_state` carries explicit hard facts plus deficits;
- `compute_stop_outcome(...)` and the main downstream stop projections read
  explicit hard facts rather than indirect reconstruction;
- outward adapter and humane behavior remain preserved.

### Step 4 — Reopen From The New Boundary

This step is now complete:

- the first bounded `H_t`, `rho`, and canonical-claim embodiments were treated
  as already landed;
- the remaining strongest candidate was reopened honestly against closure;
- no bounded post-`C-S-44` candidate still clearly beat closure.

### Step 5 — Adapter and Closure Audit

This step is now also complete:

- `C-F-74` reran the adapter-preservation proof and the explicit closure gate;
- closure won honestly from the true post-`C-S-44` boundary;
- the old threshold classified the remaining `K_t` / `O_t` and theorem pressure
  as later-cycle rather than a standing instruction for another Phase C slice;
- the current successor program reopens those pressures under a stricter
  pre-critique goal without falsifying the truth of that old closure result.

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
- `kernel_state` is no longer just `D_t` residue and the hard verdict path is
  already explainable as `nu(H_t)` from explicit hard facts;
- the bounded transition law is no longer only helper-mediated; the returned
  kernel boundary now carries explicit progress/memory-update residue from
  `rho`;
- the main claim-bearing stop semantics are no longer only helper-distributed
  or helper-rebuilt; one explicit returned bounded claim carrier now
  concentrates the canonical stop claims consumed by payload, metadata, and
  close-session handling;
- humane and adapter-facing stop behavior are increasingly outputs of that
  same canonical kernel reality;
- remaining issues are either active pre-critique obligations or genuinely
  non-kernel later work, not silent deferrals preserved by inertia.
