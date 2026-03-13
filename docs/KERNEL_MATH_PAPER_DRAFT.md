# Toward A Humane Completion-Boundary Kernel

Draft date: 2026-03-13

## Abstract

Cortex is a completion-boundary kernel for agentic coding systems. It is not a
planner, not a reward optimizer, and not a soft advisory shell. Its task is to
decide, truthfully and with bounded control, whether an attempted completion
should be accepted, repaired, reoriented, halted, or declared stuck, while
keeping humane executive support and shipped adapter behavior aligned with the
same kernel-owned truth.

This draft adopts the following working semantics:

- `E_t`: concrete stop-time evidence
- `H_t = eta_c(E_t)`: hard-gate / boundary fact surface
- `D_t = alpha_c(E_t)`: unresolved-deficit state
- `S_t = sigma_c(E_t)`: current stop-attempt signature
- `M_t`: bounded control memory
- `K_t = (H_t, D_t, M_t)`
- `B_t = nu(H_t)`
- `(R_t, M_{t+1}) = rho(H_t, D_t, S_t, M_t)`
- `A_t = pi(c, H_t, D_t, M_t, R_t)`
- `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)`
- `O_t = Omega(C_t, E_t)`

The draft is intentionally explicit about three levels:

- canonical working semantics
- bounded theorem status
- implementation mismatch

The key claim is not that the live code already matches this perfectly. The
claim is that this is now the smallest honest semantic object that lets hard
truth, humane support, and adapter preservation belong to one mathematical
story.

## 1. Scope And Claim Discipline

This is still a draft, not a proof-complete paper.

What is claimed now:

- the live code is better modeled by `H/D/S/M` than by `B/D/M` alone;
- humane and adapter-facing behavior should be projection from canonical claims
  plus evidence, not a second hidden truth layer;
- hard-fact sufficiency, deficit soundness, memory sufficiency, and projection
  conservativity are all landed as bounded/local theorems on the current
  embodied producer and projection families;
- adapter preservation is landed for the current theorem-backed set: Gemini
  native, OpenAI assisted, and Claude native, with native OpenAI explicitly
  outside that closed set on current evidence;
- retry and graveyard are runtime/product heuristics, while executive support
  is witness/output support rather than open kernel-owned semantics.

What is not yet claimed:

- universal theorem closure for every future producer, projection shape, or
  runtime host;
- that native OpenAI belongs inside the closed theorem-backed set on the
  current evidence base;
- that the implementation has already reached the final-minimal kernel object or
  that this draft is the finished paper.

## 2. Mission As Mathematical Constraint

The mission is not decoration around the equations. It constrains the
equations.

Cortex must:

- keep a hard truthful completion boundary;
- give the agent humane bounded executive support;
- preserve the same kernel-owned meaning through shipped adapters.

This rules out several tempting directions:

- scalar completion scores;
- planner/supervisor drift;
- probabilistic truth policies;
- adapter-specific semantic compensation.

So the kernel must expose one canonical semantic reality and force humane and
adapter-facing outputs to remain projections from it.

## 3. Research Basis

Three research pressures shape this draft.

### 3.1 Abstract Interpretation

The kernel should control over an abstraction of evidence, not over raw
transport.

Research anchor:
- [Cousot & Cousot 1977](https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml)

### 3.2 Supervisory Control

The kernel should produce a finite, bounded control response rather than a
planner policy.

