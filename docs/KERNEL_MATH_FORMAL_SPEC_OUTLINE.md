# Kernel Math Formal Specification Outline

Date: 2026-03-11

## 1. Purpose

This note turns the late-phase kernel plan into a paper-ready formal
specification outline.

It does not claim that the current repo has finished the final-core move. It
does define the mathematical object, maps, theorem candidates, and proof
obligations clearly enough that a formal paper can now be outlined without
inventing a second philosophy for Cortex.

The goal is one humane executive-layer product with one hard
completion-boundary kernel.

## 2. Live Kernel Reading

The current implementation already decomposes naturally into:

- concrete stop-time evidence built in `cortex/stop_runtime.py:96-239`;
- canonical deficit abstraction in `cortex/stop_signals.py:57-88`;
- bounded control law in `cortex/stop_policy.py:9-58`;
- post-run response, metadata, and adapter projections in
  `cortex/stop_runtime.py:349-558`, `cortex/core.py:394-476`,
  `cortex_ops_cli/gemini_hooks.py:81-120`, and
  `cortex_ops_cli/openai_app_server_bridge.py:460-558`.

What is still incomplete is the returned stop object shape in
`cortex/stop_runtime.py:55-71`, which still mixes canonical kernel state and
surviving evidence bundles.

## 3. Research Basis

This outline is grounded in three formal-methods pressures.

### 3.1 Abstract Interpretation

Cousot-Cousot gives the right pressure for the deficit object:

- concrete observations should be abstracted into a smaller control state;
- the controller should reason over the abstraction, not over arbitrary raw
  transport carriers.

Research anchor:

- Cousot and Cousot, *Abstract interpretation: a unified lattice model for
  static analysis of programs by construction or approximation of fixpoints*
  (POPL 1977)

### 3.2 Supervisory Control

The Ramadge-Wonham line gives the right pressure for bounded control:

- control should stay finite;
- it should be minimally restrictive within the stated product law;
- it should not widen into planner supervision.

Research anchors:

- Ramadge and Wonham, *The control of discrete event systems* (1989)
- Wonham and Ramadge, *Modular supervisory control of discrete-event systems*
  (1988)

### 3.3 Runtime Verification Pressure

Cortex is not a full-program theorem prover. It is a rigorous execution-boundary
monitor and controller. That makes runtime-verification pressure relevant:

- verdicts are computed from actual executions and evidence;
- explanation should stay tied to the same verdict system rather than becoming
  a parallel narrative layer.

Research anchor:

- Bartocci et al., *A survey of challenges for runtime verification from
  advanced application domains (beyond software)* (2019)

## 4. Formal Objects

### 4.1 Evidence Space

Let `E_t` be the concrete stop-time evidence object:

`E_t = (E_contract, E_challenge, E_requirement, E_truth, E_invariant, E_context)`

where:

- `E_contract` is the parsed stop-contract fact surface from
  `cortex/stop_contract.py`;
- `E_challenge` is challenge-coverage evidence and any evaluated
  `ChallengeReport`;
- `E_requirement` is requirement-audit evidence and report surface;
- `E_truth` is truth-claims evidence and report surface;
- `E_invariant` is invariant evidence, especially invariant `results`;
- `E_context` is the bounded supporting context needed for stop-time
  interpretation, especially witness signals and prior stored session facts.

### 4.2 Deficit State

Let `G` be the set of canonical `ObjectiveGapEntry` values produced by the
kernel.

Let the deficit state be a product of finite gap-entry sets:

`D_t = (D_contract, D_challenge, D_requirement, D_truth, D_invariant)`

with each component in `P_f(G)`, the finite powerset of canonical gap entries.

This is the current `objective_gap_signature` in
`cortex/stop_signals.py:57-88`, after normalization.

The natural partial order is componentwise subset:

`D_a <= D_b` iff `D_a[i] subseteq D_b[i]` for every component `i`.

That order is useful for reasoning about reduction and expansion, even though
the live controller also admits substitution and therefore is not purely
monotone.

### 4.3 Boundary Verdict State

Let `B_t` be the hard boundary verdict state:

`B_t in {completed, failed_invariants, failed_stop_contract, failed_requirements, failed_challenges, missing_challenge_coverage, stuck}`

This is the current `session_status` produced by `compute_stop_outcome(...)` in
`cortex/stop_policy.py:9-58`.

### 4.4 Memory State

Let `M_t` be the minimal persisted memory needed for bounded non-memoryless
control:

`M_t = (S_prev, D_prev, n_prev)`

where:

- `S_prev` is the previous stop-attempt signature;
- `D_prev` is the previous normalized deficit signature;
- `n_prev` is the previous unchanged-gap attempt count.

This is exactly the memory currently read in `cortex/stop_runtime.py:268-279`
and used in `cortex/stop_signals.py:116-144`.

### 4.5 Action Space

Let the finite control output be:

`A_t in ({none, repair, reorient, halt} x {keep, revert})`

The first component is the bounded feedback/control stage. The second is the
revert recommendation bit.

This is the current effective action shape produced by
`cortex/stop_policy.py:60-79` and reprojected in
`cortex/stop_runtime.py:366-517`.

### 4.6 Kernel State

The irreducible kernel-owned state is:

`K_t = (B_t, D_t, M_t)`

Concrete evidence `E_t` is not itself kernel state, and outward explanation is
not itself kernel state.

## 5. Core Maps

### 5.1 Abstraction

Let:

- `alpha_contract(E_contract) -> D_contract`
- `alpha_challenge(E_challenge) -> D_challenge`
- `alpha_requirement(E_requirement) -> D_requirement`
- `alpha_truth(E_truth) -> D_truth`
- `alpha_invariant(E_invariant) -> D_invariant`

and:

