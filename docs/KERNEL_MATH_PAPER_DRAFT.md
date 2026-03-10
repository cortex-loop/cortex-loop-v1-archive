# Toward A Humane Completion-Boundary Kernel:
# Formalizing The Cortex Loop

Draft date: 2026-03-11

## Abstract

Cortex is a completion-boundary kernel for agentic coding systems. Its purpose
is not to plan tasks or optimize a scalar reward. Its purpose is to decide,
truthfully and with bounded control, whether an attempted completion should be
accepted, repaired, reoriented, halted, or declared stuck.

This draft argues that the live Cortex kernel is best understood as an
evidence-to-deficit abstraction paired with a bounded supervisory controller
and a projection layer for humane and adapter-facing explanation. The central
claim is that humane support and hard enforcement are not competing
philosophies. They are distinct projections from one canonical kernel-owned
reality.

The kernel's intended formal object is:

`K_t = (B_t, D_t, M_t)`

where `B_t` is bounded verdict state, `D_t` is explicit deficit state, and
`M_t` is minimal control memory. Concrete runtime evidence `E_t` is abstracted
into `D_t`, bounded control is computed from `(B_t, D_t, M_t)`, and humane or
adapter-facing outputs are projected from evidence and kernel state rather than
carried as a second hidden kernel.

The paper's practical thesis is that a humane executive-function layer for
agents becomes more trustworthy, not less, when it is subordinated to a hard
completion-boundary kernel with explicit state, bounded action, and
adapter-preserving projections.

## 1. Introduction

Most agent-control systems drift toward one of two poles:

- soft assistance that fails to enforce truth at the completion boundary; or
- rigid enforcement that becomes inhospitable to the agent and opaque to the
  human operator.

Cortex aims at a third path:

- one humane executive layer for the agent;
- one hard completion-boundary kernel for the human;
- one shipped product that must preserve the same truth through adapters.

