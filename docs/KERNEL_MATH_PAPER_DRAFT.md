# Toward A Humane Completion-Boundary Kernel

Draft date: 2026-03-11

## Abstract

Cortex is a completion-boundary kernel for agentic coding systems. It is not a
planner, not a reward optimizer, and not a soft advisory shell. Its task is to
decide, truthfully and with bounded control, whether an attempted completion
should be accepted, repaired, reoriented, halted, or declared stuck.

This paper draft argues that Cortex is best understood as a bounded controller
over explicit completion deficits. The central mathematical claim is that hard
enforcement and humane executive support are not competing philosophies. They
are two projection layers from one canonical kernel-owned reality.

The intended kernel object is:

`K_t = (B_t, D_t, M_t)`

where `B_t` is hard boundary state, `D_t` is explicit deficit state, and
`M_t` is minimal control memory. Concrete runtime evidence `E_t` is abstracted
into `D_t`; bounded control is computed from `(B_t, D_t, M_t)`; and humane or
adapter-facing outputs are projected from evidence plus kernel state rather
than carried as a second hidden kernel.

This draft is intentionally precise about the distinction between the live
implementation and the intended formal object. The plan is now mature enough to
support a serious paper. The implementation is not yet fully at the elegant end
state the paper describes.

## 1. Scope And Claim Discipline

This document is a paper draft, not a proof-complete paper.

Its claims are intentionally bounded:

- `claimed`: Cortex can be formalized as evidence abstraction plus bounded
  control plus projection.
- `claimed`: this formalization matches the direction of the live code and the
  current late-phase kernel plan.
- `not yet claimed`: the implementation already perfectly embodies the formal
  object.
- `not yet claimed`: the theorem-shaped statements below have full formal
  proofs.