Research anchors:
- [Wonham publications](https://www.control.utoronto.ca/~wonham/Publications.html)
- [Modular supervisory control of discrete-event systems](https://collaborate.princeton.edu/en/publications/modular-supervisory-control-of-discrete-event-systems/)

### 3.3 Runtime Verification

The kernel is evaluating concrete attempted completions at a runtime boundary.
That makes verdicts and explanations answerable to the same monitored reality.

Research anchor:
- [Bartocci et al. 2019](https://link.springer.com/article/10.1007/s10703-018-0330-4)

## 4. Live Kernel Versus Target Kernel

### 4.1 Canonical Working Semantics

The working semantic split is now:

- evidence `E_t`
- hard facts `H_t`
- unresolved deficits `D_t`
- current stop signature `S_t`
- bounded memory `M_t`
- verdict `B_t`
- progress/memory update `R_t, M_{t+1}`
- bounded action `A_t`
- canonical claims `C_t`
- output/witness layer `O_t`

The crucial shift is that the kernel object is no longer modeled as
`(B_t, D_t, M_t)` directly. Instead:

- `H_t` is kernel-owned state
- `B_t` is a verdict derived from `H_t`
- `C_t` is the semantic claim surface
- `O_t` is only rendering and witnesses

### 4.2 Live Implementation Mismatch

The live stop-boundary return shape in `cortex/stop_runtime.py` now matches the
stabilized carrier split, but it is still not yet the final semantic object.

It currently returns:

- `kernel`, a returned boundary carrier containing explicit
  `state`, `signature`, `transition`, `action`, and `claims`
- `witness`, an optional returned witness carrier containing
  `challenge_report`, `invariant_report`, `requirement_audit`, and
  `truth_claims`

So the draft is now claiming explicit embodied carriers for `H_t`, `D_t`,
`S_t`, `M_t`, `R_t`, `M_{t+1}`, `A_t`, `C_t`, and the surviving witness
boundary on `StopPathOutcome(kernel, witness)`, not a smaller verdict/control
core with mixed transport still hidden in peer fields. What remains outside the
current completion-guide finish line is final-minimal compression and paper
presentation polish, not discovery of where the semantic carriers live.

## 5. Closed Factorization

For fixed runtime configuration `c`:

- `(H_t, D_t, S_t) = (eta_c(E_t), alpha_c(E_t), sigma_c(E_t))`
- `K_t = (H_t, D_t, M_t)`
- `B_t = nu(H_t)`
- `(R_t, M_{t+1}) = rho(H_t, D_t, S_t, M_t)`
- `A_t = pi(c, H_t, D_t, M_t, R_t)`
- `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)`
- `O_t = Omega(C_t, E_t)`

Interpretation:

- `eta_c` extracts gate truth relevant to verdict formation
- `alpha_c` extracts unresolved obligations
- `sigma_c` extracts current stop-attempt signature needed for bounded memory
- `rho` updates memory and progress state
- `Sigma` collects canonical semantic claims
- `Omega` renders humane and adapter-facing output using canonical claims plus
  evidence witnesses

## 6. Spaces And Meanings

- `E_t`: concrete stop-time evidence from stop contract, challenge evidence,
  requirement/truth reports, invariant results, and bounded context
- `H_t`: hard-gate facts only; must not contain diagnostics or witness detail
- `D_t`: canonical unresolved deficits only; must not contain hard verdict facts
- `S_t`: current stop-attempt signature used for bounded memory update
- `M_t`: previous signature, previous deficits, unchanged-gap count
- `B_t`: hard verdict class derived from `H_t`
- `R_t`: progress/memory-update label
- `A_t`: bounded control action
- `C_t`: claim-bearing semantic surface exported by the kernel
- `O_t`: output/witness/rendering layer

This is the key philosophy theorem target:

- humane support belongs in `Omega`
- adapter materialization belongs in `Omega`
- semantic truth belongs in `C`
- kernel-owned state belongs in `K`

## 7. Field Partition

The active field partition is now defined in
`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`.

The important live split is:

- raw reports/results -> `E`
- hard contract/challenge/requirement/invariant/stuck facts -> `H`
- canonical gap signatures -> `D`
- current stop-attempt signature -> `S`
- persisted previous signature/deficit/counter -> `M`
- progress classification -> `R`
- stop-stage and revert posture -> `A`
- verdict and public semantic claims -> `C`
- diagnostics/warnings/repair targets/adapters -> `W` / `Omega`

## 8. Current Theorem Status On The Stabilized Boundary

The current bounded/local theorem status is:

1. hard-fact sufficiency / verdict law: landed as bounded/local support for the
   explicit `nu(H_t)` helper and current embodied producer set
2. deficit soundness / canonicality: landed as bounded/local support for the
   current typed `alpha_c(E_t)` producer family
3. memory sufficiency / bounded control law: landed as bounded/local support
   for the current embodied `rho/pi` branch family
4. projection conservativity: landed as bounded/local support for the shared
   stop-projection family over `CanonicalClaims + ControlAction +
   StopPathTransition + WitnessBundle`
5. adapter preservation: landed for the current theorem-backed set, namely
   Gemini native, OpenAI assisted, and Claude native, with native OpenAI
   explicitly outside that closed set on current evidence

These are stated formally in
`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`.

## 9. Worked Interpretation Of The Philosophy

The humane/enforcement blend becomes mathematically clean only if:

- verdicts are fixed by `H_t`
- unresolved obligations are fixed by `D_t`
- bounded control is fixed by `H_t`, `D_t`, `M_t`, and `R_t`
- canonical claims are fixed by `Sigma`
- every humane or adapter-facing explanation is then only witness-bearing
  rendering from `Omega(C_t, E_t)`

If the rendered output can add semantic content not already determined by
`C_t`, the philosophy is not yet generated by the equations.

The live code is closer to this than it was:

- post-run `session_status` is now boundary-derived rather than transported
- post-run `objective_gap_state` and
  `objective_gap_unchanged_attempts` are now boundary-derived rather than
  transported
- the returned transition now carries explicit progress/memory-update residue
  rather than forcing payload and metadata builders to re-derive that relation
- the returned boundary now stores bounded control posture on explicit
  `kernel.action`, while the returned claim carrier now stores explicit
  `CanonicalClaims` rather than a smaller verdict/control core
- the returned claim carrier no longer duplicates transition residue;
  `objective_gap_state` / `objective_gap_unchanged_attempts` stay in
  `kernel.transition`, and outward `objective_gap_reason` is projected from that
  explicit transition rather than stored as a second claim copy
- outward `stop_stage`, `feedback_mode`, `terminate_session`, `proceed`, and
  `enforcement_pass` are now projected from explicit returned claims, action,
  and transition state rather than stored as separate returned claim fields
- requirement/truth witness now preserves explicit typed `gap_entries` only on
  the post-run witness carriers rather than duplicating them inside nested
  report mappings, while the outward response surface serializes those entries
  only at the projection edge for compatibility
- the main outward claim-bearing stop fields are now projected through one
  shared helper over returned `kernel.claims`, `kernel.action`, and
  `kernel.transition`, giving an explicit bounded
  implementation-backed projection-conservativity surface
- focused runtime tests now also prove that materially different surviving
  challenge, requirement, truth, and invariant witness surfaces leave that
  outward claim-bearing stop surface unchanged when the returned kernel claims
  plus action and transition match
- focused runtime tests now also prove that omitting returned
  `requirement_audit` / `truth_claims` carriers leaves that same outward
  claim-bearing stop surface unchanged when the returned kernel claims, action,
  and transition match
- post-transition verdict/claim derivation now shares one explicit helper over
  returned hard facts plus transition, and focused tests prove altered
  evidence/deficit bundles do not change canonical claims when those explicit
  kernel inputs stay fixed
- challenge deficit canonicality is now tighter: report-present challenge
  surfaces can no longer erase canonical challenge deficits merely by omitting
  typed `gap_entries` while still declaring missing, unverified, or
  uncheckable categories
- requirement/truth deficit canonicality is now tighter: requirement deficits
  are owned by explicit typed `RequirementAuditEvaluation.gap_entries`, and
  truth deficits are now also owned only by explicit typed
  `TruthClaimsEvaluation.gap_entries` rather than by report fallback
- requirement/truth compatibility is now tighter too: internal report mappings
  no longer carry typed `gap_entries`, and outward
  `requirement_audit_report["gap_entries"]` /
  `truth_claims_report["gap_entries"]` are projected only from explicit typed
  post-run witness fields
- contract/invariant deficit canonicality is now tighter as a bounded proof
  surface: contract deficits are fixed only by typed structured-stop facts, and
  invariant deficits are fixed only by typed invariant result statuses rather
  than warnings/diagnostics prose
- the live non-`completed`, non-`stuck` verdict producers now have direct
  canonical deficit support, so the runtime no longer needs a synthetic
  `unknown_stop_failure` fallback after `alpha_c(E)`
- the current `failed_requirements` family is now tighter as a bounded
  completeness proof surface: requirement-audit gap, requirement-audit
  missing when required, and truth-claims gap each induce direct canonical
  deficits without post-`alpha_c(E)` repair
- the strict `missing_challenge_coverage` family is now tighter as a bounded
  completeness proof surface: missing challenge coverage and the current
  invalid-shape sibling case each induce direct canonical challenge deficits
  without post-`alpha_c(E)` repair
- returned challenge witness no longer keeps canonical challenge `gap_entries`
  as a post-run witness primitive; outward `challenge_report.gap_entries`
  compatibility is now serialized only from canonical challenge deficits at the
  response edge
- returned challenge witness no longer keeps derived summary fields
  (`missing_categories`, `unverified_categories`, `uncheckable_categories`,
  `ok`) as post-run witness primitives; those now stay outward-only
  compatibility projections from surviving challenge results plus explicit hard
  facts
- returned requirement/truth witness no longer keeps the broader post-run
  `RequirementAuditEvaluation` / `TruthClaimsEvaluation` object scaffolding,
  and returned invariant witness no longer keeps the broader post-run
  `InvariantReport` compatibility scaffold; only the surviving
  report/warning/result witness surface remains in the returned witness
  boundary
- returned requirement/truth witness no longer crosses as empty shells when
  no surviving witness/report surface exists; outward
  `requirement_audit_report` / `truth_claims_report` compatibility now stays
  `None` at the projection edge instead of crossing as a no-op carrier
- when no challenge, invariant, requirement, or truth witness carrier survives,
  `StopPathOutcome.witness` is now omitted entirely instead of crossing as an
  empty top-level boundary envelope
- bounded `rho / pi` proof support is now tighter: when prior gap memory and
  the current gap state match, changing only the prior stop-attempt signature
  changes outward loop diagnostics but does not change transition residue or
  bounded control posture
- that bounded `rho / pi` support now explicitly covers reduced and reset
  memory-update branches as well, not only the identical-gap escalation branch
- that bounded `rho / pi` support now also explicitly covers the `expanded`
  and `substituted` memory-update branches, so the currently embodied
  non-identical non-terminal transition branches share the same bounded
  determinacy proof surface
- the current embodied control law is now also explicit over declared policy
  inputs, hard facts, and bounded stage flags across the current verdict family
  table rather than being justified only indirectly from branch-local seams
- the Gemini `AfterAgent` bridge now has a first bounded adapter-preservation
  theorem surface: when the bridge-local retry context and Gemini-relevant
  stop/control fields are fixed, changing only warnings, repair targets,
  requirement/truth report detail, or stuck narrative detail does not change
  whether Gemini emits pass, deny, or `continue = false`; only reason and
  advisory wording may move
- the OpenAI assisted bridge now also has a bounded adapter-preservation
  theorem surface: when the assisted first-stop correction subset or final
  assisted terminal subset is fixed, changing only warnings, repair targets,
  objective-gap prose, diagnostic detail, or stuck narrative detail does not
  change whether the bridge triggers one bounded correction pass or which
  assisted terminal state it emits; only prompt/warning/detail wording may move
- the Claude native `Stop` bridge now also has a bounded adapter-preservation
  theorem surface: when the Claude-native stop/control surface is fixed,
  changing only witness-bearing warnings, repair-target detail, or
  witness/report prose does not change whether Claude emits empty output,
  blocked completion, or terminal `continue=false`; only reason and phrasing
  detail may move
- those three local adapter theorems now support one shared adapter control core
  at accepted completion, truthful stuck, terminal halt, and nonterminal
  correction pressure with the kernel-owned `repair` / `reorient` distinction
  preserved inside that nonterminal core
- Gemini `pass / deny / stop` and OpenAI assisted
  `correction_triggered / turn_attempt_count / assisted_terminal_state` then
  read as runtime-specific residue over that shared core rather than as a
  second kernel truth layer
- OpenAI assisted `bounded_incomplete` is the clearest example of that residue:
  it names shared nonterminal correction pressure after the assisted runtime's
  one bounded correction pass has already been spent
- native OpenAI is not currently part of that closed theorem-backed set; on the
  current evidence base it remains explicitly outside the set rather than being
  silently treated as closed

But the returned stop object is still not yet the final explicit kernel object,
and that remaining compression pressure now sits outside the current
completion-guide finish line.

## 10. What Still Keeps This From Being A Finished Math Paper

This draft is now structurally honest, but it is still missing:

- universal theorems beyond the currently landed bounded/local proof surfaces
  for the embodied producer, transition/control, projection, and adapter
  families
- a theorem-backed native OpenAI closure story on new evidence, rather than the
  current explicit de-scope decision
- a smaller live returned stop object that more visibly matches `K_t` plus
  witness projection and `Omega`
- a finished paper presentation rather than an implementation-synchronized draft

So this is now a good mathematical scaffold and a good kernel-completion
scaffold. It is not yet the final paper.