`alpha(E_t) = D_t`

In the live repo, that abstraction is implemented by
`build_objective_gap_signature(...)` in `cortex/stop_signals.py:57-88`.

### 5.2 Boundary Verdict

Let:

`nu(config, E_t, D_t) -> B_t`

be the hard boundary verdict map.

In the live repo, this is approximated by `compute_stop_outcome(...)` in
`cortex/stop_policy.py:9-58`, driven by hard-gate facts derived in
`cortex/stop_runtime.py:220-257`.

### 5.3 Gap-Dynamics / Memory Update

Let:

`rho(M_t, D_t, B_t, stuck_flag) -> (gap_state_t, n_t, M_{t+1})`

where `gap_state_t` is the bounded objective-gap dynamic label:

`{observed, stagnant, terminal_identical_gap, reduced, expanded, substituted}`

This is the current relation in `cortex/stop_signals.py:90-144`.

### 5.4 Control Projection

Let:

`pi(config, B_t, D_t, M_t) -> A_t`

be the bounded control projection.

In current code, this is implemented by the combination of:

- `compute_stop_outcome(...)` in `cortex/stop_policy.py:9-58`
- `_derived_stop_stage(...)` and `_derived_recommend_revert(...)` in
  `cortex/stop_runtime.py:845-885`

### 5.5 Runtime Projection

Let:

`Psi_runtime(E_t, K_t, A_t, config) -> O_t`

where `O_t` is the outward runtime payload family:

- close-session metadata
- stop response payload
- adapter/bridge-facing stop summaries
- humane warnings and repair targets

This is currently spread across:

- `cortex/stop_runtime.py:349-558`
- `cortex/core.py:394-476`
- `cortex_ops_cli/gemini_hooks.py:81-120`
- `cortex_ops_cli/openai_app_server_bridge.py:460-558`

## 6. Formal Claims Worth Proving

These are the theorem-shaped claims the current plan should mature toward.

### 6.1 Memory Sufficiency

Current bounded control depends only on:

- current evidence/deficit state,
- previous stop-attempt signature,
- previous deficit signature,
- unchanged-gap counter.

It does not require arbitrary full session history.

This is directly supported by the live reads in `cortex/stop_runtime.py:268-279`
and `cortex/stop_signals.py:116-144`.

### 6.2 Projection Conservativity

`Psi_runtime` should not add kernel meaning not already present in:

- `E_t`
- `K_t`
- bounded configuration

In repo terms:

- response payloads, metadata, and adapter summaries may reformat or summarize,
  but they should not invent extra kernel-owned truth beyond the canonical
  evidence and state.

### 6.3 Adapter Preservation

Shipped adapters should consume stable projections of canonical kernel truth,
not depend on hidden nested transports.

This is already mostly true in the current bridge surfaces:

- `cortex_ops_cli/gemini_hooks.py:81-120`
- `cortex_ops_cli/openai_app_server_bridge.py:460-558`

### 6.4 Deficit Canonicality

For report-present requirement/truth/challenge surfaces, the internal deficit
state should be determined by canonical typed gap-entry carriers rather than by
secondary fallback summaries.

This claim is stronger now than earlier in Phase C because the recent slices
removed multiple fallback and reparsing branches.

## 7. Explicit Non-Claims

This formalization does **not** currently claim:

- global optimality of actions;
- probabilistic correctness or calibrated confidence;
- monotone progress in every slice;
- a fully unified evidence algebra across all surfaces;
- theorem-prover-grade proof of the current implementation.

This remains a bounded formal specification outline for a completion-boundary
controller, not a claim of finished mechanized verification.

## 8. Current Proof Obligations

Before a paper could claim the implementation matches the formal object cleanly,
the repo should still resolve or bound these obligations:

- the returned stop object in `cortex/stop_runtime.py:55-71` still mixes kernel
  state and surviving evidence;
- the first explicit kernel-state / evidence-boundary split is not yet landed;
- some humane warning/report surfaces are still reconstructed through
  projection helpers that remain embedded in the broad stop-runtime module;
- the paper should state clearly which propositions are proved by code shape
  and tests, and which remain design-intent propositions.

## 9. Worked Trace Shape

A paper-ready worked trace should show:

1. concrete stop evidence `E_t`;
2. canonical deficit abstraction `D_t = alpha(E_t)`;
3. hard verdict `B_t`;
4. memory update `rho(...)`;
5. bounded control `A_t`;
6. outward projection `Psi_runtime(...)`.

The current code already supports such a worked trace because those stages are
visibly separated across:

- `cortex/stop_runtime.py:220-341`
- `cortex/stop_signals.py:57-144`
- `cortex/stop_policy.py:9-79`
- `cortex/stop_runtime.py:349-558`

## 10. Paper Structure This Enables

This outline is now strong enough to support a real paper plan:

1. Cortex mission and product constraints
2. Formal object (`E_t`, `K_t`, `A_t`, `Psi_runtime`)
3. Deficit abstraction and partial order
4. Bounded supervisory-control law
5. Humane and adapter-facing projection law
6. Implementation mapping to live code
7. Theorem candidates and empirical limits
8. Worked traces and adapter-preservation evidence

That narrative scaffold is now drafted directly in
`docs/KERNEL_MATH_PAPER_DRAFT.md`.

## 11. How To Use This Note

Use this note as the bridge between:

- the strategic late-phase plan in `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- and any later paper, closure audit, or final structural slice

From this point, a kernel-math slice should ideally justify itself by naming
which map or object it clarifies:

- `alpha`
- `nu`
- `rho`
- `pi`
- `Psi_runtime`
- or the explicit separation between `E_t` and `K_t`

If a candidate cannot make one of those more explicit, it should lose to
closure or a stronger structural move.