That discipline matters because the live implementation still returns a broad
mixed post-stop object in [cortex/stop_runtime.py](cortex/stop_runtime.py#L55).
The paper should clarify the target, not pretend the code has already reached
it.

## 2. Problem Statement

Agent-control systems often drift toward one of two failures:

- soft assistance that loses truth at the completion boundary; or
- rigid enforcement that becomes inhospitable to the agent and opaque to the
  human operator.

Cortex is trying to solve a sharper problem:

- maintain a hard truthful completion boundary;
- help the agent recover, reorient, and improve before false completion is
  accepted;
- preserve the same kernel-owned meaning through shipped adapters.

That product mission is explicit in
[docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md](docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md#L505)
and is closure-blocking in
[docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md](docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md#L54).

So the mathematical object we want is constrained from the start. It must be:

- truthful;
- bounded;
- humane;
- adapter-preserving;
- small enough to be legible.

## 3. Research Basis

This draft is grounded in three formal-methods pressures.

### 3.1 Abstract Interpretation Pressure

The right internal state for Cortex is not arbitrary raw transport. It is an
abstraction of concrete stop-time evidence into a smaller deficit object.

That pressure is well captured by abstract interpretation: concrete
observations should be mapped into a tractable abstract domain that supports
sound control reasoning.

Research anchor:
- [Cousot & Cousot 1977](https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml)

In the live code, this pressure appears in canonical typed
`ObjectiveGapEntry` carriers and in
[cortex/stop_signals.py](cortex/stop_signals.py#L57), which builds the
objective-gap signature from typed inputs rather than arbitrary strings.

### 3.2 Supervisory-Control Pressure

The core control question for Cortex is not "what globally optimal plan should
the agent follow?" It is "what bounded control action is justified by the
current abstracted completion state?"

That pressure aligns with supervisory-control thinking:

- explicit event/state interpretation;
- bounded admissible actions;
- control constrained by hard safety/truth conditions.

Research anchors:
- [Wonham publications](https://www.control.utoronto.ca/~wonham/Publications.html)
- [Modular supervisory control of discrete-event systems](https://collaborate.princeton.edu/en/publications/modular-supervisory-control-of-discrete-event-systems/)

The live kernel already behaves this way in
[cortex/stop_policy.py](cortex/stop_policy.py#L9): it computes a bounded stop
verdict rather than performing planner-style action search.

### 3.3 Runtime-Verification Pressure

Cortex is also best understood as a completion-boundary runtime controller. It
evaluates a concrete attempted completion against a finite collection of
obligations and produces a truthful runtime verdict plus bounded follow-up
guidance.

That reading matters because it imposes an explanation discipline: the system's
verdicts and the system's humane explanations should be projections from the
same evidence and state, not parallel stories.

Research anchor:
- [Bartocci et al. 2019](https://link.springer.com/article/10.1007/s10703-018-0330-4)

## 4. Cortex Mission As A Mathematical Constraint

The product mission is not decoration on top of the math. It constrains the
math itself.

The system must:

- keep a hard completion boundary;
- help the agent recover without lying;
- preserve the same kernel truth through adapters.

This rules out several tempting but wrong mathematical directions:

- scalar completion scores;
- expected-utility planning over "how complete" something feels;
- black-box learned truth policies;
- adapter-specific meanings that exceed kernel-owned meaning.

The repo now states this explicitly across the active authority stack:

- [docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md](docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md#L521)
- [docs/KERNEL_MATH_FINAL_CORE_PLAN.md](docs/KERNEL_MATH_FINAL_CORE_PLAN.md#L1)
- [docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md](docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md#L116)

So the right object is not "a smart agent manager." It is a bounded completion
controller whose humane guidance remains subordinate to truth.

## 5. Live Kernel Versus Target Kernel

This distinction is the most important thing the first draft did not make sharp
enough.

### 5.1 Target Formal Object

The intended irreducible kernel-owned state is:

`K_t = (B_t, D_t, M_t)`

where:

- `B_t` is hard boundary state;
- `D_t` is canonical deficit state;
- `M_t` is minimal memory required for bounded control.

Concrete evidence `E_t` is separate from that state.
Humane/adaptor-facing outputs `O_t` are also separate from that state.

### 5.2 Live Returned Object

The live returned stop object is `StopPathOutcome` in
[cortex/stop_runtime.py](cortex/stop_runtime.py#L55). It still mixes:

- evidence bundles:
  - `challenge_report`
  - `invariant_report`
  - `requirement_audit`
  - `truth_claims`
- kernel state:
  - `session_status`
  - `stop_attempt_signature`
  - `objective_gap_state`
  - `objective_gap_unchanged_attempts`
  - `objective_gap_signature`

That mixed shape is the main remaining elegance defect.

### 5.3 Late-Phase Reality

Recent Phase C work has removed many redundant post-run nested transports from
those evidence bundles, but that is not the same thing as having finished the
state/evidence split.

So the correct current statement is:

- the repo now knows what the kernel should mathematically be;
- the repo does not yet fully return that mathematical object as such.

## 6. Formal Objects

The live formal-spec outline is in
[docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md](docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md#L67).
The paper-ready object layer is:

### 6.1 Evidence

`E_t = (E_contract, E_challenge, E_requirement, E_truth, E_invariant, E_context)`

This is concrete stop-time evidence assembled in
[cortex/stop_runtime.py](cortex/stop_runtime.py#L96).

### 6.2 Deficit State

`D_t = (D_contract, D_challenge, D_requirement, D_truth, D_invariant)`

where each component is a finite set of canonical `ObjectiveGapEntry` values.

This is the live `objective_gap_signature` built in
[cortex/stop_signals.py](cortex/stop_signals.py#L57).

### 6.3 Hard Boundary State

`B_t in {completed, failed_invariants, failed_stop_contract, failed_requirements, failed_challenges, missing_challenge_coverage, stuck}`

This is computed by [cortex/stop_policy.py](cortex/stop_policy.py#L9).

### 6.4 Minimal Memory

`M_t = (S_prev, D_prev, n_prev)`

where:

- `S_prev` is the previous stop-attempt signature,
- `D_prev` is the previous normalized deficit signature,
- `n_prev` is the unchanged-gap attempt count.

### 6.5 Bounded Action

`A_t in ({none, repair, reorient, halt} x {keep, revert})`

This is the effective bounded control output: stop stage plus revert
recommendation.

### 6.6 Runtime Output

`O_t`

This includes:

- close-session metadata;
- stop response payload;
- humane warnings and repair targets;
- adapter-facing summaries.

The central design claim is that `O_t` should be a projection from evidence,
kernel state, and bounded configuration. It should not be a second hidden
kernel.

## 7. Core Maps

### 7.1 Evidence Abstraction

`alpha(E_t) = D_t`

Live implementation:
[cortex/stop_signals.py](cortex/stop_signals.py#L57)

### 7.2 Boundary Verdict

`nu(config, E_t, D_t) = B_t`

Live implementation:

- hard verdict computation:
  [cortex/stop_policy.py](cortex/stop_policy.py#L9)
- hard-gate fact assembly:
  [cortex/stop_runtime.py](cortex/stop_runtime.py#L220)

### 7.3 Gap Dynamics / Memory Update

`rho(M_t, D_t, B_t, stuck_flag) = (gap_state_t, n_t, M_{t+1})`

Current live labels:

`{observed, stagnant, terminal_identical_gap, reduced, expanded, substituted}`

Live implementation:
[cortex/stop_signals.py](cortex/stop_signals.py#L90)

### 7.4 Bounded Supervisory Action

`pi(config, B_t, D_t, M_t) = A_t`

Live implementation:

- hard bounded verdict:
  [cortex/stop_policy.py](cortex/stop_policy.py#L9)
- post-run control projection helpers:
  [cortex/stop_runtime.py](cortex/stop_runtime.py#L845)

### 7.5 Runtime Projection

`Psi_runtime(E_t, K_t, A_t, config) = O_t`

Live implementation is currently distributed across:

- [cortex/stop_runtime.py](cortex/stop_runtime.py#L349)
- [cortex/core.py](cortex/core.py#L394)
- [cortex_ops_cli/gemini_hooks.py](cortex_ops_cli/gemini_hooks.py#L81)
- [cortex_ops_cli/openai_app_server_bridge.py](cortex_ops_cli/openai_app_server_bridge.py#L460)

The implementation is therefore already close to this mathematical shape, but
still not fully encoded that way in the returned object model.

## 8. Humane Support As Projection, Not Softening

This is the philosophical heart of the paper.

The humane executive layer should not weaken enforcement. It should make the
same hard kernel state legible and actionable to the agent.

So:

- the hard kernel owns verdicts, deficits, memory, and truthful stuck;
- the humane layer owns warnings, repair targets, and human-readable guidance;
- the humane layer does **not** own a second private truth.

That is why projection matters. If humane explanation is a projection from
`E_t`, `K_t`, and `A_t`, then the product is coherent. If humane explanation is
stored as a second hidden state layer, the product is philosophically split.

The current repo is materially better on this than it was earlier in Phase C,
but the broad returned stop object still shows that the implementation has not
fully finished the move.

## 9. Adapter Preservation Principle

Cortex is a kernel that ships through adapters. That means a mathematical
account of Cortex is incomplete if it ignores runtime projection and adapter
preservation.

This is the adapter-preservation principle:

If an adapter-facing output changes meaning, then the kernel story is not
finished, even if the internal state got smaller.

The live adapter bridges are already good evidence of the intended direction:

- Gemini consumes explicit kernel result surfaces and warnings in
  [cortex_ops_cli/gemini_hooks.py](cortex_ops_cli/gemini_hooks.py#L81)
- OpenAI assisted correction reads explicit stop findings and repair targets in
  [cortex_ops_cli/openai_app_server_bridge.py](cortex_ops_cli/openai_app_server_bridge.py#L460)

This strengthens the paper's thesis:

- adapters should read stable projections of kernel truth;
- adapters should not depend on hidden nested stop-state residue.

## 10. Theorem-Shaped Claims

The live formal-spec outline already names theorem candidates. The current
paper-ready claims should be read as propositions to prove, not already-proved
theorems.

### 10.1 Memory Sufficiency

The current bounded control law depends only on:

- current evidence / deficit state,
- previous stop-attempt signature,
- previous deficit signature,
- unchanged-gap attempt count.

It does not require arbitrary full session history.

### 10.2 Projection Conservativity

`Psi_runtime` should not add kernel meaning not already present in:

- `E_t`
- `K_t`
- bounded configuration

### 10.3 Adapter Truth Preservation

Shipped adapters should preserve kernel-owned stop meaning rather than add a
second philosophy or lose a required one.

### 10.4 Deficit Canonicality

Internal deficit state should be determined by canonical typed carriers rather
than secondary fallback strings or transport residue.

## 11. Implementation Gaps That Still Matter

This is the section that most needs to stay brutally honest.

The implementation is not yet at the elegant end state because:

- `StopPathOutcome` still mixes evidence and kernel state in
  [cortex/stop_runtime.py](cortex/stop_runtime.py#L55)
- many recent slices removed post-run nested residue without yet collapsing the
  top-level mixed shape
- projection machinery is still concentrated in a broad stop-runtime module
  rather than a visibly smaller state/evidence/projection split

So the paper is now mature as a formal plan, but the implementation still has
to catch up.

## 12. Worked Trace Template

A paper-ready worked example should show:

1. concrete evidence `E_t`
2. deficit abstraction `D_t = alpha(E_t)`
3. hard boundary verdict `B_t = nu(...)`
4. memory update `rho(...)`
5. bounded action `A_t = pi(...)`
6. humane/adaptor-facing projection `O_t = Psi_runtime(...)`

The live code already supports such a trace structure across:

- [cortex/stop_runtime.py](cortex/stop_runtime.py#L220)
- [cortex/stop_signals.py](cortex/stop_signals.py#L57)
- [cortex/stop_policy.py](cortex/stop_policy.py#L9)
- [cortex/stop_runtime.py](cortex/stop_runtime.py#L349)

## 13. Kernel-Perfecting Use

This draft should be used as a kernel-perfecting scaffold, not as a vanity
artifact.

From here, a candidate slice should beat closure only if it clearly improves
one of these:

- `alpha`
- `nu`
- `rho`
- `pi`
- `Psi_runtime`
- or the top-level state/evidence split implied by them

That is the late-phase bar.

If a candidate only removes another nested residue field but does not make the
kernel's visible shape smaller or more coherent, closure should start winning.

## 14. Conclusion

Cortex is best understood as a humane completion-boundary kernel.

Its mathematical core is:

- evidence abstraction into explicit deficits;
- bounded supervisory control over those deficits;
- humane and adapter-facing projection from the same kernel-owned reality.

That is the right blend of the two philosophies. Hard truth is not opposed to
humane support. Hard truth is what lets humane support remain honest.

The implementation is not yet at the final elegant end state. But the formal
draft is now mature enough to judge the remaining work against one explicit
mathematical object instead of a sequence of disconnected local cleanups.