The repo's current active plan and closure rules explicitly treat this as one
product problem rather than two layered philosophies
([docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md](docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md#L505),
[docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md](docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md#L54)).

The current implementation already exhibits that structure:

- concrete stop-time evidence is built in
  [cortex/stop_runtime.py](cortex/stop_runtime.py#L96);
- canonical deficit abstraction is computed in
  [cortex/stop_signals.py](cortex/stop_signals.py#L57);
- bounded control law is explicit in
  [cortex/stop_policy.py](cortex/stop_policy.py#L9);
- humane and adapter-facing outputs are projected in
  [cortex/stop_runtime.py](cortex/stop_runtime.py#L349),
  [cortex/core.py](cortex/core.py#L394),
  [cortex_ops_cli/gemini_hooks.py](cortex_ops_cli/gemini_hooks.py#L81), and
  [cortex_ops_cli/openai_app_server_bridge.py](cortex_ops_cli/openai_app_server_bridge.py#L460).

What remains incomplete is the shape of the returned stop object in
[cortex/stop_runtime.py](cortex/stop_runtime.py#L55), which still mixes kernel state and surviving evidence bundles. That remaining mixed shape is the main reason the implementation is not yet as mathematically elegant as the plan now is.

## 2. Research Basis

This draft is grounded in three formal-methods pressures.

### 2.1 Abstract Interpretation

Abstract interpretation gives the right pressure for Cortex's deficit layer:
concrete observations should be abstracted into a smaller control state, and
the controller should reason over that abstraction rather than over arbitrary
raw transport carriers.

This is why the current kernel treats canonical `ObjectiveGapEntry` values as
the meaningful internal deficit carrier rather than arbitrary report strings or
payload-specific fallbacks. The active formal-spec outline captures that as an
abstraction map `alpha(E_t) = D_t`
([docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md](docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md#L149)).

Research anchor:
- [Cousot & Cousot 1977](https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml)

### 2.2 Supervisory Control

The Ramadge-Wonham supervisory-control line gives the right pressure for
Cortex's bounded action layer. The core question is not "what global plan is
optimal?" but "what bounded control action is justified by the current
abstracted state?"

That is exactly how the live stop-policy law behaves: it produces a bounded
verdict and bounded stage rather than planner-style action search
([cortex/stop_policy.py](cortex/stop_policy.py#L9)).

Research anchors:
- [Wonham publications](https://www.control.utoronto.ca/~wonham/Publications.html)
- [Modular supervisory control of discrete-event systems](https://collaborate.princeton.edu/en/publications/modular-supervisory-control-of-discrete-event-systems/)

### 2.3 Runtime Verification

Cortex is not a theorem prover and not a generic planning shell. It is better
read as a rigorous runtime monitor/controller at the completion boundary.

That runtime-verification reading matters because it forces a key discipline:
verdicts and explanations should remain tied to the same evidence and state
system. Explanation must not become a second hidden narrative layer.

Research anchor:
- [Bartocci et al. 2019](https://link.springer.com/article/10.1007/s10703-018-0330-4)

## 3. Cortex Mission As A Mathematical Constraint

Cortex's product mission is not an afterthought to the math. It is a
constraint on the math.

The system must:

- preserve a hard truth boundary at completion time;
- support the agent humanely instead of merely punishing it;
- preserve that same kernel truth through adapters.

This means the formalism must reject several otherwise tempting moves:

- scalar completion scores;
- planner drift;
- learned or black-box truth policies;
- adapter-specific semantics that exceed kernel-owned meaning.

The active current-cycle plan, closure criteria, and final-core plan all
enforce that discipline
([docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md](docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md#L521),
[docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md](docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md#L116),
[docs/KERNEL_MATH_FINAL_CORE_PLAN.md](docs/KERNEL_MATH_FINAL_CORE_PLAN.md#L1)).

The right mathematical object is therefore not "a smart policy." It is a
bounded controller over explicit completion deficits, with humane and
adapter-facing explanation projected from the same canonical kernel reality.

## 4. Formal Object

The live formal-spec outline defines the following objects
([docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md](docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md#L67)):

### 4.1 Evidence

Let:

`E_t = (E_contract, E_challenge, E_requirement, E_truth, E_invariant, E_context)`

This is the concrete stop-time evidence object, assembled from parsed stop
fields, witness context, report payloads, and invariant results.

### 4.2 Deficit State

Let:

`D_t = (D_contract, D_challenge, D_requirement, D_truth, D_invariant)`

where each component is a finite set of canonical `ObjectiveGapEntry` values.

This is the live `objective_gap_signature`
([cortex/stop_signals.py](cortex/stop_signals.py#L57)).

### 4.3 Boundary Verdict

Let:

`B_t in {completed, failed_invariants, failed_stop_contract, failed_requirements, failed_challenges, missing_challenge_coverage, stuck}`

This is the hard verdict state computed by
[cortex/stop_policy.py](cortex/stop_policy.py#L9).

### 4.4 Minimal Memory

Let:

`M_t = (S_prev, D_prev, n_prev)`

where:

- `S_prev` is the previous stop-attempt signature,
- `D_prev` is the previous normalized deficit signature,
- `n_prev` is the unchanged-gap attempt count.

### 4.5 Action

Let:

`A_t in ({none, repair, reorient, halt} x {keep, revert})`

This is the effective bounded control output: stage plus revert recommendation.

### 4.6 Kernel State

The irreducible kernel-owned state is:

`K_t = (B_t, D_t, M_t)`

Concrete evidence `E_t` is not itself kernel state, and humane/adaptor-facing
projection is not itself kernel state.

## 5. Core Maps

### 5.1 Abstraction

Let:

`alpha(E_t) = D_t`

In the live code, this is primarily
[cortex/stop_signals.py](cortex/stop_signals.py#L57).

### 5.2 Boundary Verdict

Let:

`nu(config, E_t, D_t) = B_t`

This is the hard boundary verdict map, realized by
[cortex/stop_policy.py](cortex/stop_policy.py#L9)
over hard-gate facts assembled in
[cortex/stop_runtime.py](cortex/stop_runtime.py#L220).

### 5.3 Gap Dynamics / Memory Update

Let:

`rho(M_t, D_t, B_t, stuck_flag) = (gap_state_t, n_t, M_{t+1})`

The current dynamic labels are:

`{observed, stagnant, terminal_identical_gap, reduced, expanded, substituted}`

This is currently realized in
[cortex/stop_signals.py](cortex/stop_signals.py#L90).

### 5.4 Bounded Control

Let:

`pi(config, B_t, D_t, M_t) = A_t`

This is the bounded supervisory-control map. In the live repo it is realized
by:

- the hard verdict law in
  [cortex/stop_policy.py](cortex/stop_policy.py#L9)
- and post-run control projection helpers in
  [cortex/stop_runtime.py](cortex/stop_runtime.py#L845)

### 5.5 Runtime Projection

Let:

`Psi_runtime(E_t, K_t, A_t, config) = O_t`

where `O_t` covers:

- close-session metadata,
- stop response payload,
- adapter-facing summaries,
- humane warnings and repair targets.

This projection is distributed across:

- [cortex/stop_runtime.py](cortex/stop_runtime.py#L349)
- [cortex/core.py](cortex/core.py#L394)
- [cortex_ops_cli/gemini_hooks.py](cortex_ops_cli/gemini_hooks.py#L81)
- [cortex_ops_cli/openai_app_server_bridge.py](cortex_ops_cli/openai_app_server_bridge.py#L460)

## 6. Why The Blend Matters

The humane executive layer and the hard enforcement layer are not two
incompatible philosophies.

The hard kernel owns:

- truth,
- deficit state,
- bounded control,
- truthful stuck.

The humane layer owns:

- warnings,
- repair targets,
- adapter-facing guidance,
- human-readable diagnostics.

The elegant blend is not achieved by weakening enforcement. It is achieved by
making humane guidance a projection from the same canonical kernel state and
evidence that enforcement already uses.

That is why this late-phase work matters. If humane explanation is carried as
parallel kernel-owned transport, the system risks becoming philosophically
split. If it is projected from `E_t`, `K_t`, and `A_t`, the system becomes one
coherent product.

## 7. Theorem-Shaped Claims

The formal-spec outline now makes the paper's likely claims explicit
([docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md](docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md#L205)).

### 7.1 Memory Sufficiency

Current bounded control depends only on:

- current evidence / deficit state,
- previous stop-attempt signature,
- previous deficit signature,
- unchanged-gap counter.

It does not require arbitrary full session history.

### 7.2 Projection Conservativity

`Psi_runtime` should not add kernel meaning not already present in:

- `E_t`
- `K_t`
- bounded configuration

### 7.3 Adapter Preservation

Adapters should consume stable projections of kernel truth, not depend on
hidden nested transports.

### 7.4 Deficit Canonicality

Internal deficit state should be determined by canonical typed carriers, not by
secondary fallback strings or transport residue.

## 8. Current Limits

This is not yet a finished formal paper in the strongest sense.

What is still missing:

- the implementation has not yet completed the final state/evidence/projection
  split inside the stop-runtime object
  ([cortex/stop_runtime.py](cortex/stop_runtime.py#L55))
- some projection helpers remain embedded in the broad stop-runtime module
- the repo has not yet written explicit proof sketches for the theorem-shaped
  claims above
- the paper would still need worked traces and a precise statement of what is
  proved by tests versus what remains design-intent

So the right current claim is:

- the math is now mature enough for a paper draft and formal paper scaffold
- the implementation is not yet elegant enough to claim the paper is finished

## 9. Worked Trace Template

A paper-ready worked example should show:

1. concrete evidence `E_t`
2. deficit abstraction `D_t = alpha(E_t)`
3. boundary verdict `B_t`
4. memory update `rho(...)`
5. bounded action `A_t = pi(...)`
6. runtime projection `O_t = Psi_runtime(...)`

The current code already supports such a trace shape across:

- [cortex/stop_runtime.py](cortex/stop_runtime.py#L220)
- [cortex/stop_signals.py](cortex/stop_signals.py#L57)
- [cortex/stop_policy.py](cortex/stop_policy.py#L9)
- [cortex/stop_runtime.py](cortex/stop_runtime.py#L349)

## 10. Immediate Kernel-Perfecting Use

This draft is not only a publication scaffold. It is a kernel-perfecting
scaffold.

From here, the strongest remaining kernel slices should be judged by asking:

- does this move make `alpha`, `nu`, `rho`, `pi`, or `Psi_runtime` more explicit?
- does this move reduce the mixed shape of the returned stop object?
- does this move preserve adapter truth?
- does this move keep humane explanation as projection rather than second
  hidden state?

If a candidate cannot answer those questions well, closure should beat it.

## 11. Conclusion

Cortex is best understood as a humane completion-boundary kernel, not a planner
and not a soft advisory shell.

Its mathematical core is:

- evidence abstraction into explicit deficits,
- bounded supervisory control over those deficits,
- humane and adapter-facing projection from the same kernel-owned reality.

That is the right blend of the two philosophies. Hard truth is not opposed to
humane support. Hard truth is what lets humane support stay honest.

The implementation is not yet at the final elegant end state. But the formal
plan is now mature enough that the remaining work can be judged against one
paper-worthy mathematical object instead of a sequence of local cleanups.
