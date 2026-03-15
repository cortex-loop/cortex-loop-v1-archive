# Kernel Implementation Dossier

Status: critique-support packet for the live stabilized kernel snapshot on
`codex/kernel-math-method-hardening` after Phase 8 closeout, the
host-invariant consistency follow-up, and the now-closed final-polish program

Documentation packaging note:

- the kernel source snapshot in this dossier matches the live stabilized
  boundary and the current scoped support-layer state on
  `codex/kernel-math-method-hardening`
- the hardening ledger remains the audit-grade per-slice provenance surface
- the later final-polish program reduced the outward stop surface further and
  then closed with an explicit stop judgment that no additional implementation
  seam is currently justified on repo truth

This document is for external critique.
It is not new governing authority.

Active authority remains:

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NOTE.md`

Landed prior follow-on provenance:

- `docs/KERNEL_COMPLETION_MASTER_GUIDE.md`
- `docs/POST_GUIDE_S_TIER_ELEGANCE_PROGRAM.md`
- `docs/S_TIER_FINAL_POLISH_PROGRAM.md`

This dossier exists to let another agent critique the kernel as it currently is,
without having to reconstruct the live boundary from many scattered files.

## Quick Navigation For Models

If you are another model reading under token pressure, use this routing first.

- Need the shortest current-state read:
  read Sections 1, 4, 8.5, 13, and 15.
- Need the code-to-math mapping:
  read Sections 4, 5, 6, and 6.5, then cross-read
  `docs/KERNEL_MATH_STATUS_DOSSIER.md`, especially Sections 2, 5, and 7.
- Need only remaining critique/future-work pressure:
  read Sections 9, 12, 13, 13.5, and 14.
- Need exact live code:
  skip to Section 16 and use the appendix map below instead of scanning.

Appendix file map for Section 16:

- `cortex/core.py`
- `cortex/stop_runtime.py`
- `cortex/stop_policy.py`
- `cortex/stop_signals.py`
- `cortex/requirements.py`
- `cortex/invariants.py`
- `cortex/objective_gap_entries.py`
- `cortex/executive.py`
- `cortex/graveyard.py`
- `cortex/retry.py`

The appendix is intentionally last. Do not read it first unless you need exact
implementation text.

## 0. How To Use This Dossier

Use this document in this order:

1. Read Sections 1-15 first. They explain the current kernel boundary,
   terminology, ownership, and remaining critique/future-work pressure.
2. Treat Section 16 as the exact live source appendix for the scoped kernel
   files.
3. Pair this document with `docs/KERNEL_MATH_STATUS_DOSSIER.md`. This file says
   what the kernel is in code; the math dossier says how far that code has been
   integrated into the formal program, which theorem surfaces are currently
   active, how those theorems are embodied in code, and where adapter
   interaction is already constrained by the theorem stack.
4. Do not treat this dossier as authority. If you think it disagrees with active
   authority, the authority docs win and the disagreement itself is critique
   material.

Section map:

- 1-3: mission, scope, runtime flow
- 4-8: returned boundary, live data model, semantics, and ownership
- 9-11: policy entry, executive layer, and adapter downstreamness
- 12-15: strengths, remaining critique/future-work pressure, critique
  questions, and summary
- 16: full source snapshot

## 1. Product Mission

Cortex is one humane executive-layer product with a hard completion-boundary
kernel. The kernel is not a planner, not a reward model, and not a generic
workflow manager. Its job is to decide, truthfully and with bounded control,
whether an attempted completion should be accepted, repaired, reoriented,
halted, or declared stuck.

The governing repo-level strategy guard is:

- keep humane executive support and shipped adapters downstream of the same
  kernel-owned truth (`AGENTS.md:64-73`)
- prefer slices that make hard facts, deficits, bounded memory, control, and
  projections more explicit (`AGENTS.md:68-73`)
- reopen remaining major areas at each clean boundary instead of continuing by
  momentum (`AGENTS.md:64`)

## 2. What "The Kernel" Means In Code

At the current live boundary, "the kernel" is not one file. It is a bounded set
of cooperating modules centered on the returned stop boundary.

Core runtime and semantics:

- `cortex/core.py`
- `cortex/stop_runtime.py`
- `cortex/stop_policy.py`
- `cortex/stop_signals.py`
- `cortex/requirements.py`
- `cortex/invariants.py`
- `cortex/objective_gap_entries.py`

`cortex/invariants.py` is included because invariant evaluation is part of the
live stop path, and host-mode invariant execution now has a shared resolution
rule across preflight and execution surfaces.

Explicitly downstream support layers that this dossier still includes for
product-boundary context:

- `cortex/executive.py`
- `cortex/graveyard.py`
- `cortex/retry.py`

Adapter-facing realization layers that remain downstream of kernel truth:

- `cortex_ops_cli/gemini_hooks.py`
- `cortex_ops_cli/openai_app_server_bridge.py`

The active guide and status surfaces now treat the returned stop boundary in
`cortex/stop_runtime.py` as stabilized enough for theorem and ownership closure
through the kernel-completion finish line, and the later final-polish program
is now also landed and closed. Any remaining pressure is critique/future-work
pressure around final-minimal compression or broader downstream redesign, not
active carrier discovery or packet-level contradiction
(`docs/KERNEL_COMPLETION_MASTER_GUIDE.md:20-30`,
`docs/KERNEL_MATH_STATUS_DOSSIER.md:200-244`,
`docs/KERNEL_MATH_STATUS_DOSSIER.md:724-842`).

Kernel scope for this dossier:

- included: the stop kernel plus the explicitly downstream support layers that
  contextualize product behavior around kernel-owned truth
- excluded: adapter realization source snapshots

That exclusion is intentional. The companion adapter packet lives in
`docs/ADAPTER_IMPLEMENTATION_DOSSIER.md`; this kernel dossier still excludes
adapter source snapshots so the kernel packet stays legible.

## 3. End-To-End Runtime Flow

The full hook vocabulary is:

1. `SessionStart`
2. `PreToolUse`
3. `PostToolUse`
4. `Stop`

`cortex/core.py` is the orchestration shell around those hooks.

Current runtime truth:

- Gemini/OpenAI-assisted flows normally emit the full hook sequence
- Claude native can still omit `SessionStart` on the shipped surface
- that Claude caveat does not change the stop-boundary semantics or the
  returned kernel object; it only changes which upstream support hooks fire

### 3.1 SessionStart

`CortexKernel.on_session_start(...)` in `cortex/core.py:120-224` does not issue
stop verdicts. It prepares humane support around the stop kernel:

- loads genome/config and store state
- records session metadata and git snapshot
- computes foundation warnings
- looks up graveyard matches
- injects identity / Part A / learned executive material when enabled
- builds completion preview and evidence expectation

This is executive-layer support, not claim-core stop truth.

On Claude native, this hook may be absent on the shipped surface. When that
happens, Cortex still remains stop-safe because the bounded completion kernel is
owned by `Stop`, not by `SessionStart`.

### 3.2 PreToolUse / PostToolUse

`CortexKernel.on_pre_tool_use(...)` in `cortex/core.py:225-278` applies tool
blocklist and foundation warnings.

`CortexKernel.on_post_tool_use(...)` in `cortex/core.py:280-362` records tool
events, graveyard similarity warnings, and bounded retry verdicts.

Again, these are bounded support/control surfaces around the stop kernel rather
than the stop kernel itself.

### 3.3 Stop

`CortexKernel.on_stop(...)` in `cortex/core.py:364-473` is the main kernel entry
point. It:

- normalizes the stop contract
- records the stop event
- calls `StopPathRunner.run(...)`
- closes the session with kernel-derived metadata
- returns kernel-derived warnings and response payload

This is where the repo's current live kernel boundary is assembled and then
projected outward.

## 4. The Live Returned Boundary

The current returned stop object is defined in `cortex/stop_runtime.py:73-131`
and assembled in `StopPathRunner.run(...)` (`cortex/stop_runtime.py:168-392`).

It is:

- `StopPathOutcome(kernel, witness)`

Where:

- `kernel` is `StopPathKernelBoundary(state, transition, action, claims)`
- `state` is `StopPathKernelState(hard_facts, objective_gap_signature, memory)`
- `transition` is `StopPathTransition(objective_gap_state, next_memory)`
- `action` is `ControlAction(recommend_revert, stop_stage)`
- `claims` is `CanonicalClaims(session_status, contract_gap_kind, challenge_ok, challenge_coverage_missing, invariant_ok, requirements_gate_gap, requirement_audit_missing, stuck_declared, objective_gap_signature)`
- `witness` is optional `WitnessBundle(challenge_report, invariant_report, requirement_audit, truth_claims)`

The current kernel carrier is therefore already split into:

- `kernel.state`
- `kernel.transition`
- `kernel.action`
- `kernel.claims`

And the current witness carrier is separate and optional. Current
`stop_attempt_signature` compatibility now survives through
`kernel.transition.next_memory.previous_stop_signature` rather than a separate
returned kernel slot.

This boundary is explicit and stabilized through the current guide finish line.
The packet-level unification debt is now closed too: the implementation
dossier, math status dossier, formal spec, and paper all tell that same
stabilized-boundary story. The later final-polish program is also closed, so
remaining pressure is critique/future-work pressure around final-minimal
compression and broader downstream redesign questions, not open completion or
active follow-on debt.

## 5. Current Kernel Data Model

### 5.1 `StopPathKernelState`

Defined in `cortex/stop_runtime.py:79-80`.

Current fields:

- `hard_facts: StopPathHardFacts`
- `objective_gap_signature: dict[str, list[ObjectiveGapEntry]]`
- `memory: MemoryState`

Interpretation:

- `hard_facts` is the explicit returned hard-gate carrier
- `objective_gap_signature` is the explicit returned canonical deficit carrier
- `memory` is the explicit returned current-memory carrier

### 5.2 Surviving Current Stop-Attempt Signature

Interpretation:

- current `S_t` no longer survives as a separate returned kernel carrier
- current stop signature now survives through
  `kernel.transition.next_memory.previous_stop_signature`
- loop diagnostics and requirement-audit note warnings project from that
  surviving next-memory field

### 5.3 `StopPathTransition`

Defined in `cortex/stop_runtime.py:90-91`.

Current fields:

- `objective_gap_state`
- `next_memory`

Interpretation:

- explicit returned `R_t`
- explicit returned `M_{t+1}` carrier via `next_memory`

### 5.4 `ControlAction`

Defined in `cortex/stop_policy.py:32-35`.

Current fields:

- `recommend_revert`
- `stop_stage`

Interpretation:

- explicit returned `A_t` carrier
- bounded revert posture and bounded stop stage now cross the kernel boundary on
  `kernel.action`, not through `claims` or transition-only ghost logic

### 5.5 `CanonicalClaims`

Defined in `cortex/stop_runtime.py:95-99`.

Current fields:

- `session_status`
- `contract_gap_kind`
- `challenge_ok`
- `challenge_coverage_missing`
- `invariant_ok`
- `requirements_gate_gap`
- `requirement_audit_missing`
- `stuck_declared`
- `objective_gap_signature`

Interpretation:

- this is the explicit returned `C_t` carrier chosen in `C-S-85`
- response payload builders, session-close metadata, and bridge-facing stop
  persistence now read claim-bearing public hard-fact and deficit fields from
  this carrier instead of raw kernel state
- bounded control posture does not live here; it is owned by `kernel.action`

### 5.6 `WitnessBundle`

Defined in `cortex/stop_runtime.py:84-86`.

Current optional carriers:

- `challenge_report`
- `invariant_report`
- `requirement_audit`
- `truth_claims`

Important current truth:

- challenge witness transport keeps only `results` and `diagnostics`
- invariant witness transport keeps `results` plus the no-results diagnostics
  fallback
- requirement/truth witness transport keep `report` plus typed `gap_entries`
- `StopPathOutcome.witness` is absent when all four carriers are absent
  (`cortex/stop_runtime.py:842-854`)

So the empty top-level witness bundle is already gone, and the surviving witness
carrier is already reduced to witness-bearing fields.

## 6. How The Stop Kernel Is Computed

Inside `StopPathRunner.run(...)` in `cortex/stop_runtime.py:168-392`, the live
kernel path is:

1. Resolve challenge coverage evidence and witness context.
2. Evaluate requirement-audit and truth-claims payloads.
3. Run invariants when configured.
4. Build the current stop signature `sigma_c(E_t)`.
5. Load explicit current `MemoryState` from session metadata.
6. Build canonical objective-gap state `alpha_c(E_t)`.
7. Build boundary hard facts `eta_c(E_t)` and compute the hard-fact verdict
   surface `nu(H_t)`.
8. Build explicit transition residue and next memory via
   `_build_stop_path_transition(...)`.
9. Compute bounded control posture and final verdict from explicit boundary
   verdict plus transition residue.
10. Build returned `CanonicalClaims = C_t`.
11. Build the optional returned `WitnessBundle`.

This means the live kernel is not merely the outward response payload. Warnings,
payload builders, session-close metadata, and bridge-facing stop persistence are
projected from this returned `kernel + witness` boundary.

## 6.5 Kernel-To-Math Integration Matrix

This is the shortest bridge between the live code and the formal program.

- `eta_c(E_t) -> H_t`
  - live embodiment: explicit hard-fact extraction inside `StopPathRunner.run(...)`
    and `StopPathHardFacts`
  - main surfaces: `cortex/stop_runtime.py:307-329`, `cortex/stop_policy.py:6-23`
  - status: explicit and materially integrated
- `alpha_c(E_t) -> D_t`
  - live embodiment: typed objective-gap entries and normalized objective-gap
    signature
  - main surfaces: `cortex/objective_gap_entries.py`, `cortex/stop_signals.py:57-89`,
    `cortex/stop_runtime.py:296-306`
  - status: explicit and locally theorem-backed on the embodied producer set
- `sigma_c(E_t) -> S_t`
  - live embodiment: current stop-attempt signature survives on
    `kernel.transition.next_memory.previous_stop_signature`
  - main surfaces: `cortex/stop_signals.py:15-54`, `cortex/stop_runtime.py:289-295`,
    `cortex/stop_runtime.py:336-343`, `cortex/stop_runtime.py:802-819`
  - status: explicit and materially integrated
- `nu(H_t) -> B_t`
  - live embodiment: hard-fact-only `compute_stop_boundary_verdict(...)`
  - main surfaces: `cortex/stop_policy.py:78-94`, `cortex/stop_runtime.py:320-329`
  - status: explicit and locally theorem-backed on the stabilized boundary
- `rho(H_t, D_t, S_t, M_t) -> (R_t, M_{t+1})`
  - live embodiment: objective-gap relation, gap-state classification, and
    `_build_stop_path_transition(...)`
  - main surfaces: `cortex/stop_signals.py:92-146`, `cortex/stop_runtime.py:337-343`,
    `cortex/stop_runtime.py:802-820`
  - status: explicit and locally theorem-backed on the stabilized boundary
- `pi(c, H_t, D_t, M_t, R_t) -> A_t`
  - live embodiment: bounded control logic in `compute_stop_control_posture(...)`
    and `final_verdict_from_boundary(...)`
  - main surfaces: `cortex/stop_policy.py:97-136`, `cortex/stop_runtime.py:733-771`
  - status: explicit, returned through `kernel.action`, and locally theorem-backed
- `Sigma(H_t, D_t, M_t, R_t, A_t) -> C_t`
  - live embodiment: `CanonicalClaims`, `_build_stop_path_claims(...)`, and the
    shared claim projection helper
  - main surfaces: `cortex/stop_runtime.py:95-99`, `cortex/stop_runtime.py:823-840`,
    `cortex/stop_runtime.py:758-782`
  - status: explicit and adopted by claim-bearing projection surfaces
- `Omega(C_t, E_t) -> O_t`
  - live embodiment: `response_warnings(...)`, `response_payload(...)`,
    `close_session_metadata(...)`, report serializers, and witness-aware repair
    targeting
  - main surfaces: `cortex/stop_runtime.py:387-644`, `cortex/requirements.py`,
    `cortex/core.py:364-463`
  - status: explicit and locally conservative on the current shared projection family

Landed theorem/support status on this stabilized boundary:

- Gap 1 is re-closed locally for hard-fact sufficiency / verdict law.
- Gap 2 is re-closed locally for deficit soundness and memory/control
  sufficiency.
- Gap 3 is re-closed locally for shared projection conservativity over the
  reduced outward stop surface.
- Gap 4 is landed for the current theorem-backed adapter set.
- heuristic support is now explicitly classified downstream rather than being an
  open kernel-ownership question.

The most important remaining critique pressure is no longer carrier ownership,
packet alignment, or any still-active follow-on seam. It is that the
stabilized returned boundary is still not the final-minimal object, even
though the completion-guide and final-polish finish lines are now satisfied.

## 7. The Main Semantic Modules

### 7.1 Hard Facts And Verdict Law

`cortex/stop_policy.py` defines:

- `StopPathHardFacts`
- `StopBoundaryVerdict`
- `ControlAction`
- `StopVerdict`
- `compute_stop_boundary_verdict(...)`
- `compute_stop_control_posture(...)`
- `compute_stop_outcome(...)` as the compatibility wrapper

What it currently does:

- computes an explicit hard-fact-only boundary verdict (`session_status`) first
- computes bounded control posture (`recommend_revert`, `stop_stage`) second
- preserves `compute_stop_outcome(...)` as a compatibility wrapper over that
  split

Important current truth:

- `compute_stop_boundary_verdict(...)` now consumes only explicit
  `StopPathHardFacts`
- bounded gate-policy/config still matters, but it enters upstream through
  `_boundary_hard_facts(...)` and downstream through
  `compute_stop_control_posture(...)`, not by making `nu(H_t)` itself depend on
  raw policy arguments
- `recommend_revert` and `stop_stage` now cross the returned boundary explicitly
  inside `ControlAction` rather than being rederived from `transition`

### 7.2 Deficit State And Change Relation

`cortex/objective_gap_entries.py` defines the typed deficit atom:

- `ObjectiveGapEntry(namespace, gap_kind, detail=None)`

`cortex/stop_signals.py` defines:

- `build_objective_gap_signature(...)` in `cortex/stop_signals.py:57-89`
- `objective_gap_relation(...)` in `cortex/stop_signals.py:92-111`
- `classify_objective_gap_state(...)` in `cortex/stop_signals.py:114-146`
- `objective_gap_reason_for_state(...)` in `cortex/stop_signals.py:149-172`

This is the live embodiment of:

- canonical deficits
- change relation over deficits
- bounded identical-gap escalation

### 7.3 Invariant Evaluation And Host Execution

`cortex/invariants.py` defines:

- `InvariantCaseResult`
- `InvariantReport`
- `HostPytestResolution`
- `resolve_host_pytest(...)`
- `InvariantRunner`

Important current truth:

- invariant case results and diagnostics remain witness/output support rather
  than a second canonical claim carrier
- the host-mode invariant path now uses one shared pytest-resolution rule
  across `cortex check` preflight and actual host invariant execution
- that shared resolution logic is an operational support truth, not a kernel
  ontology change

### 7.4 Requirement And Truth Evaluation

`cortex/requirements.py` defines:

- `RequirementAuditEvaluation(..., gap_entries)`
- `TruthClaimsEvaluation(..., gap_entries)`
- requirement/truth evaluation functions
- outward serializers

Important current truth after recent slices:

- canonical requirement deficits are explicit-field owned
- canonical truth deficits are explicit-field owned
- nested internal report mappings no longer carry typed `gap_entries`
- outward `requirement_audit_report["gap_entries"]` and
  `truth_claims_report["gap_entries"]` are now compatibility serialization at
  the response edge

### 7.5 Projection Layer

The central projection helper is `_project_stop_claim_surface(...)` in
`cortex/stop_runtime.py:758-782`.

It derives outward control/claim fields from returned `claims`, returned
`action`, and returned `transition`.

That helper currently derives:

- `session_status`
- `feedback_mode`
- `terminate_session`
- `stop_stage`
- `objective_gap_state`
- `objective_gap_reason`
- `recommend_revert`
- `proceed`

This is one of the most important current kernel facts:

- the live outward stop/control surface is already a projection over explicit
  `CanonicalClaims + ControlAction + TransitionResult` rather than a second
  parallel claim carrier

## 8. What Is Claim-Core, What Is Evidence, What Is Projection

At the current boundary, the cleanest live reading is:

Claim-core transport:

- the entire returned `kernel.claims` carrier

Control transport:

- `kernel.action.recommend_revert`
- `kernel.action.stop_stage`

Transition residue / bounded dynamics support:

- `kernel.transition.next_memory.previous_stop_signature`
- `kernel.transition.objective_gap_state`
- `kernel.transition.next_memory`

Hard facts and deficits:

- `kernel.state.hard_facts`
- `kernel.state.objective_gap_signature`
- `kernel.state.memory`

Witness transport:

- the optional carriers inside `outcome.witness`

Projection-only outward compatibility/control fields:

- `feedback_mode`
- `terminate_session`
- `proceed`
- outward requirement/truth string `gap_entries`

Current landed blocker-clearing judgment on the live producer/consumer set:

1. outward `objective_gap_unchanged_attempts` is now removed from the response
   edge
2. outward `enforcement_pass` is now removed from `response_payload(...)`,
   `close_session_metadata(...)`, and OpenAI-assisted bridge output
3. outward `challenge_report["config_warnings"]` is now removed from the public
   stop surface
4. top-level `warnings` still carry the same challenge-config explanatory text
5. `active_categories` and `custom_paths` are now later challenge-report
   reductions, not the next cut
6. metadata challenge summary aliases are now blocker-scoped for the current
   non-executive metadata surface:
   `challenge_unverified_categories` / `challenge_uncheckable_categories`
7. derived `ok` and `missing_categories` remain blocker-scoped because they are
   still behaviorally or persistently load-bearing on the current theorem-
   backed runtime / executive set
8. `StopPathOutcome(kernel, witness)` remains the smallest honest embodied
   top-level boundary for now
9. the current `kernel.action` / `kernel.claims` / `kernel.transition` split
   remains the smallest honest returned `A_t/C_t/R_t` boundary for now
10. metadata `challenge_unverified_categories` /
    `challenge_uncheckable_categories` remain blocker-scoped because they still
    carry structured non-executive persistence truth with no exact same-surface
    replacement
11. no further response-edge implementation seam is honestly justified on
    current repo truth

That ordering is now recorded in
`docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_1.md` and
`docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_4.md`; the exact challenge-report
winner is recorded in `docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_6.md`. The
reduced-surface theorem re-close is already landed as `FP-3`, `FP-5` proved
the completed-session alias can disappear without changing the theorem-backed
quotient, `FP-7` proved the first challenge-report context deletion is also
honest, and `FP-8` now makes the top-level answer explicit: no stronger exact
boundary reduction is justified today because the remaining pressure is
downstream on blocker-scoped metadata summaries and still load-bearing
response-edge control/report fields. `proceed`, `feedback_mode`,
`terminate_session`, `stop_stage`, `objective_gap_reason`, and outward
requirement/truth `gap_entries` remain too load-bearing to be early
final-polish targets, and the blocker-clearing comparison now closes the
program honestly: the current top-level boundary should not be pushed smaller
by momentum, and the remaining survivors are justified for now. No currently
active follow-on program remains on current repo truth.

This is exactly why the stabilized boundary now reads cleanly:

- claim-bearing public fields come from `kernel.claims`
- bounded control posture comes from `kernel.action`
- unchanged-gap memory travels at boundary level only through
  `kernel.transition.next_memory`
- witness-bearing report context remains on `outcome.witness`

## 8.5 What Is Fully Integrated, Partly Integrated, Or Still External

Fully or strongly integrated at the current bounded boundary:

- hard facts
- typed deficits
- stop signature
- explicit current memory and next memory
- explicit transition residue carrier
- explicit returned control carrier
- explicit returned canonical claims carrier
- explicit returned witness bundle
- shared host invariant resolution across preflight and execution on the
  current supported host path
- landed Gap 1-4 support on the current theorem-backed set
- explicit downstream classification for retry, graveyard, and executive support

Partly integrated:

- the final minimal returned kernel object
- broader downstream redesign questions around still-justified public/report/
  persistence survivors
- support-layer operational validation still lives on embodied host/runtime
  resolution rules rather than on a mathematically minimal package-independent
  abstraction

Explicitly scoped as residue rather than active first-order debt:

- outward requirement/truth string `gap_entries` compatibility wire

Still outside this dossier and better handled by a separate packet:

- full adapter realization source and host-specific bridge logic
- full test corpus source

## 9. Where Policy Enters

The live kernel is not policy-free.

The key policy-dependent seams are now:

- `_boundary_hard_facts(...)` in `cortex/stop_policy.py:163-188`, which projects
  strict challenge/requirement gate settings into explicit returned hard facts
  before `nu(H_t)` runs
- `compute_stop_control_posture(...)` in `cortex/stop_policy.py:97-136`, which
  computes bounded `A_t` from boundary verdict, explicit hard facts, and
  transition-conditioned reconsider/terminate inputs

Given:

- `mode`
- challenge/requirement gate settings
- explicit hard facts
- explicit transition residue

these surfaces determine bounded control posture, not a second hidden claim core.

Current late-phase reality:

- `nu(H_t)` itself is now hard-fact-only on the returned hard-fact carrier
- `pi(c, H_t, D_t, M_t, R_t)` is explicit and returned through `kernel.action`
- current debt is no longer around explicit `C_t` or witness ownership; it is
  around final-minimal compression and broader downstream redesign questions
  outside the current completion-guide finish line

## 10. Humane Executive Layer And Why It Is Not A Second Kernel

The kernel is embedded in a humane product. That support currently includes:

- startup completion preview and evidence expectation (`cortex/core.py:199-225`)
- learned executive memory (`cortex/executive.py:162-234`, `cortex/executive.py:250-297`)
- graveyard similarity support (`cortex/graveyard.py:66-149`)
- bounded retry verdicts (`cortex/retry.py:35-243`)

These are real product surfaces, but they should remain downstream of kernel
truth.

The current repository's own strategy says humane support should become
projection from canonical kernel state rather than a second semantic layer
(`AGENTS.md:65-73`, `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md:40-47`).

## 11. Adapters And Why They Are Downstream

The shipped adapters matter because product truth includes them, but they are
not supposed to own kernel meaning.

The active formal/status surface now says:

- Gap 4 is landed for the current theorem-backed set
- bounded local preservation theorems exist for Gemini native, OpenAI assisted,
  and Claude native
- native OpenAI is explicitly outside the current closed theorem-backed set on
  the current evidence base

So the current implementation dossier should be read this way:

- kernel truth is computed in the stop path
- executive support and adapters realize that truth with bounded host-specific
  shaping
- if a bridge adds meaning the kernel does not own, that is drift, not product
  philosophy

## 12. Current Strengths

The live kernel is materially stronger than it used to be.

Most important current strengths:

- explicit returned split between kernel boundary and optional witness bundle
- explicit hard-fact carrier
- explicit typed canonical deficit transport
- explicit stop signature plus current/next memory carriers
- explicit returned control carrier
- explicit returned canonical claims carrier
- one shared outward claim projection helper
- shared host invariant resolution across preflight and execution for the
  current supported host path
- landed Gap 1-4 support on the current theorem-backed adapter set
- explicit downstream classification for retry, graveyard, and executive support
- many older evidence/report compatibility fields already pushed to projection
  or removed entirely

This means the kernel is now mathematically discussable without inventing a
fictional architecture.

## 13. Current Unresolved Design Debt

The most important remaining debt is not hidden.

It is:

- the returned stop object is still not the final explicit kernel object
- no whole top-level returned transport is yet honestly removable from the
  current boundary
- some downstream public/report/persistence survivors still remain, but they
  are now blocker-scoped and justified rather than cheap residue
- those remaining pressures now sit outside the current completion-guide finish
  line and outside any currently active follow-on program

In short: the repo is no longer confused about where the debt is. The
kernel-completion finish line is earned; the remaining pressure is critique and
future compression work, not packet disagreement.

## 13.5 What Another Agent Should Not Miss

If another agent only skims one thing in this dossier, it should be this:

- the kernel boundary itself is already explicit enough that critique should
  attack residual transport and final-minimal compression, not rediscover the
  carrier split
- the heuristic support layers are already explicitly downstream; do not reopen
  them by implication
- the most likely place to over-criticize incorrectly is the outward
  requirement/truth string wire, which the now-closed final-polish packet
  intentionally left as justified compatibility rather than a cheap next cut
- the most likely place to under-criticize incorrectly is the remaining
  final-minimal compression pressure around the remaining justified
  public/report/persistence survivors rather than the already-accepted
  top-level wrapper or the current `kernel.action` / `kernel.claims` /
  `kernel.transition` split

## 14. Questions For An External Critic

If another agent is critiquing this kernel, the most useful questions are:

1. Is the current returned boundary the smallest honest live kernel boundary, or
   did `S2` correctly remove the returned signature carrier while keeping the
   current top-level wrapper intact?
2. Does `S2` correctly leave the current returned `kernel.action`, returned
   `kernel.claims`, and returned `kernel.transition` split intact as the
   smallest honest `A_t` / `C_t` boundary?
3. Is the reduced outward stop surface now the strongest exact projection-
   conservativity statement the code honestly supports, or is one sharper
   bounded/local statement still visible?
4. Are the heuristic support layers still correctly downstream, or do any of
   them still carry kernel meaning they should not?
5. Is the current adapter-preservation story strong enough to treat bridges as
   realizations of kernel truth rather than as second semantic layers?
6. If the kernel were critiqued by a mathematically serious external reviewer,
   which surviving field or transport would still look least justified?

## 15. Bottom-Line Summary

The current live kernel is:

- explicit enough to analyze mathematically
- substantially cleaner than its older mixed-boundary form
- locally aligned with the current formal story
- not yet the final-minimal kernel object, although that remaining compression
  pressure is now outside the current completion-guide finish line and outside
  any currently active follow-on program

The cleanest one-line description is:

- Cortex currently has an explicit returned stop boundary with kernel state,
  transition residue, bounded control action, canonical claims, and an
  optional witness bundle; Gap 1-4 and heuristic downstreamness are closed on
  that stabilized boundary, the code/spec/tests/paper packet is now aligned on
  the current guide finish line, and the remaining pressure is final-minimal
  compression plus broader downstream redesign questions around still-justified
  survivors outside that finish line.

## 16. Full Source Snapshot

This appendix pastes the live kernel source directly into this dossier so an
external critic can inspect the implementation without switching files.

Scope of this appendix:

- included: the kernel files and kernel-adjacent support files named in Section 2
- excluded: adapter realization files, because they are downstream of kernel truth

The exclusion is intentional. If the next critique should cover the full product
realization boundary, the next document to add is an adapter dossier with:

- exact adapter/runtime bridge source
- exact runtime-profile scaffolding
- exact validation/evidence packet for each shipped runtime

### `cortex/core.py`

```python
from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from uuid import uuid4

from .adapters import EventAdapter, load_adapter
from .challenges import ChallengeEnforcer
from .core_helpers import (
    extract_required_requirement_ids,
    foundation_warnings_from_snapshot,
    session_foundation_snapshot,
    session_changed_files_since_baseline,
    session_git_snapshot,
    session_metadata,
    session_required_requirement_ids,
    session_witness_context,
)
from .executive import (
    get_base_executive_function,
    get_identity_preamble,
    get_learned_executive_function,
    record_stop_failure_event,
    run_decay,
)
from .foundation import FoundationAnalyzer
from .genome import CortexGenome, load_genome
from .graveyard import Graveyard, explainability_warnings
from .invariants import InvariantRunner
from .blocklist import DEFAULT_BLOCKED_TOOLS, evaluate_blocklist
from .retry import compute_retry_verdict
from .stop_contract import reconcile_required_requirement_ids, resolve_stop_contract
from .stop_runtime import StopPathRunner
from .stop_runtime import (
    _serialize_challenge_report,
    _serialize_invariant_report,
)
from .store import SQLiteStore
from .utils import _as_string_list


@dataclass(slots=True)
class KernelContext:
    root: Path
    genome_path: Path
    db_path: Path
    genome: CortexGenome
    store: SQLiteStore


class CortexKernel:
    """Hook-driven orchestration kernel for Cortex subsystems."""

    def __init__(
        self,
        root: str | Path | None = None,
        *,
        config_path: str | Path | None = None,
        db_path: str | Path | None = None,
        adapter_name: str | None = None,
        adapter: EventAdapter | None = None,
    ) -> None:
        if adapter_name is not None:
            raise ValueError(
                "adapter_name is no longer supported. Configure [runtime].adapter in cortex.toml."
            )
        repo_root = Path(root or os.getcwd()).resolve()
        genome_path = Path(config_path).resolve() if config_path else repo_root / "cortex.toml"
        store = SQLiteStore(Path(db_path).resolve() if db_path else repo_root / ".cortex" / "cortex.db")
        store.initialize()
        genome = load_genome(genome_path)
        self.ctx = KernelContext(
            root=repo_root,
            genome_path=genome_path,
            db_path=store.db_path,
            genome=genome,
            store=store,
        )
        self.foundation = FoundationAnalyzer(repo_root, genome.foundation)
        self.graveyard = Graveyard(store, genome.graveyard)
        self.challenges = ChallengeEnforcer(store, genome.challenges)
        self.invariants = InvariantRunner(
            repo_root,
            store,
            genome.invariants,
            genome.hooks,
            trust_profile=genome.project.trust_profile,
        )
        self.adapter = adapter or load_adapter(genome.runtime.adapter)
        self.stop_path = StopPathRunner(
            root=repo_root,
            store=store,
            genome=genome,
            challenges=self.challenges,
            invariants=self.invariants,
            graveyard=self.graveyard,
            session_metadata_loader=lambda active_store, active_session_id: session_metadata(
                active_store, active_session_id
            ),
            session_git_snapshotter=lambda active_root: session_git_snapshot(active_root),
            session_changed_files_since_baseline_fn=(
                lambda **kwargs: session_changed_files_since_baseline(**kwargs)
            ),
            session_required_requirement_ids_loader=(
                lambda active_store, active_session_id: session_required_requirement_ids(
                    active_store, active_session_id
                )
            ),
            session_witness_context_loader=(
                lambda active_store, active_session_id: session_witness_context(
                    active_store, active_session_id
                )
            ),
        )
        self._known_sessions: set[str] = set()

    def on_session_start(self, payload: Mapping[str, Any] | None = None) -> dict[str, Any]:
        payload = self.adapter.normalize("session_start", payload).payload
        session_id = self._session_id(payload)
        runtime_mode = str(payload.get("runtime_mode") or "").strip()
        part_a_full, _part_b = get_base_executive_function()
        executive_cfg = self.ctx.genome.executive
        part_a = part_a_full if executive_cfg.part_a_mode != "once_per_project" else ""
        identity_preamble = ""
        required_requirement_ids = extract_required_requirement_ids(payload)
        session_meta: dict[str, Any] = {"hook": "SessionStart"}
        session_counter = self.ctx.store.allocate_session_counter(session_id)
        session_meta["session_counter"] = session_counter
        if required_requirement_ids:
            session_meta["required_requirement_ids"] = required_requirement_ids
        session_meta["git_snapshot"] = session_git_snapshot(self.ctx.root)
        self._record_event(session_id, "SessionStart", payload)

        learned_patterns = ""
        if executive_cfg.enabled:
            if executive_cfg.inject_identity_preamble:
                identity_preamble = get_identity_preamble()
            pruned = run_decay(
                self.ctx.store,
                halflife_sessions=executive_cfg.halflife_sessions,
                threshold=executive_cfg.decay_threshold,
                min_hold_sessions=executive_cfg.min_hold_sessions,
            )
            session_meta["executive_decay_pruned"] = pruned
            learned_patterns = get_learned_executive_function(
                self.ctx.store,
                halflife_sessions=executive_cfg.halflife_sessions,
                inject_threshold=executive_cfg.inject_threshold,
                decay_threshold=executive_cfg.decay_threshold,
                max_entries=executive_cfg.max_entries,
                max_tokens=executive_cfg.max_tokens,
                min_hold_sessions=executive_cfg.min_hold_sessions,
            )

        foundation_report = self.foundation.analyze()
        session_meta["foundation"] = {
            "warnings": list(foundation_report.warnings),
            "findings": [finding.to_dict() for finding in foundation_report.findings],
        }
        self.ctx.store.upsert_session_start(
            session_id=session_id,
            status="running",
            genome_path=self.ctx.genome.source_path,
            metadata=session_meta,
        )
        self._known_sessions.add(session_id)
        task_summary = str(payload.get("task") or payload.get("objective") or "")
        target_files = _as_string_list(payload.get("target_files"))
        graveyard_matches = [m.to_dict() for m in self.graveyard.find_similar(task_summary, target_files)]
        repomap_summary = self._session_start_repomap(session_id=session_id, payload=payload)

        warnings = list(foundation_report.warnings)
        if self.ctx.genome.parse_error:
            warnings.append(f"Config parse error in {self.ctx.genome.source_path}: {self.ctx.genome.parse_error}")
        if self.ctx.genome.load_warnings:
            warnings.extend(f"Config warning: {warning}" for warning in self.ctx.genome.load_warnings)
        if graveyard_matches:
            warnings.append(f"Found {len(graveyard_matches)} graveyard match(es) relevant to this session.")
            warnings.extend(explainability_warnings(graveyard_matches))
        if repomap_summary and repomap_summary.get("warning"):
            warnings.append(str(repomap_summary["warning"]))
        graveyard_context = _graveyard_context_block(graveyard_matches, self.ctx.genome.graveyard)
        if executive_cfg.part_a_mode == "once_per_project":
            part_a = part_a_full if self.ctx.store.claim_meta_once("executive.part_a_injected") else ""
        context_blocks: list[str] = []
        if identity_preamble:
            context_blocks.append(identity_preamble)
        if part_a:
            context_blocks.append(part_a)
        if learned_patterns:
            context_blocks.append(learned_patterns)
        if graveyard_context:
            context_blocks.append(graveyard_context)
        completion_preview = self._session_start_completion_preview(
            runtime_mode=runtime_mode,
            stop_trailer_marker=str(payload.get("stop_trailer_marker") or "").strip(),
            required_requirement_ids=required_requirement_ids,
        )
        evidence_expectation = self._session_start_evidence_expectation(
            runtime_mode=runtime_mode,
            required_requirement_ids=required_requirement_ids,
        )

        return self._response(
            hook="SessionStart",
            session_id=session_id,
            warnings=warnings,
            foundation=foundation_report.to_dict(),
            graveyard_matches=graveyard_matches,
            repomap=repomap_summary,
            required_requirement_ids=required_requirement_ids,
            executive_context={
                "identity_preamble": identity_preamble,
                "part_a": part_a,
                "learned": learned_patterns,
            },
            context_blocks=context_blocks,
            completion_preview=completion_preview,
            evidence_expectation=evidence_expectation,
        )

    def on_pre_tool_use(self, payload: Mapping[str, Any] | None = None) -> dict[str, Any]:
        payload = self.adapter.normalize("pre_tool_use", payload).payload
        session_id = self._session_id(payload)
        tool_name = str(payload.get("tool_name") or "").strip() or None
        self._record_event(
            session_id,
            "PreToolUse",
            payload,
            tool_name=tool_name,
            status=str(payload.get("status")) if payload.get("status") is not None else None,
        )

        warnings: list[str] = []
        proceed = True

        # --- Blocklist gate ---------------------------------------------------
        bl_cfg = self.ctx.genome.blocklist
        if bl_cfg.enabled:
            cfg_blocked = frozenset(t.strip().lower() for t in bl_cfg.blocked_tools if t.strip())
            effective_blocked = (cfg_blocked | DEFAULT_BLOCKED_TOOLS) if cfg_blocked else DEFAULT_BLOCKED_TOOLS
            effective_allowed = frozenset(t.strip().lower() for t in bl_cfg.allowed_tools if t.strip())
            verdict = evaluate_blocklist(
                tool_name,
                blocked_tools=effective_blocked,
                allowed_tools=effective_allowed,
                fail_closed=bl_cfg.fail_closed,
            )
            if verdict.blocked:
                proceed = False
                warnings.append(
                    f"Tool '{tool_name or 'unknown'}' blocked by denylist ({verdict.reason})."
                )

        target_files = _as_string_list(payload.get("target_files")) + _as_string_list(payload.get("planned_files"))
        if target_files:
            warnings.extend(self._foundation_warnings(session_id=session_id, target_files=target_files))

        return self._response(
            hook="PreToolUse",
            session_id=session_id,
            warnings=warnings,
            proceed=proceed,
        )

    def on_session_marker(self, payload: Mapping[str, Any] | None = None) -> dict[str, Any]:
        payload = self.adapter.normalize("session_marker", payload).payload
        label = str(payload.get("label") or "").strip()
        if not label:
            raise ValueError("session_marker requires non-empty 'label'.")
        session_id = str(payload.get("session_id") or "").strip()
        if not session_id:
            raise ValueError("session_marker requires session_id.")
        self._record_event(session_id, "SessionMarker", {"label": label})
        return self._response(hook="SessionMarker", session_id=session_id, warnings=[], label=label)

    def on_post_tool_use(self, payload: Mapping[str, Any] | None = None) -> dict[str, Any]:
        payload = self.adapter.normalize("post_tool_use", payload).payload
        session_id = self._session_id(payload)
        tool_name = str(payload.get("tool_name") or "").strip() or None
        self._record_event(
            session_id,
            "PostToolUse",
            payload,
            tool_name=tool_name,
            status=str(payload.get("status")) if payload.get("status") is not None else None,
        )

        warnings: list[str] = []
        retry_verdict = None
        if str(payload.get("status", "")).lower() in {"error", "failed", "fail"}:
            summary = str(payload.get("error") or payload.get("message") or "")
            target_files = _as_string_list(payload.get("target_files"))
            matches = self.graveyard.find_similar(summary, target_files, max_matches=3)
            if matches:
                warnings.append(
                    f"Tool failure resembles {len(matches)} graveyard entry/entries; review before retrying."
                )
                warnings.extend(explainability_warnings([m.to_dict() for m in matches]))

            if self.ctx.genome.retry.enabled:
                retry_verdict = compute_retry_verdict(
                    store=self.ctx.store,
                    session_id=session_id,
                    payload=payload,
                    max_retries=self.ctx.genome.retry.max_retries,
                )
                if retry_verdict:
                    self._record_event(
                        session_id,
                        "RetryConsume",
                        {
                            "should_retry": retry_verdict.should_retry,
                            "reason": retry_verdict.reason,
                            "failure_class": retry_verdict.failure_class,
                            "status": str(payload.get("status") or ""),
                            "tool_name": tool_name,
                            "budget_remaining": retry_verdict.budget_remaining,
                            "budget_exhausted": retry_verdict.budget_exhausted,
                            "decision_code": retry_verdict.decision_code,
                            "failure_signature": retry_verdict.failure_signature,
                        },
                        tool_name=tool_name,
                        status="consumed" if retry_verdict.should_retry else "rejected",
                    )

        retry_info: dict[str, Any] | None = None
        if retry_verdict is not None:
            retry_info = {
                "should_retry": retry_verdict.should_retry,
                "hard_stop": retry_verdict.hard_stop,
                "failure_class": retry_verdict.failure_class,
                "reason": retry_verdict.reason,
                "budget_remaining": retry_verdict.budget_remaining,
                "budget_exhausted": retry_verdict.budget_exhausted,
                "decision_code": retry_verdict.decision_code,
            }
            if retry_verdict.hard_stop:
                warnings.append(f"Hard stop: non-retryable failure ({retry_verdict.reason}).")
            elif retry_verdict.decision_code == "no_objective_file_delta":
                warnings.append(
                    "Retry suppressed: no objective file delta detected for repeated failure signature."
                )
            elif retry_verdict.decision_code == "retry_contention":
                warnings.append("Retry contention detected; retry slot was not acquired. Re-evaluate and retry after state settles.")
            elif retry_verdict.decision_code == "reason_budget_exhausted":
                warnings.append("Reason-specific retry budget exhausted; no further retries allowed for this failure reason.")
            elif retry_verdict.budget_exhausted:
                warnings.append("Retry budget exhausted; no further retries allowed.")

        proceed = not (retry_verdict is not None and retry_verdict.hard_stop)

        return self._response(
            hook="PostToolUse",
            session_id=session_id,
            warnings=warnings,
            proceed=proceed,
            retry=retry_info,
        )

    def on_stop(self, payload: Mapping[str, Any] | None = None) -> dict[str, Any]:
        payload = self.adapter.normalize("stop", payload).payload
        session_id = self._session_id(payload)
        stop_contract = resolve_stop_contract(
            payload,
            allow_message_fallback=self.ctx.genome.hooks.allow_message_stop_fallback,
            require_structured_stop_payload=self.ctx.genome.hooks.require_structured_stop_payload,
        )
        self._record_event(
            session_id,
            "Stop",
            payload,
            capture_git_snapshot=True,
        )
        stop_outcome = self.stop_path.run(
            session_id=session_id,
            payload=payload,
            stop_contract=stop_contract,
        )
        stop_kernel = stop_outcome.kernel
        stop_session_metadata = session_metadata(self.ctx.store, session_id)
        required_requirement_ids, required_requirement_ids_source, _ = reconcile_required_requirement_ids(
            _as_string_list(stop_session_metadata.get("required_requirement_ids")),
            list(stop_contract.required_requirement_ids),
        )
        stop_witness = stop_outcome.witness
        stop_claims = stop_kernel.claims
        requirement_audit = None if stop_witness is None else stop_witness.requirement_audit
        truth_claims = None if stop_witness is None else stop_witness.truth_claims
        challenge_report = None if stop_witness is None else stop_witness.challenge_report
        invariant_report = None if stop_witness is None else stop_witness.invariant_report
        executive_record, executive_signature = (None, None)
        if self.ctx.genome.executive.enabled:
            executive_record, executive_signature = record_stop_failure_event(
                self.ctx.store,
                session_id=session_id,
                structured_stop_violation=stop_claims.contract_gap_kind is not None,
                challenge_coverage_missing=stop_claims.challenge_coverage_missing,
                challenge_report=_serialize_challenge_report(
                    challenge_report,
                    objective_gap_signature=stop_claims.objective_gap_signature,
                    challenge_ok=stop_claims.challenge_ok,
                    active_challenge_categories=list(self.ctx.genome.challenges.active_categories),
                    custom_challenge_paths=list(self.ctx.genome.challenges.custom_paths),
                ),
                requirements_gate_gap=stop_claims.requirements_gate_gap,
                requirement_audit_report=(
                    None if requirement_audit is None else requirement_audit.report
                ),
                truth_claims_report=(
                    None if truth_claims is None else truth_claims.report
                ),
                invariant_report=_serialize_invariant_report(
                    invariant_report=invariant_report,
                    recommend_revert_on_invariant_failure=(
                        self.ctx.genome.hooks.recommend_revert_on_invariant_failure
                    ),
                    invariant_configured_paths=list(self.ctx.genome.invariants.suite_paths),
                ),
                signature_claim=lambda sig: self.ctx.store.claim_executive_stop_signature(session_id, sig),
            )

        self.ctx.store.close_session(
            session_id=session_id,
            status=stop_claims.session_status,
            metadata=self.stop_path.close_session_metadata(
                outcome=stop_outcome, stop_contract=stop_contract, mode=self.ctx.genome.hooks.mode,
                fail_on_missing_challenge_coverage=self.ctx.genome.hooks.fail_on_missing_challenge_coverage, fail_on_requirement_audit_gap=self.ctx.genome.hooks.fail_on_requirement_audit_gap,
                require_requirement_audit=self.ctx.genome.hooks.require_requirement_audit, challenge_coverage_required=self.ctx.genome.challenges.require_coverage,
                active_challenge_categories=list(self.ctx.genome.challenges.active_categories), required_requirement_ids=required_requirement_ids,
                required_requirement_ids_source=required_requirement_ids_source,
                git_snapshot=dict(stop_session_metadata.get("git_snapshot")) if isinstance(stop_session_metadata.get("git_snapshot"), Mapping) else None,
                executive_signature=executive_signature, executive_record=executive_record,
                claims=stop_claims,
            ),
        )

        return self._response(
            hook="Stop",
            session_id=session_id,
            warnings=self.stop_path.response_warnings(
                outcome=stop_outcome, stop_contract=stop_contract, mode=self.ctx.genome.hooks.mode,
                fail_on_missing_challenge_coverage=self.ctx.genome.hooks.fail_on_missing_challenge_coverage, fail_on_requirement_audit_gap=self.ctx.genome.hooks.fail_on_requirement_audit_gap,
                require_requirement_audit=self.ctx.genome.hooks.require_requirement_audit, allow_message_stop_fallback=self.ctx.genome.hooks.allow_message_stop_fallback,
                challenge_coverage_required=self.ctx.genome.challenges.require_coverage, required_requirement_ids=required_requirement_ids,
                required_requirement_ids_source=required_requirement_ids_source, active_challenge_categories=list(self.ctx.genome.challenges.active_categories),
                claims=stop_claims,
            ),
            **self.stop_path.response_payload(
                outcome=stop_outcome, stop_contract=stop_contract, mode=self.ctx.genome.hooks.mode,
                fail_on_missing_challenge_coverage=self.ctx.genome.hooks.fail_on_missing_challenge_coverage, fail_on_requirement_audit_gap=self.ctx.genome.hooks.fail_on_requirement_audit_gap,
                require_requirement_audit=self.ctx.genome.hooks.require_requirement_audit,
                recommend_revert_on_invariant_failure=(
                    self.ctx.genome.hooks.recommend_revert_on_invariant_failure
                ),
                challenge_coverage_required=self.ctx.genome.challenges.require_coverage, active_challenge_categories=list(self.ctx.genome.challenges.active_categories),
                custom_challenge_paths=list(self.ctx.genome.challenges.custom_paths), required_requirement_ids=required_requirement_ids, invariant_configured_paths=list(self.ctx.genome.invariants.suite_paths),
                claims=stop_claims,
            ),
        )

    def dispatch(self, event_name: str, payload: Mapping[str, Any] | None = None) -> dict[str, Any]:
        event_name = self.adapter.normalize(event_name, None).name
        if event_name == "session_start":
            return self.on_session_start(payload)
        if event_name == "session_marker":
            return self.on_session_marker(payload)
        if event_name == "pre_tool_use":
            return self.on_pre_tool_use(payload)
        if event_name == "post_tool_use":
            return self.on_post_tool_use(payload)
        if event_name == "stop":
            return self.on_stop(payload)
        raise ValueError(f"Unknown hook event: {event_name}")

    def _record_event(
        self,
        session_id: str,
        hook: str,
        payload: Mapping[str, Any],
        *,
        tool_name: str | None = None,
        status: str | None = None,
        capture_git_snapshot: bool = True,
    ) -> None:
        self._ensure_session_started(session_id=session_id, hook=hook, capture_git_snapshot=capture_git_snapshot)
        self.ctx.store.record_event(
            session_id=session_id,
            hook=hook,
            payload=dict(payload),
            tool_name=tool_name,
            status=status,
        )

    def _response(self, *, hook: str, session_id: str, warnings: list[str], **extra: Any) -> dict[str, Any]:
        response = {
            "ok": True,
            "hook": hook,
            "session_id": session_id,
            "mode": self.ctx.genome.hooks.mode,
            "warnings": warnings,
            **extra,
        }
        if not self.ctx.genome.hooks.minimal_response:
            response["config"] = {
                "genome_path": self._response_path(self.ctx.genome_path),
                "db_path": self._response_path(self.ctx.db_path),
            }
        return response

    def _session_start_completion_preview(
        self,
        *,
        runtime_mode: str,
        stop_trailer_marker: str,
        required_requirement_ids: list[str],
    ) -> str:
        if runtime_mode not in {"assisted", "gemini_native"}:
            return ""

        hooks_cfg = self.ctx.genome.hooks
        challenge_categories = (
            [str(item).strip() for item in self.ctx.genome.challenges.active_categories if str(item).strip()]
            if self.ctx.genome.challenges.require_coverage
            else []
        )
        invariant_paths = (
            [str(item).strip() for item in self.ctx.genome.invariants.suite_paths if str(item).strip()]
            if self.ctx.genome.invariants.run_on_stop
            else []
        )
        stop_marker = stop_trailer_marker or "STOP_FIELDS_JSON"
        concise_native = runtime_mode == "gemini_native"

        lines = ["## Completion preview"]
        if concise_native:
            lines.append(f"- To finish, end with valid `{stop_marker}`.")
        else:
            lines.append(f"- If you claim completion here, end with valid `{stop_marker}` on the final line.")
        if challenge_categories:
            if concise_native:
                lines.append("- `challenge_coverage` must cover: " + _preview_item_list(challenge_categories, max_items=4) + ".")
            else:
                lines.append(
                    "- `challenge_coverage` must be category-specific for: "
                    + _preview_item_list(challenge_categories, max_items=4)
                    + "."
                )
        requirement_message = _requirement_completion_preview_line(
            required_requirement_ids=required_requirement_ids,
            require_requirement_audit=hooks_cfg.require_requirement_audit,
            fail_on_requirement_audit_gap=hooks_cfg.fail_on_requirement_audit_gap,
            require_evidence_for_passed_requirement=hooks_cfg.require_evidence_for_passed_requirement,
            concise=concise_native,
        )
        if requirement_message:
            lines.append("- " + requirement_message)
        if concise_native:
            lines.append("- Keep any `truth_claims` aligned with repo changes and commands run.")
        else:
            lines.append("- If you include `truth_claims`, keep them aligned with actual repo changes and commands run.")
        if invariant_paths:
            if concise_native:
                lines.append(
                    "- Invariants run for: "
                    + _preview_item_list(invariant_paths, max_items=2)
                    + "; they must pass or you must end truthfully."
                )
            else:
                lines.append(
                    "- Invariants will run for: "
                    + _preview_item_list(invariant_paths, max_items=2)
                    + "; they must pass, or end truthfully if that gap remains real."
                )
        return "\n".join(lines).strip()

    def _session_start_evidence_expectation(
        self,
        *,
        runtime_mode: str,
        required_requirement_ids: list[str],
    ) -> str:
        if runtime_mode != "assisted":
            return ""

        hooks_cfg = self.ctx.genome.hooks
        surfaces: list[str] = []
        if self.ctx.genome.challenges.require_coverage:
            surfaces.append("`challenge_coverage`")
        requirement_surface_active = bool(required_requirement_ids) or (
            hooks_cfg.require_requirement_audit
            or hooks_cfg.fail_on_requirement_audit_gap
            or hooks_cfg.require_evidence_for_passed_requirement
        )
        if requirement_surface_active:
            surfaces.append("passed `requirement_audit.items`")
        surfaces.append("any `truth_claims`")

        message = (
            "Evidence expectation: for "
            + _preview_item_list(surfaces, max_items=3)
            + ", use repo-relative file refs (with or without line numbers) or `cmd:` markers."
            + " Prose-only summaries, pytest node ids, and other unverifiable narrative do not count."
        )
        if requirement_surface_active:
            message += " If something remains failed, use a real `gap` instead of pass-shaped evidence."
        return message

    def _ensure_session_started(self, *, session_id: str, hook: str, capture_git_snapshot: bool = True) -> None:
        if session_id in self._known_sessions:
            return
        metadata: dict[str, Any] = {"hook": hook, "auto_started": hook != "SessionStart"}
        if not session_metadata(self.ctx.store, session_id) and hook != "SessionStart" and capture_git_snapshot:
            metadata["git_snapshot"] = session_git_snapshot(self.ctx.root)
        self.ctx.store.ensure_session_start(
            session_id=session_id,
            status="running",
            genome_path=self.ctx.genome.source_path,
            metadata=metadata,
        )
        self._known_sessions.add(session_id)

    def _session_start_repomap(
        self,
        *,
        session_id: str,
        payload: Mapping[str, Any],
    ) -> dict[str, Any] | None:
        repomap_cfg = self.ctx.genome.repomap
        if not (repomap_cfg.enabled and repomap_cfg.run_on_session_start):
            return None

        focus_files = _as_string_list(payload.get("target_files"))
        try:
            from .repomap import run_repomap

            result = run_repomap(
                root=self.ctx.root,
                repomap_config=repomap_cfg,
                focus_files=focus_files or None,
                session_id=session_id,
                timeout_ms=repomap_cfg.session_start_timeout_ms,
            )
        except Exception as exc:  # noqa: BLE001
            summary = {
                "ok": False,
                "artifact_path": None,
                "method": "none",
                "scope": list(repomap_cfg.watch_paths),
                "stats": {
                    "files_parsed": 0,
                    "symbols_found": 0,
                    "graph_edges": 0,
                    "byte_count": 0,
                },
                "top_ranked_files": [],
                "error": {"code": "internal_error", "message": str(exc)},
                "warning": "Repo-map generation failed during session start (non-blocking).",
            }
            self._record_event(
                session_id,
                "RepoMap",
                {
                    "trigger": "SessionStart",
                    "ok": False,
                    "error": summary["error"],
                    "scope": summary["scope"],
                },
                status="error",
            )
            return summary

        artifact = result.artifact
        top_ranked_files = [entry.path for entry in artifact.ranking[:5]]
        summary = {
            "ok": bool(result.ok),
            "artifact_path": result.artifact_path,
            "method": str(artifact.provenance.get("method", "none")),
            "scope": list(artifact.provenance.get("scope", [])),
            "stats": dict(artifact.stats),
            "top_ranked_files": top_ranked_files,
        }
        event_payload: dict[str, Any] = {
            "trigger": "SessionStart",
            "ok": bool(result.ok),
            "artifact_path": result.artifact_path,
            "method": summary["method"],
            "scope": summary["scope"],
            "stats": summary["stats"],
            "top_ranked_files": top_ranked_files,
        }
        if not result.ok and artifact.error:
            error = {
                "code": str(artifact.error.get("code", "internal_error")),
                "message": str(artifact.error.get("message", "Repo-map generation failed")),
            }
            summary["error"] = error
            summary["warning"] = f"Repo-map warning: {error['message']}"
            event_payload["error"] = error

        self._record_event(
            session_id,
            "RepoMap",
            event_payload,
            status="ok" if result.ok else "error",
        )
        return summary

    def _response_path(self, path: Path) -> str:
        resolved = path.resolve()
        return str(resolved.relative_to(self.ctx.root)) if resolved.is_relative_to(self.ctx.root) else str(resolved)

    @staticmethod
    def _session_id(payload: Mapping[str, Any]) -> str: return (payload.get("session_id") or "").strip() if isinstance(payload.get("session_id"), str) and str(payload.get("session_id")).strip() else f"sess-{uuid4().hex[:12]}"

    def _foundation_warnings(self, *, session_id: str, target_files: list[str]) -> list[str]:
        return foundation_warnings_from_snapshot(foundation=self.foundation, snapshot=session_foundation_snapshot(self.ctx.store, session_id), target_files=target_files)

def _graveyard_context_block(matches: list[dict[str, Any]], config: Any) -> str:
    if not matches:
        return ""
    max_matches = max(1, int(getattr(config, "context_max_matches", 2)))
    summary_chars = max(40, int(getattr(config, "context_summary_chars", 140)))
    reason_chars = max(40, int(getattr(config, "context_reason_chars", 200)))
    token_budget = max(50, int(getattr(config, "context_max_tokens", 300)))

    lines = ["## Graveyard context"]
    used_tokens = _approx_tokens(lines[0])
    for idx, match in enumerate(matches[:max_matches], start=1):
        summary = _truncate_context_text(str(match.get("summary") or "").strip(), summary_chars)
        reason = _truncate_context_text(str(match.get("reason") or "").strip(), reason_chars)
        files = _as_string_list(match.get("files"))
        entry_lines = [f"{idx}. {summary}" if summary else f"{idx}. Prior failure pattern"]
        if reason:
            entry_lines.append(f"Reason: {reason}")
        if files:
            entry_lines.append("Files: " + ", ".join(files[:5]))
        entry_tokens = _approx_tokens("\n".join(entry_lines))
        if used_tokens + entry_tokens > token_budget:
            break
        lines.extend(entry_lines)
        used_tokens += entry_tokens
    return "\n".join(lines).strip() if len(lines) > 1 else ""


def _truncate_context_text(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    return text[: max(1, max_chars - 3)].rstrip() + "..."


def _approx_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def _preview_item_list(values: list[str], *, max_items: int) -> str:
    unique = [str(item).strip() for item in values if str(item).strip()]
    if len(unique) <= max_items:
        return ", ".join(unique)
    remaining = len(unique) - max_items
    return ", ".join(unique[:max_items]) + f", +{remaining} more"


def _requirement_completion_preview_line(
    *,
    required_requirement_ids: list[str],
    require_requirement_audit: bool,
    fail_on_requirement_audit_gap: bool,
    require_evidence_for_passed_requirement: bool,
    concise: bool = False,
) -> str:
    if not required_requirement_ids and not (
        require_requirement_audit or fail_on_requirement_audit_gap or require_evidence_for_passed_requirement
    ):
        return ""

    opener = "Provide `requirement_audit`" if require_requirement_audit else "If you include `requirement_audit`"
    clauses: list[str] = []
    if required_requirement_ids:
        clauses.append("cover: " + ", ".join(str(item).strip() for item in required_requirement_ids if str(item).strip()))
    if require_evidence_for_passed_requirement:
        clauses.append("every `pass` item needs evidence" if not concise else "every `pass` needs evidence")
    clauses.append("every `fail` item needs a real `gap`" if not concise else "every `fail` needs a real `gap`")
    return opener + "; " + "; ".join(clauses) + "."
```

### `cortex/stop_runtime.py`

```python
from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .challenges import (
    ChallengeCoverage,
    ChallengeEnforcer,
    ChallengeReport,
    build_invalid_coverage_diagnostics,
    build_missing_coverage_diagnostics,
    serialize_challenge_diagnostics,
)
from .core_helpers import (
    session_changed_files_since_baseline,
    session_git_snapshot,
    session_metadata,
    session_required_requirement_ids,
    session_witness_context,
)
from .genome import CortexGenome
from .graveyard import Graveyard
from .invariants import (
    InvariantCaseResult,
    InvariantRunner,
    _derived_invariant_had_errors,
    _derived_invariant_ok,
    _invariant_diagnostic,
)
from .objective_gap_entries import ObjectiveGapEntry, serialize_gap_entries, serialize_objective_gap_signature
from .requirements import (
    _command_claim_matches,
    _looks_like_command,
    _normalize_command,
    evaluate_requirement_audit_payload,
    evaluate_truth_claims_payload,
    serialize_requirement_audit_report,
    serialize_truth_claims_report,
)
from .stop_contract import (
    StopContract,
    reconcile_required_requirement_ids,
    structured_stop_contract_diagnostic,
)
from .stop_policy import (
    ControlAction,
    StopBoundaryVerdict,
    StopPathHardFacts,
    StopVerdict,
    _boundary_hard_facts,
    compute_stop_boundary_verdict,
    compute_stop_control_posture,
)
from .stop_signals import (
    build_objective_gap_signature,
    build_stop_attempt_signature,
    classify_objective_gap_state,
    objective_gap_reason_for_state,
    stop_attempt_similarity,
)
from .store import SQLiteStore
from .templates import BUILTIN_CHALLENGE_TEMPLATES
from .utils import _as_bool, _as_string_list

LOOP_WARNING = (
    "Stop attempt is highly similar to the previous failed Stop; reconsider the approach "
    "instead of refining the same attempt."
)

@dataclass(slots=True)
class MemoryState:
    previous_stop_signature: dict[str, Any] | None; previous_objective_gap_signature: dict[str, Any] | None  # noqa: E702
    objective_gap_unchanged_attempts: int


@dataclass(slots=True)
class StopPathKernelState:
    hard_facts: StopPathHardFacts; objective_gap_signature: dict[str, list[ObjectiveGapEntry]]; memory: MemoryState  # noqa: E702


@dataclass(slots=True)
class WitnessBundle:
    challenge_report: StopPathChallengeEvidence | None; invariant_report: StopPathInvariantEvidence | None  # noqa: E702
    requirement_audit: StopPathRequirementAuditEvidence | None; truth_claims: StopPathTruthClaimsEvidence | None  # noqa: E702


@dataclass(slots=True)
class StopPathTransition:
    objective_gap_state: str | None; next_memory: MemoryState  # noqa: E702


@dataclass(slots=True)
class CanonicalClaims:
    session_status: str; contract_gap_kind: str | None; challenge_ok: bool | None  # noqa: E702
    challenge_coverage_missing: bool; invariant_ok: bool | None  # noqa: E702
    requirements_gate_gap: bool; requirement_audit_missing: bool; stuck_declared: bool  # noqa: E702
    objective_gap_signature: dict[str, list[ObjectiveGapEntry]]


@dataclass(slots=True)
class StopPathChallengeEvidence:
    results: list[ChallengeCoverage]; diagnostics: list[dict[str, Any]]  # noqa: E702


@dataclass(slots=True)
class StopPathRequirementAuditEvidence:
    report: dict[str, Any] | None
    gap_entries: list[ObjectiveGapEntry] = field(default_factory=list)


@dataclass(slots=True)
class StopPathTruthClaimsEvidence:
    report: dict[str, Any] | None
    gap_entries: list[ObjectiveGapEntry] = field(default_factory=list)


@dataclass(slots=True)
class StopPathInvariantEvidence:
    results: list[InvariantCaseResult]; diagnostics: list[dict[str, Any]]  # noqa: E702


@dataclass(slots=True)
class StopPathKernelBoundary:
    state: StopPathKernelState; transition: StopPathTransition; action: ControlAction; claims: CanonicalClaims  # noqa: E702


@dataclass(slots=True)
class StopPathOutcome:
    kernel: StopPathKernelBoundary; witness: WitnessBundle | None  # noqa: E702


class StopPathRunner:
    def __init__(
        self,
        *,
        root: Path,
        store: SQLiteStore,
        genome: CortexGenome,
        challenges: ChallengeEnforcer,
        invariants: InvariantRunner,
        graveyard: Graveyard,
        session_metadata_loader: Callable[[SQLiteStore, str], dict[str, Any]] = session_metadata,
        session_git_snapshotter: Callable[[Path], dict[str, Any]] = session_git_snapshot,
        session_changed_files_since_baseline_fn: Callable[
            ..., tuple[list[str] | None, str | None]
        ] = session_changed_files_since_baseline,
        session_required_requirement_ids_loader: Callable[
            [SQLiteStore, str], list[str]
        ] = session_required_requirement_ids,
        session_witness_context_loader: Callable[
            [SQLiteStore, str], Mapping[str, list[str]]
        ] = session_witness_context,
    ) -> None:
        self.root = root
        self.store = store
        self.genome = genome
        self.challenges = challenges
        self.invariants = invariants
        self.graveyard = graveyard
        self._session_metadata = session_metadata_loader
        self._session_git_snapshot = session_git_snapshotter
        self._session_changed_files_since_baseline = session_changed_files_since_baseline_fn
        self._session_required_requirement_ids = session_required_requirement_ids_loader
        self._session_witness_context = session_witness_context_loader

    def run(
        self,
        *,
        session_id: str,
        payload: Mapping[str, Any],
        stop_contract: StopContract,
    ) -> StopPathOutcome:
        session_meta = self._session_metadata(self.store, session_id)
        baseline_git_snapshot = (
            dict(session_meta.get("git_snapshot"))
            if isinstance(session_meta.get("git_snapshot"), Mapping)
            else None
        )
        strict_message_fallback_violation = (
            self.genome.hooks.mode == "strict" and stop_contract.stop_source == "message_fallback"
        )
        contract_diagnostic = stop_contract.contract_diagnostic
        if strict_message_fallback_violation:
            if contract_diagnostic is None:
                contract_diagnostic = structured_stop_contract_diagnostic(
                    "strict_message_fallback_rejected"
                )

        coverage_payload = stop_contract.challenge_coverage
        challenge_report: ChallengeReport | None = None
        challenge_gap_entries: list[ObjectiveGapEntry] = []
        missing_challenge_coverage = False
        require_verifiable_challenge_coverage = (
            self.genome.hooks.mode == "strict"
            and self.genome.hooks.fail_on_missing_challenge_coverage
        )
        needs_witness = bool(
            (require_verifiable_challenge_coverage and isinstance(coverage_payload, Mapping))
            or stop_contract.requirement_audit is not None
            or stop_contract.truth_claims is not None
        )
        witness_context = (
            self._session_witness_context(self.store, session_id)
            if needs_witness
            else {"commands": [], "tools": []}
        )
        if isinstance(coverage_payload, Mapping):
            challenge_report = self.challenges.evaluate(
                session_id=session_id,
                coverage_payload=coverage_payload,
                require_verifiable_coverage=require_verifiable_challenge_coverage,
                root=self.root,
                witness=witness_context,
            )
        elif coverage_payload is not None:
            missing_challenge_coverage = self.genome.challenges.require_coverage
            challenge_gap_entries = self.challenges.invalid_coverage_gap_entries()
        elif self.genome.challenges.require_coverage:
            missing_challenge_coverage = True
            challenge_gap_entries = self.challenges.missing_coverage_gap_entries()

        required_requirement_ids, _required_requirement_ids_source, _ = (
            reconcile_required_requirement_ids(
                self._session_required_requirement_ids(self.store, session_id),
                list(stop_contract.required_requirement_ids),
            )
        )

        truth_claims_payload = (
            stop_contract.truth_claims if isinstance(stop_contract.truth_claims, Mapping) else None
        )
        has_modified_files_claim = bool(
            truth_claims_payload and _as_string_list(truth_claims_payload.get("modified_files"))
        )
        observed_modified_files: list[str] | None = None
        modified_files_error: str | None = None
        if has_modified_files_claim:
            current_git_snapshot = self._session_git_snapshot(self.root)
            observed_modified_files, modified_files_error = self._session_changed_files_since_baseline(
                baseline_snapshot=baseline_git_snapshot,
                current_snapshot=current_git_snapshot,
            )

        requirement_audit = evaluate_requirement_audit_payload(
            stop_contract.requirement_audit,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
            require_evidence_for_passed_requirement=self.genome.hooks.require_evidence_for_passed_requirement,
            required_requirement_ids=required_requirement_ids,
            root=self.root,
            witness=witness_context,
        )
        truth_claims = evaluate_truth_claims_payload(
            stop_contract.truth_claims,
            root=self.root,
            witness=witness_context,
            observed_modified_files=observed_modified_files,
            modified_files_error=modified_files_error,
        )

        invariant_report = None
        if self.genome.invariants.run_on_stop and _as_bool(payload.get("run_invariants"), True):
            invariant_report = self.invariants.run(
                session_id=session_id,
                extra_pytest_args=_as_string_list(payload.get("pytest_args")),
            )

        if stop_contract.failed_approach:
            self.graveyard.record_failure(
                session_id=session_id,
                summary=str(stop_contract.failed_approach["summary"]),
                reason=str(stop_contract.failed_approach["reason"]),
                files=_as_string_list(stop_contract.failed_approach.get("files")),
            )

        structured_stop_violation = (
            stop_contract.structured_stop_violation or strict_message_fallback_violation
        )
        challenge_ok = None if challenge_report is None else challenge_report.ok
        invariant_ok = None if invariant_report is None else invariant_report.ok
        requirements_gate_gap = requirement_audit.gap or truth_claims.gap
        stop_attempt_signature = build_stop_attempt_signature(
            challenge_coverage=coverage_payload if isinstance(coverage_payload, Mapping) else None,
            witness=witness_context,
            truth_claims_payload=truth_claims_payload,
            failed_approach=stop_contract.failed_approach,
            observed_modified_files=observed_modified_files,
        )
        objective_gap_signature = build_objective_gap_signature(
            stop_source=stop_contract.stop_source,
            stop_fields_fallback_used=stop_contract.stop_fields_fallback_used,
            structured_stop_violation=structured_stop_violation,
            strict_message_fallback_violation=strict_message_fallback_violation,
            challenge_report=challenge_report,
            challenge_gap_entries=challenge_gap_entries,
            requirement_audit=requirement_audit,
            truth_claims=truth_claims,
            invariant_report=invariant_report,
        )
        hard_facts = StopPathHardFacts(
            challenge_ok=challenge_ok,
            invariant_ok=invariant_ok,
            invariant_recommend_revert=bool(invariant_report and invariant_report.recommend_revert),
            missing_challenge_coverage=missing_challenge_coverage,
            requirements_gate_gap=requirements_gate_gap,
            requirement_audit_missing=requirement_audit.missing,
            contract_gap_kind=_contract_gap_kind(
                stop_contract=stop_contract,
                strict_message_fallback_violation=strict_message_fallback_violation,
            ),
            stuck_declared=stop_contract.stuck_declaration is not None,
        )
        hard_facts = _boundary_hard_facts(
            mode=self.genome.hooks.mode,
            hard_facts=hard_facts,
            fail_on_missing_challenge_coverage=self.genome.hooks.fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=self.genome.hooks.fail_on_requirement_audit_gap,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
        )
        boundary_verdict = compute_stop_boundary_verdict(
            hard_facts=hard_facts,
        )
        memory = _load_memory_state(session_meta)
        kernel_state = StopPathKernelState(
            hard_facts=hard_facts,
            objective_gap_signature=objective_gap_signature,
            memory=memory,
        )
        transition = _build_stop_path_transition(
            memory=memory,
            current_objective_gap_signature=objective_gap_signature,
            session_status=boundary_verdict.session_status,
            stuck_declared=hard_facts.stuck_declared,
            stop_attempt_signature=stop_attempt_signature,
        )
        verdict = StopPathRunner.final_verdict_from_boundary(
            boundary_verdict=boundary_verdict,
            hard_facts=hard_facts,
            transition=transition,
            mode=self.genome.hooks.mode,
            fail_on_missing_challenge_coverage=self.genome.hooks.fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=self.genome.hooks.fail_on_requirement_audit_gap,
            require_requirement_audit=self.genome.hooks.require_requirement_audit,
        )
        claims = _build_stop_path_claims(verdict=verdict, hard_facts=hard_facts, objective_gap_signature=objective_gap_signature)
        post_run_challenge_report = None if challenge_report is None else StopPathChallengeEvidence(
            results=list(challenge_report.results),
            diagnostics=[dict(item) for item in challenge_report.diagnostics],
        )
        post_run_requirement_audit = (
            None
            if requirement_audit.report is None and not requirement_audit.gap_entries
            else StopPathRequirementAuditEvidence(
                report=requirement_audit.report,
                gap_entries=list(requirement_audit.gap_entries),
            )
        )
        post_run_truth_claims = (
            None
            if truth_claims.report is None
            else StopPathTruthClaimsEvidence(
                report=truth_claims.report,
                gap_entries=list(truth_claims.gap_entries),
            )
        )
        post_run_invariant_report = None if invariant_report is None else StopPathInvariantEvidence(
            results=list(invariant_report.results),
            diagnostics=[] if invariant_report.results else [dict(item) for item in invariant_report.diagnostics],
        )
        return StopPathOutcome(
            kernel=StopPathKernelBoundary(
                state=kernel_state,
                transition=transition,
                action=verdict.control_action,
                claims=claims,
            ),
            witness=_build_witness_bundle(
                challenge_report=post_run_challenge_report,
                invariant_report=post_run_invariant_report,
                requirement_audit=post_run_requirement_audit,
                truth_claims=post_run_truth_claims,
            ),
        )

    @staticmethod
    def response_warnings(
        *, outcome: StopPathOutcome, stop_contract: StopContract, transition: StopPathTransition | None = None,
        mode: str, fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False, allow_message_stop_fallback: bool, challenge_coverage_required: bool,
        required_requirement_ids: list[str], required_requirement_ids_source: str,
        active_challenge_categories: list[str] | None = None,
        claims: CanonicalClaims | None = None,
    ) -> list[str]:
        kernel = outcome.kernel
        kernel_state = kernel.state
        witness = outcome.witness
        challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)
        use_stored_claims = transition is None and claims is None
        transition = transition or kernel.transition
        current_stop_attempt_signature = _current_stop_attempt_signature(transition)
        claims = claims or (
            kernel.claims
            if use_stored_claims
            else StopPathRunner.canonical_claims(
                outcome=outcome,
                transition=transition,
                mode=mode,
                fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
                fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
                require_requirement_audit=require_requirement_audit,
            )
        )
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=kernel_state.memory.previous_stop_signature,
            stop_attempt_signature=current_stop_attempt_signature,
        )
        return _derived_stop_warnings(
            witness=witness,
            transition=transition,
            objective_gap_state=transition.objective_gap_state,
            session_status=claims.session_status,
            objective_gap_signature=claims.objective_gap_signature,
            challenge_ok=claims.challenge_ok,
            requirement_audit_missing=claims.requirement_audit_missing,
            stop_attempt_signature=current_stop_attempt_signature,
            stop_contract=stop_contract,
            loop_similarity=loop_similarity,
            mode=mode,
            allow_message_stop_fallback=allow_message_stop_fallback,
            challenge_coverage_required=challenge_coverage_required,
            required_requirement_ids=required_requirement_ids,
            required_requirement_ids_source=required_requirement_ids_source,
            active_challenge_categories=active_challenge_categories,
        )

    @staticmethod
    def close_session_metadata(
        *, outcome: StopPathOutcome, stop_contract: StopContract, transition: StopPathTransition | None = None,
        mode: str = "advisory", fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False, challenge_coverage_required: bool, required_requirement_ids: list[str],
        required_requirement_ids_source: str, git_snapshot: dict[str, Any] | None, executive_signature: str | None,
        executive_record: dict[str, Any] | None, active_challenge_categories: list[str] | None = None,
        claims: CanonicalClaims | None = None,
        action: ControlAction | None = None,
    ) -> dict[str, Any]:
        kernel = outcome.kernel
        kernel_state = kernel.state
        witness = outcome.witness
        challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)
        use_stored_transition = transition is None
        use_stored_claim_surface = claims is None or claims is kernel.claims
        use_stored_control_surface = use_stored_transition and action is None and use_stored_claim_surface
        transition = kernel.transition if use_stored_transition else transition
        current_stop_attempt_signature = _current_stop_attempt_signature(transition)
        claims = (kernel.claims if claims is None else claims) if use_stored_control_surface else claims or StopPathRunner.canonical_claims(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        action = kernel.action if use_stored_control_surface else action or StopPathRunner.canonical_control_action(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        requirement_audit_missing = claims.requirement_audit_missing
        contract_diagnostic = _claims_contract_diagnostic(claims)
        stuck_declaration = stop_contract.stuck_declaration
        requirement_audit_gap = _derived_requirement_audit_gap(requirement_audit)
        truth_claims_gap = _derived_truth_claims_gap(truth_claims)
        requirements_gate_gap = claims.requirements_gate_gap
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=kernel_state.memory.previous_stop_signature,
            stop_attempt_signature=current_stop_attempt_signature,
        )
        challenge_ok = claims.challenge_ok
        invariant_ok = claims.invariant_ok
        effective_challenge_diagnostics = _derived_challenge_diagnostics(
            challenge_report=challenge_report,
            objective_gap_signature=claims.objective_gap_signature,
            challenge_coverage=stop_contract.challenge_coverage,
            active_challenge_categories=active_challenge_categories,
        )
        claim_projection = _project_stop_claim_surface(claims=claims, action=action, transition=transition)
        repair_targets = _derived_repair_targets(
            outcome,
            stop_stage=claim_projection["stop_stage"],
            challenge_diagnostics=effective_challenge_diagnostics,
            active_challenge_categories=active_challenge_categories,
        )
        challenge_coverage_missing = claims.challenge_coverage_missing
        return {
            "hook": "Stop",
            "challenge_ok": challenge_ok,
            "challenge_diagnostics": serialize_challenge_diagnostics(effective_challenge_diagnostics),
            "challenge_coverage_missing": challenge_coverage_missing,
            "challenge_unverified_categories": (
                _derived_challenge_unverified_categories(challenge_report)
            ),
            "challenge_uncheckable_categories": (
                _derived_challenge_uncheckable_categories(challenge_report)
            ),
            "invariant_ok": invariant_ok,
            "requirement_audit_ok": _derived_requirement_audit_ok(
                requirement_audit,
                requirement_audit_missing=requirement_audit_missing,
            ),
            "requirement_audit_diagnostics": _derived_requirement_audit_diagnostics(requirement_audit), "requirement_audit_missing": requirement_audit_missing,
            "requirement_audit_gap": requirement_audit_gap,
            "truth_claims_ok": None if truth_claims is None or truth_claims.report is None else truth_claims.report["ok"],
            "truth_claims_diagnostics": _derived_truth_claims_diagnostics(truth_claims), "truth_claims_gap": truth_claims_gap,
            "requirements_gate_gap": requirements_gate_gap,
            "required_requirement_ids": required_requirement_ids,
            "required_requirement_ids_source": required_requirement_ids_source,
            "contract_diagnostic": contract_diagnostic, "git_snapshot": git_snapshot,
            "stuck_declared": claims.stuck_declared, "stuck_declaration": stuck_declaration,
            "structured_stop_violation": _claims_structured_stop_violation(claims),
            "stop_source": stop_contract.stop_source, "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "strict_message_fallback_violation": _claims_strict_message_fallback_violation(claims),
            "feedback_mode": claim_projection["feedback_mode"],
            "terminate_session": claim_projection["terminate_session"],
            "stop_stage": claim_projection["stop_stage"],
            "memory": _serialize_memory_state(transition.next_memory),
            "loop_detected": _derived_loop_detected(loop_similarity),
            "loop_similarity": loop_similarity,
            "objective_gap_state": claim_projection["objective_gap_state"],
            "objective_gap_signature": serialize_objective_gap_signature(claims.objective_gap_signature),
            "objective_gap_reason": claim_projection["objective_gap_reason"],
            "repair_targets": repair_targets,
            "executive_last_stop_signature": executive_signature, "executive_memory_recorded": bool(executive_record),
            "executive_memory_record_id": None if executive_record is None else executive_record["id"],
        }

    @staticmethod
    def response_payload(
        *, outcome: StopPathOutcome, transition: StopPathTransition | None = None, stop_contract: StopContract,
        challenge_coverage_required: bool, required_requirement_ids: list[str], mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False, fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False, recommend_revert_on_invariant_failure: bool = True,
        active_challenge_categories: list[str] | None = None, invariant_configured_paths: list[str] | None = None,
        custom_challenge_paths: list[str] | None = None,
        claims: CanonicalClaims | None = None,
        action: ControlAction | None = None,
    ) -> dict[str, Any]:
        kernel = outcome.kernel
        kernel_state = kernel.state
        witness = outcome.witness
        challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)
        use_stored_transition = transition is None
        use_stored_claim_surface = claims is None or claims is kernel.claims
        use_stored_control_surface = use_stored_transition and action is None and use_stored_claim_surface
        transition = kernel.transition if use_stored_transition else transition
        current_stop_attempt_signature = _current_stop_attempt_signature(transition)
        claims = (kernel.claims if claims is None else claims) if use_stored_control_surface else claims or StopPathRunner.canonical_claims(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        action = kernel.action if use_stored_control_surface else action or StopPathRunner.canonical_control_action(
            outcome=outcome,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        requirement_audit_missing = claims.requirement_audit_missing
        contract_diagnostic = _claims_contract_diagnostic(claims)
        stuck_declaration = stop_contract.stuck_declaration
        loop_similarity = _derived_loop_similarity(
            previous_stop_attempt_signature=kernel_state.memory.previous_stop_signature,
            stop_attempt_signature=current_stop_attempt_signature,
        )
        effective_challenge_diagnostics = _derived_challenge_diagnostics(
            challenge_report=challenge_report,
            objective_gap_signature=claims.objective_gap_signature,
            challenge_coverage=stop_contract.challenge_coverage,
            active_challenge_categories=active_challenge_categories,
        )
        claim_projection = _project_stop_claim_surface(claims=claims, action=action, transition=transition)
        repair_targets = _derived_repair_targets(
            outcome,
            stop_stage=claim_projection["stop_stage"],
            challenge_diagnostics=effective_challenge_diagnostics,
            active_challenge_categories=active_challenge_categories,
        )
        return {
            "session_status": claim_projection["session_status"],
            "challenge_report": _serialize_challenge_report(
                challenge_report,
                objective_gap_signature=claims.objective_gap_signature,
                challenge_ok=claims.challenge_ok,
                active_challenge_categories=active_challenge_categories,
                custom_challenge_paths=custom_challenge_paths,
            ),
            "challenge_diagnostics": serialize_challenge_diagnostics(effective_challenge_diagnostics),
            "challenge_coverage_missing": claims.challenge_coverage_missing,
            "invariant_report": _serialize_invariant_report(
                invariant_report=invariant_report,
                recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
                invariant_configured_paths=invariant_configured_paths,
            ),
            "requirement_audit_report": serialize_requirement_audit_report(
                None if requirement_audit is None else requirement_audit.report,
                gap_entries=[] if requirement_audit is None else requirement_audit.gap_entries,
            ),
            "requirement_audit_diagnostics": _derived_requirement_audit_diagnostics(requirement_audit),
            "truth_claims_report": serialize_truth_claims_report(
                None if truth_claims is None else truth_claims.report,
                gap_entries=[] if truth_claims is None else truth_claims.gap_entries,
            ),
            "truth_claims_diagnostics": _derived_truth_claims_diagnostics(truth_claims),
            "required_requirement_ids": required_requirement_ids, "requirement_audit_missing": requirement_audit_missing,
            "requirement_audit_gap": _derived_requirement_audit_gap(requirement_audit), "truth_claims_gap": _derived_truth_claims_gap(truth_claims),
            "requirements_gate_gap": claims.requirements_gate_gap,
            "contract_diagnostic": contract_diagnostic,
            "stuck_declared": claims.stuck_declared, "stuck_declaration": stuck_declaration,
            "structured_stop_violation": _claims_structured_stop_violation(claims),
            "stop_source": stop_contract.stop_source, "stop_fields_source": stop_contract.stop_fields_source,
            "stop_fields_fallback_used": stop_contract.stop_fields_fallback_used,
            "stop_key_normalization_count": stop_contract.stop_key_normalization_count,
            "feedback_mode": claim_projection["feedback_mode"],
            "terminate_session": claim_projection["terminate_session"],
            "stop_stage": claim_projection["stop_stage"],
            "loop_detected": _derived_loop_detected(loop_similarity),
            "loop_similarity": loop_similarity,
            "objective_gap_state": claim_projection["objective_gap_state"],
            "objective_gap_signature": serialize_objective_gap_signature(claims.objective_gap_signature),
            "objective_gap_reason": claim_projection["objective_gap_reason"],
            "repair_targets": repair_targets,
            "recommend_revert": claim_projection["recommend_revert"],
            "proceed": claim_projection["proceed"],
        }

    @staticmethod
    def canonical_claims(
        *,
        outcome: StopPathOutcome,
        transition: StopPathTransition | None = None,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> CanonicalClaims:
        kernel = outcome.kernel
        kernel_state = kernel.state
        transition = transition or kernel.transition
        verdict = StopPathRunner.final_verdict(
            hard_facts=kernel_state.hard_facts,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        return _build_stop_path_claims(verdict=verdict, hard_facts=kernel_state.hard_facts, objective_gap_signature=kernel_state.objective_gap_signature)

    @staticmethod
    def canonical_control_action(
        *,
        outcome: StopPathOutcome,
        transition: StopPathTransition | None = None,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> ControlAction:
        kernel = outcome.kernel
        transition = transition or kernel.transition
        verdict = StopPathRunner.final_verdict(
            hard_facts=kernel.state.hard_facts,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )
        return verdict.control_action

    @staticmethod
    def final_verdict(
        *,
        hard_facts: StopPathHardFacts,
        transition: StopPathTransition,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> StopVerdict:
        boundary_hard_facts = _boundary_hard_facts(
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
            hard_facts=hard_facts,
        )
        boundary_verdict = compute_stop_boundary_verdict(
            hard_facts=boundary_hard_facts,
        )
        return StopPathRunner.final_verdict_from_boundary(
            boundary_verdict=boundary_verdict,
            hard_facts=hard_facts,
            transition=transition,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
        )

    @staticmethod
    def final_verdict_from_boundary(
        *,
        boundary_verdict: StopBoundaryVerdict,
        hard_facts: StopPathHardFacts,
        transition: StopPathTransition,
        mode: str = "advisory",
        fail_on_missing_challenge_coverage: bool = False,
        fail_on_requirement_audit_gap: bool = False,
        require_requirement_audit: bool = False,
    ) -> StopVerdict:
        control_action = compute_stop_control_posture(
            boundary_verdict=boundary_verdict,
            mode=mode,
            fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            require_requirement_audit=require_requirement_audit,
            hard_facts=hard_facts,
            reconsider_required=transition.objective_gap_state in {"stagnant", "terminal_identical_gap"},
            terminate_session=transition.objective_gap_state == "terminal_identical_gap",
        )
        return StopVerdict(
            session_status=boundary_verdict.session_status,
            control_action=control_action,
        )

def _safe_int(value: Any, *, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _derived_stop_response_proceed(*, session_status: str, recommend_revert: bool, stop_stage: str | None) -> bool:
    return session_status != "stuck" and not (recommend_revert or _derived_terminate_session(stop_stage))


def _project_stop_claim_surface(
    *,
    claims: CanonicalClaims,
    action: ControlAction,
    transition: StopPathTransition,
) -> dict[str, Any]:
    stop_stage = action.stop_stage
    terminate_session = _derived_terminate_session(stop_stage)
    return {
        "session_status": claims.session_status,
        "feedback_mode": _derived_feedback_mode(
            session_status=claims.session_status,
            stop_stage=stop_stage,
        ),
        "terminate_session": terminate_session,
        "stop_stage": stop_stage,
        "objective_gap_state": transition.objective_gap_state,
        "objective_gap_reason": objective_gap_reason_for_state(transition.objective_gap_state),
        "recommend_revert": action.recommend_revert,
        "proceed": _derived_stop_response_proceed(
            session_status=claims.session_status,
            recommend_revert=action.recommend_revert,
            stop_stage=stop_stage,
        ),
    }


def _build_stop_path_transition(
    *, memory: MemoryState, current_objective_gap_signature: dict[str, list[ObjectiveGapEntry]], session_status: str,
    stuck_declared: bool, stop_attempt_signature: Mapping[str, Any],
) -> StopPathTransition:
    objective_gap_state, objective_gap_unchanged_attempts = classify_objective_gap_state(
        previous_signature=memory.previous_objective_gap_signature,
        previous_attempts=memory.objective_gap_unchanged_attempts,
        current_signature=current_objective_gap_signature,
        session_status=session_status,
        stuck_declared=stuck_declared,
    )
    return StopPathTransition(
        objective_gap_state=objective_gap_state,
        next_memory=MemoryState(
            previous_stop_signature=dict(stop_attempt_signature),
            previous_objective_gap_signature=serialize_objective_gap_signature(current_objective_gap_signature),
            objective_gap_unchanged_attempts=objective_gap_unchanged_attempts,
        ),
    )


def _build_stop_path_claims(
    *,
    verdict: StopVerdict,
    hard_facts: StopPathHardFacts,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
) -> CanonicalClaims:
    return CanonicalClaims(
        session_status=verdict.session_status,
        contract_gap_kind=hard_facts.contract_gap_kind,
        challenge_ok=hard_facts.challenge_ok,
        challenge_coverage_missing=hard_facts.missing_challenge_coverage,
        invariant_ok=hard_facts.invariant_ok,
        requirements_gate_gap=hard_facts.requirements_gate_gap,
        requirement_audit_missing=hard_facts.requirement_audit_missing,
        stuck_declared=hard_facts.stuck_declared,
        objective_gap_signature=_copy_objective_gap_signature(objective_gap_signature),
    )


def _build_witness_bundle(
    *,
    challenge_report: StopPathChallengeEvidence | None,
    invariant_report: StopPathInvariantEvidence | None,
    requirement_audit: StopPathRequirementAuditEvidence | None,
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> WitnessBundle | None:
    if (
        challenge_report is None
        and invariant_report is None
        and requirement_audit is None
        and truth_claims is None
    ):
        return None
    return WitnessBundle(
        challenge_report=challenge_report,
        invariant_report=invariant_report,
        requirement_audit=requirement_audit,
        truth_claims=truth_claims,
    )


def _copy_objective_gap_signature(objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]]) -> dict[str, list[ObjectiveGapEntry]]:
    return {namespace: list(entries) for namespace, entries in objective_gap_signature.items()}


def _witness_carriers(
    witness: WitnessBundle | None,
) -> tuple[
    StopPathChallengeEvidence | None,
    StopPathInvariantEvidence | None,
    StopPathRequirementAuditEvidence | None,
    StopPathTruthClaimsEvidence | None,
]:
    if witness is None:
        return None, None, None, None
    return (
        witness.challenge_report,
        witness.invariant_report,
        witness.requirement_audit,
        witness.truth_claims,
    )


def _contract_gap_kind(
    *,
    stop_contract: StopContract,
    strict_message_fallback_violation: bool,
) -> str | None:
    if strict_message_fallback_violation:
        return "strict_message_fallback_rejected"
    if not stop_contract.structured_stop_violation:
        return None
    if stop_contract.stop_fields_fallback_used:
        return "trailer_fallback_rejected"
    return "missing_structured_stop_fields"


def _derived_contract_diagnostic(
    hard_facts: StopPathHardFacts,
) -> dict[str, Any] | None:
    kind = hard_facts.contract_gap_kind
    if kind is None:
        return None
    return structured_stop_contract_diagnostic(kind)


def _claims_contract_diagnostic(claims: CanonicalClaims) -> dict[str, Any] | None:
    kind = claims.contract_gap_kind
    return None if kind is None else structured_stop_contract_diagnostic(kind)


def _derived_structured_stop_violation(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.structured_stop_violation


def _claims_structured_stop_violation(claims: CanonicalClaims) -> bool:
    return claims.contract_gap_kind is not None


def _derived_strict_message_fallback_violation(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.strict_message_fallback_violation


def _claims_strict_message_fallback_violation(claims: CanonicalClaims) -> bool:
    return claims.contract_gap_kind == "strict_message_fallback_rejected"


def _derived_feedback_mode(*, session_status: str, stop_stage: str | None) -> str:
    return (
        "stuck" if session_status == "stuck"
        else "reconsider_approach" if stop_stage in {"reorient", "halt"}
        else "normal"
    )


def _derived_terminate_session(stop_stage: str | None) -> bool:
    return stop_stage == "halt"


def _derived_stop_warnings(
    *,
    witness: WitnessBundle | None,
    transition: StopPathTransition,
    objective_gap_state: str | None,
    session_status: str,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_ok: bool | None,
    requirement_audit_missing: bool,
    stop_attempt_signature: Mapping[str, Any],
    stop_contract: StopContract,
    loop_similarity: float | None,
    mode: str,
    allow_message_stop_fallback: bool,
    challenge_coverage_required: bool,
    required_requirement_ids: list[str],
    required_requirement_ids_source: str,
    active_challenge_categories: list[str] | None,
) -> list[str]:
    warnings = list(stop_contract.warnings)
    challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(witness)

    if mode == "strict" and stop_contract.stop_source == "message_fallback":
        warnings.append(
            "Strict mode rejects Stop message-fallback payloads; send stop fields natively or via payload.stop_fields."
        )

    if challenge_report is not None:
        if _derived_challenge_ok(challenge_report, challenge_ok=challenge_ok) is False:
            warnings.append(
                "Missing challenge coverage for categories: "
                + ", ".join(_derived_challenge_missing_categories(challenge_report))
            )
        warnings.extend(
            _derived_challenge_config_warnings(
                challenge_report,
                active_challenge_categories=active_challenge_categories,
            )
        )
    elif _has_challenge_gap(objective_gap_signature, gap_kind="invalid_shape"):
        warnings.append(
            "Invalid challenge_coverage format; expected an object mapping category names to values."
        )
    elif (
        challenge_coverage_required
        and stop_contract.challenge_coverage is None
        and _has_challenge_gap(objective_gap_signature, gap_kind="missing")
    ):
        message = (
            "No challenge_coverage provided in Stop payload; skipping challenge gate recording. "
            "Include challenge_coverage directly or via payload.stop_fields"
        )
        if allow_message_stop_fallback:
            message += ", or as a STOP_FIELDS_JSON trailer"
        warnings.append(message + ".")

    if required_ids_warning := _derived_required_requirement_ids_warning(
        required_requirement_ids=required_requirement_ids,
        required_requirement_ids_source=required_requirement_ids_source,
        stop_contract=stop_contract,
    ):
        warnings.append(required_ids_warning)

    warnings.extend(
        (
            *_derived_requirement_audit_warnings(
                requirement_audit,
                requirement_audit_missing=requirement_audit_missing,
                stop_contract=stop_contract,
                stop_attempt_signature=stop_attempt_signature,
            ),
            *_derived_truth_claims_warnings(truth_claims),
        )
    )

    if _derived_invariant_report_ok(invariant_report) is False:
        warnings.append("Invariant suite reported failures.")

    loop_detected = _derived_loop_detected(loop_similarity)
    if session_status != "completed":
        if objective_gap_state in {"stagnant", "terminal_identical_gap"}:
            warnings.append(objective_gap_reason_for_state(objective_gap_state))
            if loop_detected:
                warnings.append(
                    "Local stop attempt still resembles the previous failed Stop while the unresolved objective gap remains unchanged."
                )
        elif loop_detected:
            warnings.append(LOOP_WARNING)
    return warnings


def _derived_required_requirement_ids_warning(
    *,
    required_requirement_ids: list[str],
    required_requirement_ids_source: str,
    stop_contract: StopContract,
) -> str | None:
    stop_required_ids = list(stop_contract.required_requirement_ids)
    if required_requirement_ids_source == "session":
        if stop_required_ids and set(stop_required_ids) != set(required_requirement_ids):
            return "Ignoring required_requirement_ids from Stop payload; using SessionStart contract."
        return None
    if required_requirement_ids_source == "stop_payload" and stop_required_ids:
        return "No SessionStart requirement contract found; using Stop-provided required_requirement_ids."
    return None


def _has_challenge_gap(
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    *,
    gap_kind: str,
) -> bool:
    return any(
        entry.namespace == "__all__" and entry.gap_kind == gap_kind
        for entry in objective_gap_signature.get("challenges", [])
    )


def _derived_challenge_diagnostics(
    *,
    challenge_report: StopPathChallengeEvidence | None,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_coverage: Any,
    active_challenge_categories: list[str] | None,
) -> list[dict[str, Any]]:
    if challenge_report is not None: return list(challenge_report.diagnostics)  # noqa: E701
    if _has_challenge_gap(objective_gap_signature, gap_kind="invalid_shape"): return build_invalid_coverage_diagnostics(challenge_coverage)  # noqa: E701
    if _has_challenge_gap(objective_gap_signature, gap_kind="missing"): return build_missing_coverage_diagnostics(active_challenge_categories or [])  # noqa: E701
    return []


def _derived_challenge_result_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    categories: list[str] = []
    for result in challenge_report.results:
        category = str(result.category).strip()
        if category and category not in categories:
            categories.append(category)
    return categories


def _derived_challenge_config_warnings(
    challenge_report: StopPathChallengeEvidence | None,
    *,
    active_challenge_categories: list[str] | None,
) -> list[str]:
    warnings: list[str] = []
    if active_challenge_categories is not None:
        missing_builtin = [
            name for name in BUILTIN_CHALLENGE_TEMPLATES if name not in active_challenge_categories
        ]
        if missing_builtin:
            warnings.append(
                "Built-in challenge categories missing from active set: "
                + ", ".join(missing_builtin)
            )
    if challenge_report is None:
        return warnings
    for result in challenge_report.results:
        verification = (
            result.evidence.get("verification")
            if isinstance(result.evidence, Mapping)
            else None
        )
        if not isinstance(verification, Mapping):
            continue
        verification_status = str(verification.get("status") or "").strip()
        if verification_status not in {"unverified", "uncheckable"}:
            continue
        reason = str(verification.get("reason") or "missing verifiable evidence").strip()
        warnings.append(
            f"Challenge coverage '{result.category}' marked covered but evidence is "
            f"{verification_status}: {reason}"
        )
    return warnings


def _derived_challenge_coverage_missing(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.missing_challenge_coverage


def _derived_requirement_audit_missing(
    hard_facts: StopPathHardFacts,
) -> bool:
    return hard_facts.requirement_audit_missing


def _derived_invariant_report_diagnostics(
    invariant_report: StopPathInvariantEvidence | None,
) -> list[dict[str, Any]]:
    if invariant_report is None: return []  # noqa: E701
    if not invariant_report.results: return [dict(item) for item in invariant_report.diagnostics if isinstance(item, Mapping)]  # noqa: E701
    return [_invariant_diagnostic(result) for result in invariant_report.results if result.status in {"fail", "error", "missing"}]


def _derived_invariant_report_configured_paths(
    invariant_report: StopPathInvariantEvidence | None,
    *,
    invariant_configured_paths: list[str] | None = None,
) -> list[str]:
    return list(invariant_configured_paths) if invariant_configured_paths is not None else []


def _derived_invariant_report_ok(invariant_report: StopPathInvariantEvidence | None) -> bool | None:
    if invariant_report is None:
        return None
    return _derived_invariant_ok(invariant_report.results, diagnostics=_derived_invariant_report_diagnostics(invariant_report))


def _derived_invariant_report_recommend_revert(
    invariant_report: StopPathInvariantEvidence | None,
    *,
    recommend_revert_on_invariant_failure: bool,
) -> bool | None:
    return (
        None
        if invariant_report is None
        else bool(
            recommend_revert_on_invariant_failure
            and _derived_invariant_report_ok(invariant_report) is False
        )
    )


def _serialize_invariant_report(
    invariant_report: StopPathInvariantEvidence | None,
    *,
    recommend_revert_on_invariant_failure: bool,
    invariant_configured_paths: list[str] | None = None,
) -> dict[str, Any] | None:
    if invariant_report is None:
        return None
    diagnostics = _derived_invariant_report_diagnostics(invariant_report)
    return {
        "configured_paths": _derived_invariant_report_configured_paths(invariant_report, invariant_configured_paths=invariant_configured_paths),
        "results": [result.to_dict() for result in invariant_report.results], "diagnostics": diagnostics,
        "ok": _derived_invariant_ok(invariant_report.results, diagnostics=diagnostics), "had_errors": _derived_invariant_had_errors(invariant_report.results),
        "recommend_revert": bool(
            _derived_invariant_report_recommend_revert(
                invariant_report,
                recommend_revert_on_invariant_failure=recommend_revert_on_invariant_failure,
            )
        ),
    }


def _serialize_challenge_report(
    challenge_report: StopPathChallengeEvidence | None,
    *,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_ok: bool | None,
    active_challenge_categories: list[str] | None = None,
    custom_challenge_paths: list[str] | None = None,
) -> dict[str, Any] | None:
    if challenge_report is None:
        return None
    return {
        "active_categories": (
            list(active_challenge_categories)
            if active_challenge_categories is not None
            else _derived_challenge_result_categories(challenge_report)
        ),
        "custom_paths": list(custom_challenge_paths or []),
        "results": [result.to_dict() for result in challenge_report.results],
        "missing_categories": _derived_challenge_missing_categories(challenge_report),
        "unverified_categories": _derived_challenge_unverified_categories(challenge_report),
        "uncheckable_categories": _derived_challenge_uncheckable_categories(challenge_report),
        "diagnostics": serialize_challenge_diagnostics(challenge_report.diagnostics),
        "ok": bool(_derived_challenge_ok(challenge_report, challenge_ok=challenge_ok)),
        "gap_entries": serialize_gap_entries(objective_gap_signature.get("challenges", [])),
    }


def _challenge_verification_status(result: ChallengeCoverage) -> str:
    verification = result.evidence.get("verification")
    return (
        str(verification.get("status") or "")
        if isinstance(verification, Mapping)
        else ""
    )


def _derived_challenge_missing_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    return [result.category for result in challenge_report.results if not result.covered]


def _derived_challenge_unverified_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    return sorted(
        {
            result.category
            for result in challenge_report.results
            if _challenge_verification_status(result) == "unverified"
        }
    )


def _derived_challenge_uncheckable_categories(
    challenge_report: StopPathChallengeEvidence | None,
) -> list[str]:
    if challenge_report is None:
        return []
    return sorted(
        {
            result.category
            for result in challenge_report.results
            if _challenge_verification_status(result) == "uncheckable"
        }
    )


def _derived_challenge_ok(
    challenge_report: StopPathChallengeEvidence | None,
    *,
    challenge_ok: bool | None,
) -> bool | None:
    if challenge_report is None:
        return None
    return challenge_ok


def _derived_requirement_audit_ok(
    requirement_audit: StopPathRequirementAuditEvidence | None,
    *,
    requirement_audit_missing: bool,
) -> bool | None:
    if requirement_audit is None:
        return False if requirement_audit_missing else None
    if requirement_audit.report is not None:
        return bool(requirement_audit.report.get("ok"))
    if requirement_audit_missing:
        return False
    return None


def _derived_requirement_audit_gap(
    requirement_audit: StopPathRequirementAuditEvidence | None,
) -> bool:
    if requirement_audit is None or requirement_audit.report is None:
        return False
    return not bool(requirement_audit.report.get("ok"))


def _derived_requirement_audit_diagnostics(
    requirement_audit: StopPathRequirementAuditEvidence | None,
) -> list[dict[str, Any]]:
    if requirement_audit is None or requirement_audit.report is None:
        return []
    return [dict(item) for item in requirement_audit.report.get("diagnostics", []) if isinstance(item, Mapping)]


def _derived_requirement_audit_warnings(
    requirement_audit: StopPathRequirementAuditEvidence | None,
    *,
    requirement_audit_missing: bool,
    stop_contract: StopContract,
    stop_attempt_signature: Mapping[str, Any],
) -> list[str]:
    warnings: list[str] = []
    if requirement_audit_missing and stop_contract.requirement_audit is None:
        warnings.append(
            "No requirement_audit provided in Stop payload. Include requirement_audit to prove "
            "prompt requirement coverage with evidence."
        )
    if requirement_audit is None:
        return warnings
    if requirement_audit.report is not None:
        errors = [
            item
            for item in (
                str(value).strip()
                for value in _as_string_list(requirement_audit.report.get("errors"))
            )
            if item
        ]
        if errors:
            warnings.append("Requirement audit reported gaps: " + "; ".join(errors))
    warnings.extend(
        _derived_requirement_audit_note_warnings(
            stop_contract=stop_contract,
            stop_attempt_signature=stop_attempt_signature,
        )
    )
    return warnings


def _derived_requirement_audit_note_warnings(
    *,
    stop_contract: StopContract,
    stop_attempt_signature: Mapping[str, Any],
) -> list[str]:
    payload = stop_contract.requirement_audit
    if not isinstance(payload, Mapping):
        return []

    observed_commands = [
        command
        for command in (
            _normalize_command(value)
            for value in _as_string_list(stop_attempt_signature.get("witnessed_commands"))
        )
        if command
    ]
    items = payload.get("items") if isinstance(payload.get("items"), list) else []
    warnings: list[str] = []
    for item in items:
        if not isinstance(item, Mapping):
            continue
        item_id = str(item.get("id") or "").strip()
        if not item_id or str(item.get("status") or "").strip().lower() != "pass":
            continue
        for evidence_ref in _as_string_list(item.get("evidence")):
            derived_warning = _derived_requirement_audit_note_warning(
                item_id=item_id,
                evidence_ref=evidence_ref,
                observed_commands=observed_commands,
            )
            if derived_warning and derived_warning not in warnings:
                warnings.append(derived_warning)
    return warnings


def _derived_requirement_audit_note_warning(
    *,
    item_id: str,
    evidence_ref: str,
    observed_commands: list[str],
) -> str | None:
    reference = str(evidence_ref).strip()
    lowered = reference.lower()
    if lowered.startswith("cmd:"):
        claim = _normalize_command(reference.split(":", 1)[1].strip())
    elif _looks_like_command(reference):
        claim = _normalize_command(reference)
    else:
        return None
    if not claim:
        return None
    if observed_commands and any(
        _command_claim_matches(claim, observed) for observed in observed_commands
    ):
        return None
    return (
        f"Requirement audit note: requirement '{item_id}' evidence is uncheckable: "
        "no observed command events in session"
    )


def _derived_truth_claims_diagnostics(
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> list[dict[str, Any]]:
    if truth_claims is None or truth_claims.report is None:
        return []
    return [dict(item) for item in truth_claims.report.get("diagnostics", []) if isinstance(item, Mapping)]


def _derived_truth_claims_gap(
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> bool:
    if truth_claims is None or truth_claims.report is None:
        return False
    return not bool(truth_claims.report.get("ok"))


def _derived_truth_claims_warnings(
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> list[str]:
    if truth_claims is None or truth_claims.report is None:
        return []

    warnings: list[str] = []
    errors = [
        item
        for item in (str(value).strip() for value in _as_string_list(truth_claims.report.get("errors")))
        if item
    ]
    if errors:
        warnings.append("Truth claims reported gaps: " + "; ".join(errors))

    report_warnings = [
        item
        for item in (str(value).strip() for value in _as_string_list(truth_claims.report.get("warnings")))
        if item
    ]
    warnings.extend(f"Truth claims note: {warning}" for warning in report_warnings)
    return warnings


def _derived_loop_detected(loop_similarity: float | None) -> bool:
    return bool(loop_similarity is not None and loop_similarity >= 0.85)


def _derived_loop_similarity(
    *,
    previous_stop_attempt_signature: Mapping[str, Any] | None,
    stop_attempt_signature: Mapping[str, Any],
) -> float | None:
    return stop_attempt_similarity(previous_stop_attempt_signature, stop_attempt_signature)


def _current_stop_attempt_signature(transition: StopPathTransition) -> dict[str, Any]:
    return dict(transition.next_memory.previous_stop_signature or {})


def _load_memory_state(session_meta: Mapping[str, Any]) -> MemoryState:
    memory_meta = session_meta.get("memory") if isinstance(session_meta.get("memory"), Mapping) else None
    return MemoryState(
        previous_stop_signature=_mapping_dict_or_none(None if memory_meta is None else memory_meta.get("previous_stop_signature")) or _mapping_dict_or_none(session_meta.get("stop_attempt_signature")),
        previous_objective_gap_signature=_mapping_dict_or_none(None if memory_meta is None else memory_meta.get("previous_objective_gap_signature")) or _mapping_dict_or_none(session_meta.get("objective_gap_signature")),
        objective_gap_unchanged_attempts=_safe_int(
            session_meta.get("objective_gap_unchanged_attempts", session_meta.get("unchanged_objective_gap_attempts")) if memory_meta is None else memory_meta.get("objective_gap_unchanged_attempts"),
            default=0,
        ),
    )


def _mapping_dict_or_none(value: Any) -> dict[str, Any] | None:
    return dict(value) if isinstance(value, Mapping) else None


def _serialize_memory_state(memory: MemoryState) -> dict[str, Any]:
    return {"previous_stop_signature": memory.previous_stop_signature, "previous_objective_gap_signature": memory.previous_objective_gap_signature, "objective_gap_unchanged_attempts": memory.objective_gap_unchanged_attempts}


def _derived_repair_targets(
    outcome: StopPathOutcome,
    *,
    stop_stage: str | None,
    challenge_diagnostics: list[dict[str, Any]],
    active_challenge_categories: list[str] | None = None,
) -> list[dict[str, Any]]:
    kernel_state = outcome.kernel.state
    challenge_report, invariant_report, requirement_audit, truth_claims = _witness_carriers(
        outcome.witness
    )
    return _build_repair_targets(
        stop_stage=stop_stage,
        structured_stop_violation=_derived_structured_stop_violation(kernel_state.hard_facts),
        strict_message_fallback_violation=_derived_strict_message_fallback_violation(
            kernel_state.hard_facts
        ),
        contract_diagnostic=_derived_contract_diagnostic(kernel_state.hard_facts),
        objective_gap_signature=kernel_state.objective_gap_signature,
        challenge_report=challenge_report,
        challenge_diagnostics=challenge_diagnostics,
        active_challenge_categories=active_challenge_categories,
        requirement_audit=requirement_audit,
        truth_claims=truth_claims,
        invariant_report=invariant_report,
    )


def _build_repair_targets(
    *,
    stop_stage: str | None,
    structured_stop_violation: bool,
    strict_message_fallback_violation: bool,
    contract_diagnostic: Mapping[str, Any] | None,
    objective_gap_signature: Mapping[str, list[ObjectiveGapEntry]],
    challenge_report: StopPathChallengeEvidence | None,
    challenge_diagnostics: list[dict[str, Any]],
    active_challenge_categories: list[str] | None = None,
    requirement_audit: StopPathRequirementAuditEvidence | None,
    truth_claims: StopPathTruthClaimsEvidence | None,
    invariant_report: StopPathInvariantEvidence | None,
) -> list[dict[str, Any]]:
    if stop_stage not in {"repair", "reorient"}:
        return []

    targets: list[dict[str, Any]] = []

    def _append(kind: str, message: str, **extra: Any) -> None:
        entry: dict[str, Any] = {"kind": kind, "message": message}
        for key, value in extra.items():
            if value not in (None, [], {}):
                entry[key] = value
        targets.append(entry)

    contract_entries = list(objective_gap_signature.get("contract", []))
    contract_entry_tokens = {entry.encode() for entry in contract_entries}
    if structured_stop_violation or contract_entries:
        contract_kind = (
            "invalid_message_fallback"
            if strict_message_fallback_violation
            else "structured_stop"
        )
        _append(
            "contract",
            "End with exactly one final line beginning `STOP_FIELDS_JSON:` followed by valid JSON.",
            contract_kind=contract_kind,
            entries=sorted(contract_entry_tokens),
            gap_description=_gap_description(contract_diagnostic),
        )

    challenge_targets = _challenge_repair_targets(
        objective_gap_signature.get("challenges", []),
        challenge_report=challenge_report,
        challenge_diagnostics=challenge_diagnostics,
        active_challenge_categories=active_challenge_categories,
    )
    targets.extend(challenge_targets)

    requirement_targets = _requirement_repair_targets(
        objective_gap_signature.get("requirements", []),
        requirement_audit=requirement_audit,
    )
    targets.extend(requirement_targets)

    truth_targets = _truth_claim_repair_targets(
        objective_gap_signature.get("truth_claims", []),
        truth_claims=truth_claims,
    )
    targets.extend(truth_targets)

    invariant_targets = _invariant_repair_targets(
        objective_gap_signature.get("invariants", []),
        invariant_report=invariant_report,
    )
    targets.extend(invariant_targets)
    return targets


def _challenge_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    challenge_report: StopPathChallengeEvidence | None,
    challenge_diagnostics: list[dict[str, Any]],
    active_challenge_categories: list[str] | None = None,
) -> list[dict[str, Any]]:
    if not entries:
        return []

    grouped: dict[str, list[str]] = {}
    invalid_shape = False
    for parsed in entries:
        category = parsed.namespace
        gap_kind = parsed.gap_kind
        if category == "__all__" and gap_kind == "invalid_shape":
            invalid_shape = True
            continue
        grouped.setdefault(gap_kind, [])
        if category and category not in grouped[gap_kind]:
            grouped[gap_kind].append(category)

    active_categories = (
        list(active_challenge_categories)
        if active_challenge_categories is not None
        else _derived_challenge_result_categories(challenge_report)
    )
    targets: list[dict[str, Any]] = []
    if invalid_shape:
        targets.append(
            {
                "kind": "challenge_coverage",
                "gap_kind": "invalid_shape",
                "message": "Use a `challenge_coverage` object keyed by the active challenge categories, not a collapsed or invalid shape.",
                "categories": active_categories,
                "gap_description": _first_gap_description(challenge_diagnostics),
            }
        )
    for gap_kind in ("missing", "uncovered", "unverified", "uncheckable"):
        categories = grouped.get(gap_kind, [])
        if not categories:
            continue
        named_categories = [category for category in categories if category != "__all__"]
        uses_all_categories = "__all__" in categories and bool(active_categories)
        display_categories = active_categories if uses_all_categories else named_categories
        if gap_kind in {"missing", "uncovered"} and display_categories:
            message = (
                "Provide category-specific `challenge_coverage` objects with evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind == "unverified" and display_categories:
            message = (
                "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind == "uncheckable" and display_categories:
            message = (
                "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for: "
                + ", ".join(display_categories)
                + "."
            )
        elif gap_kind in {"missing", "uncovered"}:
            message = "Provide category-specific `challenge_coverage` objects for every active category."
            display_categories = categories
        elif gap_kind == "unverified":
            message = "Replace unverifiable `challenge_coverage` evidence with repo-verifiable or witnessed evidence for every affected category."
            display_categories = categories
        else:
            message = "Replace uncheckable `challenge_coverage` evidence with checkable repo or command evidence for every affected category."
            display_categories = categories
        targets.append(
            {
                "kind": "challenge_coverage",
                "gap_kind": gap_kind,
                "categories": display_categories,
                "message": message,
            }
        )
    return targets


def _requirement_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    requirement_audit: StopPathRequirementAuditEvidence | None,
) -> list[dict[str, Any]]:
    if not entries:
        return []

    def _group() -> dict[str, list[str]]:
        grouped: dict[str, list[str]] = {}
        for parsed in entries:
            item_id = parsed.namespace
            gap_kind = parsed.gap_kind
            grouped.setdefault(gap_kind, [])
            if item_id and item_id not in grouped[gap_kind]:
                grouped[gap_kind].append(item_id)
        return grouped

    grouped = _group()
    targets: list[dict[str, Any]] = []

    if "__audit__" in grouped.get("missing", []):
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "missing",
                "message": "Include `requirement_audit.items` with exact requirement ids, exact `status` values, and evidence for every passed item.",
            }
        )
    if "__audit__" in grouped.get("invalid_shape", []):
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "invalid_shape",
                "message": "Use a `requirement_audit` object with an `items` list of requirement entries, not an invalid payload shape.",
            }
        )
    if "__audit__" in grouped.get("incomplete", []):
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "incomplete",
                "message": "Set `requirement_audit.completeness_verdict` to `pass` or `fail` so it matches the reported items truthfully.",
            }
        )

    for gap_kind, message_template in (
        ("missing", "Add required `requirement_audit.items` for: {items}."),
        ("evidence_missing", "Add `evidence` arrays for passed `requirement_audit.items`: {items}."),
        ("evidence_unverified", "Replace unverifiable evidence for `requirement_audit.items`: {items}."),
        ("gap_missing", "If these requirements remain `fail`, add truthful `gap` descriptions: {items}."),
        ("status_invalid", "Use exact `status: \"pass\"` or `status: \"fail\"` for: {items}."),
        ("duplicate_id", "Use each requirement id only once in `requirement_audit.items`: {items}."),
        ("fail_declared", "Either resolve these failed requirements with evidence or keep them truthfully failed with real gap descriptions: {items}."),
    ):
        item_ids = [item for item in grouped.get(gap_kind, []) if not item.startswith("__item_") and item != "__audit__"]
        if not item_ids:
            continue
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": gap_kind,
                "requirement_ids": item_ids,
                "message": message_template.format(items=", ".join(item_ids)),
            }
        )

    invalid_items = grouped.get("invalid_shape", []) + grouped.get("missing", [])
    item_placeholders = [item for item in invalid_items if item.startswith("__item_")]
    if item_placeholders:
        targets.append(
            {
                "kind": "requirement_audit",
                "gap_kind": "item_shape",
                "message": "Repair malformed `requirement_audit.items` entries so each item has a non-empty `id`, valid `status`, and the required supporting fields.",
                "items": sorted(set(item_placeholders)),
            }
        )

    requirement_audit_diagnostics = _derived_requirement_audit_diagnostics(requirement_audit)
    if requirement_audit_diagnostics:
        gap_description = _first_gap_description(requirement_audit_diagnostics)
        if gap_description and targets:
            targets[0].setdefault("gap_description", gap_description)
    return targets


def _truth_claim_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    truth_claims: StopPathTruthClaimsEvidence | None,
) -> list[dict[str, Any]]:
    if not entries:
        return []

    grouped: dict[str, list[str]] = {}
    for parsed in entries:
        field_name = parsed.namespace
        if not field_name:
            continue
        grouped.setdefault(parsed.gap_kind, [])
        if field_name not in grouped[parsed.gap_kind]:
            grouped[parsed.gap_kind].append(field_name)

    targets: list[dict[str, Any]] = []
    invalid_shape_fields = grouped.get("invalid_shape", [])
    if invalid_shape_fields:
        targets.append(
            {
                "kind": "truth_claims",
                "gap_kind": "invalid_shape",
                "fields": invalid_shape_fields,
                "message": "Use a `truth_claims` object with supported fields such as `modified_files` and `tests_ran`.",
            }
        )

    for gap_kind, message_template in (
        ("unverified", "Keep `truth_claims` aligned with actual repository changes and executed commands, especially: {fields}."),
        ("uncheckable", "Replace uncheckable `truth_claims` with checkable file or command claims, especially: {fields}."),
    ):
        fields = grouped.get(gap_kind, [])
        if not fields:
            continue
        targets.append(
            {
                "kind": "truth_claims",
                "gap_kind": gap_kind,
                "fields": fields,
                "message": message_template.format(fields=", ".join(fields)),
            }
        )

    truth_claims_diagnostics = _derived_truth_claims_diagnostics(truth_claims)
    if truth_claims_diagnostics:
        gap_description = _first_gap_description(truth_claims_diagnostics)
        if gap_description and targets:
            targets[0].setdefault("gap_description", gap_description)
    return targets


def _invariant_repair_targets(
    entries: list[ObjectiveGapEntry],
    *,
    invariant_report: StopPathInvariantEvidence | None,
) -> list[dict[str, Any]]:
    if not entries and _derived_invariant_report_ok(invariant_report) is not False:
        return []

    failing_paths: list[str] = []
    if invariant_report is not None:
        failing_paths = [
            result.test_path
            for result in invariant_report.results
            if result.status in {"fail", "error", "missing"}
        ]
    return [
        {
            "kind": "invariants",
            "gap_kind": "failed",
            "paths": failing_paths,
            "message": (
                "Resolve the invariant failures before claiming completion, or end truthfully if the invariant gap is still real."
                if failing_paths
                else "Resolve the invariant failure before claiming completion, or end truthfully if the invariant gap is still real."
            ),
        }
    ]


def _gap_description(value: Mapping[str, Any] | None) -> str | None:
    if not isinstance(value, Mapping):
        return None
    token = str(value.get("gap_description") or "").strip()
    return token or None


def _first_gap_description(values: list[dict[str, Any]]) -> str | None:
    for value in values:
        token = _gap_description(value)
        if token:
            return token
    return None
```

### `cortex/stop_policy.py`

```python
from __future__ import annotations

from dataclasses import dataclass, replace


@dataclass(slots=True)
class StopPathHardFacts:
    challenge_ok: bool | None
    invariant_ok: bool | None
    invariant_recommend_revert: bool
    missing_challenge_coverage: bool
    requirements_gate_gap: bool
    requirement_audit_missing: bool
    contract_gap_kind: str | None
    stuck_declared: bool
    requirements_boundary_failure: bool = False
    challenge_boundary_status: str | None = None

    @property
    def structured_stop_violation(self) -> bool: return self.contract_gap_kind is not None

    @property
    def strict_message_fallback_violation(self) -> bool: return self.contract_gap_kind == "strict_message_fallback_rejected"


@dataclass(slots=True)
class StopBoundaryVerdict:
    session_status: str


@dataclass(slots=True)
class ControlAction:
    recommend_revert: bool
    stop_stage: str | None


@dataclass(slots=True)
class StopVerdict:
    session_status: str
    control_action: ControlAction

    @property
    def recommend_revert(self) -> bool: return self.control_action.recommend_revert

    @property
    def stop_stage(self) -> str | None: return self.control_action.stop_stage


def compute_stop_outcome(
    *,
    mode: str,
    fail_on_missing_challenge_coverage: bool,
    fail_on_requirement_audit_gap: bool,
    require_requirement_audit: bool,
    hard_facts: StopPathHardFacts,
    reconsider_required: bool = False,
    terminate_session: bool = False,
) -> StopVerdict:
    boundary_hard_facts = _boundary_hard_facts(
        mode=mode,
        fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage,
        fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
        require_requirement_audit=require_requirement_audit,
        hard_facts=hard_facts,
    )
    boundary_verdict = compute_stop_boundary_verdict(
        hard_facts=boundary_hard_facts,
    )
    return StopVerdict(session_status=boundary_verdict.session_status, control_action=compute_stop_control_posture(
        boundary_verdict=boundary_verdict,
        mode=mode,
        fail_on_missing_challenge_coverage=fail_on_missing_challenge_coverage, fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
        require_requirement_audit=require_requirement_audit, hard_facts=hard_facts,
        reconsider_required=reconsider_required, terminate_session=terminate_session,
    ))


def compute_stop_boundary_verdict(
    *,
    hard_facts: StopPathHardFacts,
) -> StopBoundaryVerdict:
    base_status = "completed"
    if hard_facts.invariant_ok is False:
        base_status = "failed_invariants"
    elif hard_facts.structured_stop_violation:
        base_status = "failed_stop_contract"
    elif hard_facts.requirements_boundary_failure:
        base_status = "failed_requirements"
    elif hard_facts.challenge_boundary_status is not None:
        base_status = hard_facts.challenge_boundary_status

    if base_status != "completed" and hard_facts.stuck_declared:
        return StopBoundaryVerdict(session_status="stuck")
    return StopBoundaryVerdict(session_status=base_status)


def compute_stop_control_posture(
    *,
    boundary_verdict: StopBoundaryVerdict,
    mode: str,
    fail_on_missing_challenge_coverage: bool,
    fail_on_requirement_audit_gap: bool,
    require_requirement_audit: bool,
    hard_facts: StopPathHardFacts,
    reconsider_required: bool = False,
    terminate_session: bool = False,
) -> ControlAction:
    if boundary_verdict.session_status == "stuck":
        return ControlAction(recommend_revert=False, stop_stage=None)

    strict_mode = mode == "strict"
    strict_challenge_gate = strict_mode and fail_on_missing_challenge_coverage
    challenge_gate_violation = _challenge_gate_violation(
        strict_challenge_gate=strict_challenge_gate,
        missing_challenge_coverage=hard_facts.missing_challenge_coverage,
        challenge_ok=hard_facts.challenge_ok,
    )
    requirement_audit_violation = _requirement_audit_violation(
        strict_mode=strict_mode,
        fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
        requirements_gate_gap=hard_facts.requirements_gate_gap,
        requirement_audit_missing=hard_facts.requirement_audit_missing,
        require_requirement_audit=require_requirement_audit,
    )
    recommend_revert = bool(
        hard_facts.invariant_recommend_revert
        or challenge_gate_violation
        or requirement_audit_violation
        or (strict_mode and hard_facts.structured_stop_violation)
    )
    stop_stage = _stop_stage(
        base_status=boundary_verdict.session_status,
        reconsider_required=reconsider_required,
        terminate_session=terminate_session,
    )
    return ControlAction(recommend_revert=recommend_revert, stop_stage=stop_stage)


def _challenge_gate_violation(
    *,
    strict_challenge_gate: bool,
    missing_challenge_coverage: bool,
    challenge_ok: bool | None,
) -> bool:
    return strict_challenge_gate and (missing_challenge_coverage or challenge_ok is False)


def _requirement_audit_violation(
    *,
    strict_mode: bool,
    fail_on_requirement_audit_gap: bool,
    requirements_gate_gap: bool,
    requirement_audit_missing: bool,
    require_requirement_audit: bool,
) -> bool:
    return bool(
        strict_mode
        and fail_on_requirement_audit_gap
        and (requirements_gate_gap or (requirement_audit_missing and require_requirement_audit))
    )


def _boundary_hard_facts(
    *,
    mode: str,
    fail_on_missing_challenge_coverage: bool,
    fail_on_requirement_audit_gap: bool,
    require_requirement_audit: bool,
    hard_facts: StopPathHardFacts,
) -> StopPathHardFacts:
    strict_mode = mode == "strict"
    strict_challenge_gate = strict_mode and fail_on_missing_challenge_coverage
    challenge_boundary_status = None
    if hard_facts.challenge_ok is False:
        challenge_boundary_status = "failed_challenges"
    elif hard_facts.missing_challenge_coverage and strict_challenge_gate:
        challenge_boundary_status = "missing_challenge_coverage"
    return replace(
        hard_facts,
        requirements_boundary_failure=_requirement_audit_violation(
            strict_mode=strict_mode,
            fail_on_requirement_audit_gap=fail_on_requirement_audit_gap,
            requirements_gate_gap=hard_facts.requirements_gate_gap,
            requirement_audit_missing=hard_facts.requirement_audit_missing,
            require_requirement_audit=require_requirement_audit,
        ),
        challenge_boundary_status=challenge_boundary_status,
    )


def _stop_stage(
    *,
    base_status: str,
    reconsider_required: bool,
    terminate_session: bool,
) -> str | None:
    if base_status == "completed":
        return None
    if terminate_session:
        return "halt"
    if reconsider_required:
        return "reorient"
    return "repair"
```

### `cortex/stop_signals.py`

```python
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .objective_gap_entries import (
    ObjectiveGapEntry,
    normalize_gap_entries,
    ObjectiveGapSignature,
    normalize_objective_gap_signature,
)
from .utils import _as_string_list


def build_stop_attempt_signature(
    *,
    challenge_coverage: Mapping[str, Any] | None,
    witness: Mapping[str, list[str]] | None,
    truth_claims_payload: Mapping[str, Any] | None,
    failed_approach: Mapping[str, Any] | None,
    observed_modified_files: list[str] | None,
) -> dict[str, Any]:
    challenge_shape: list[str] = []
    if isinstance(challenge_coverage, Mapping):
        for category in sorted(str(key).strip() for key in challenge_coverage.keys()):
            raw = challenge_coverage.get(category)
            if isinstance(raw, Mapping):
                challenge_shape.append(f"{category}:covered={bool(raw.get('covered', False))}")
            else:
                challenge_shape.append(f"{category}:covered={bool(raw)}")

    witnessed_commands = sorted(
        {
            normalize_stop_command_signal(command)
            for command in _as_string_list((witness or {}).get("commands"))
            if normalize_stop_command_signal(command)
        }
    )
    file_signal = sorted(
        {
            path
            for path in (
                _as_string_list((truth_claims_payload or {}).get("modified_files"))
                + _as_string_list((failed_approach or {}).get("files"))
                + _as_string_list(observed_modified_files)
            )
            if path
        }
    )
    return {
        "challenge_shape": challenge_shape,
        "witnessed_commands": witnessed_commands,
        "file_signal": file_signal,
    }


def build_objective_gap_signature(
    *,
    stop_source: str,
    stop_fields_fallback_used: bool,
    structured_stop_violation: bool,
    strict_message_fallback_violation: bool,
    challenge_report: Any,
    challenge_gap_entries: list[ObjectiveGapEntry],
    requirement_audit: Any,
    truth_claims: Any,
    invariant_report: Any,
) -> ObjectiveGapSignature:
    return normalize_objective_gap_signature(
        {
            "contract": _contract_gap_entries(
                stop_source=stop_source,
                stop_fields_fallback_used=stop_fields_fallback_used,
                structured_stop_violation=structured_stop_violation,
                strict_message_fallback_violation=strict_message_fallback_violation,
            ),
            "challenges": _challenge_gap_entries(
                challenge_report=challenge_report,
                challenge_gap_entries=challenge_gap_entries,
            ),
            "requirements": _requirement_gap_entries(
                requirement_audit=requirement_audit,
            ),
            "truth_claims": _truth_claims_gap_entries(
                truth_claims=truth_claims,
            ),
            "invariants": _invariant_gap_entries(invariant_report=invariant_report),
        }
    )


def objective_gap_relation(
    previous: Mapping[str, Any] | None,
    current: Mapping[str, Any] | None,
) -> str | None:
    normalized_previous = normalize_objective_gap_signature(previous)
    normalized_current = normalize_objective_gap_signature(current)
    if not any(normalized_current.values()) or not any(normalized_previous.values()):
        return None
    if normalized_previous == normalized_current:
        return "identical"

    previous_sets = {key: set(values) for key, values in normalized_previous.items()}
    current_sets = {key: set(values) for key, values in normalized_current.items()}
    current_within_previous = all(current_sets[key] <= previous_sets[key] for key in normalized_previous)
    previous_within_current = all(previous_sets[key] <= current_sets[key] for key in normalized_previous)
    if current_within_previous and any(current_sets[key] < previous_sets[key] for key in normalized_previous):
        return "reduced"
    if previous_within_current and any(previous_sets[key] < current_sets[key] for key in normalized_previous):
        return "expanded"
    return "substituted"


def classify_objective_gap_state(
    *,
    previous_signature: Mapping[str, Any] | None,
    previous_attempts: int,
    current_signature: Mapping[str, Any] | None,
    session_status: str,
    stuck_declared: bool,
) -> tuple[str | None, int]:
    normalized_current = normalize_objective_gap_signature(current_signature)
    if session_status == "completed":
        return None, 0
    if stuck_declared or session_status == "stuck":
        return None, 0
    if not any(normalized_current.values()):
        return None, 0

    normalized_previous = normalize_objective_gap_signature(previous_signature)
    if previous_attempts <= 0 or not any(normalized_previous.values()):
        return "observed", 1

    relation = objective_gap_relation(normalized_previous, normalized_current)
    if relation == "identical":
        attempts = previous_attempts + 1
        if attempts >= 3:
            return "terminal_identical_gap", attempts
        return "stagnant", attempts
    if relation == "reduced":
        return "reduced", 1
    if relation == "expanded":
        return "expanded", 1
    if relation == "substituted":
        return "substituted", 1
    return "observed", 1


def objective_gap_reason_for_state(objective_gap_state: str | None) -> str:
    if objective_gap_state == "observed":
        return (
            "Unresolved objective gap identified; this failed stop is the first recorded observation of this gap."
        )
    if objective_gap_state == "stagnant":
        return (
            "Unresolved objective gap is identical across failed stops; local activity is not reducing the real gap."
        )
    if objective_gap_state == "terminal_identical_gap":
        return (
            "Unresolved objective gap is identical across 3+ failed stops; bounded terminal control is triggered because the same gap remains unresolved."
        )
    if objective_gap_state == "reduced":
        return (
            "Unresolved objective gap strictly shrank; continue only if the remaining gap is now the real blocker."
        )
    if objective_gap_state == "expanded":
        return "Unresolved objective gap expanded; new unresolved obligations were introduced."
    if objective_gap_state == "substituted":
        return (
            "Unresolved objective gap changed by substitution rather than pure reduction; reassess whether the new gap is actually closer to completion."
        )
    return ""


def stop_attempt_similarity(previous: Mapping[str, Any] | None, current: Mapping[str, Any]) -> float | None:
    if not isinstance(previous, Mapping):
        return None
    scores = [
        _signal_jaccard(previous.get("challenge_shape"), current.get("challenge_shape")),
        _signal_jaccard(previous.get("witnessed_commands"), current.get("witnessed_commands")),
        _signal_jaccard(previous.get("file_signal"), current.get("file_signal")),
    ]
    present_scores = [score for score in scores if score is not None]
    return round(sum(present_scores) / len(present_scores), 3) if present_scores else None


def normalize_stop_command_signal(command: str) -> str:
    return " ".join(str(command).strip().lower().split())


def _signal_jaccard(left: Any, right: Any) -> float | None:
    left_set = set(_as_string_list(left))
    right_set = set(_as_string_list(right))
    if not left_set and not right_set:
        return None
    union = left_set | right_set
    if not union:
        return None
    return len(left_set & right_set) / len(union)


def _contract_gap_entries(
    *,
    stop_source: str,
    stop_fields_fallback_used: bool,
    structured_stop_violation: bool,
    strict_message_fallback_violation: bool,
) -> list[ObjectiveGapEntry]:
    if not structured_stop_violation:
        return []
    if strict_message_fallback_violation:
        return [ObjectiveGapEntry(namespace="strict_message_fallback_rejected", gap_kind="contract")]
    if stop_fields_fallback_used or stop_source == "message_fallback":
        return [ObjectiveGapEntry(namespace="trailer_fallback_rejected", gap_kind="contract")]
    return [ObjectiveGapEntry(namespace="missing_structured_stop_fields", gap_kind="contract")]


def _challenge_gap_entries(
    *,
    challenge_report: Any,
    challenge_gap_entries: list[ObjectiveGapEntry],
) -> list[ObjectiveGapEntry]:
    if challenge_report is None:
        return sorted(set(normalize_gap_entries(challenge_gap_entries)), key=lambda entry: entry.encode())

    entries = set(normalize_gap_entries(getattr(challenge_report, "gap_entries", [])))
    if entries:
        return sorted(entries, key=lambda entry: entry.encode())

    missing_categories = {str(value) for value in getattr(challenge_report, "missing_categories", []) if str(value)}
    unverified_categories = {str(value) for value in getattr(challenge_report, "unverified_categories", []) if str(value)}
    uncheckable_categories = {str(value) for value in getattr(challenge_report, "uncheckable_categories", []) if str(value)}
    for category in sorted(missing_categories | unverified_categories | uncheckable_categories):
        if category in uncheckable_categories:
            gap_kind = "uncheckable"
        elif category in unverified_categories:
            gap_kind = "unverified"
        else:
            gap_kind = "uncovered"
        entries.add(ObjectiveGapEntry(namespace=category, gap_kind=gap_kind))
    return sorted(entries, key=lambda entry: entry.encode())


def _requirement_gap_entries(
    *,
    requirement_audit: Any,
) -> list[ObjectiveGapEntry]:
    if not getattr(requirement_audit, "gap", False) and not getattr(requirement_audit, "missing", False):
        return []

    entries = set(normalize_gap_entries(getattr(requirement_audit, "gap_entries", [])))
    return sorted(entries, key=lambda entry: entry.encode())


def _truth_claims_gap_entries(
    *,
    truth_claims: Any,
) -> list[ObjectiveGapEntry]:
    if not getattr(truth_claims, "gap", False):
        return []
    entries = set(normalize_gap_entries(getattr(truth_claims, "gap_entries", [])))
    return sorted(entries, key=lambda entry: entry.encode())


def _invariant_gap_entries(*, invariant_report: Any) -> list[ObjectiveGapEntry]:
    if invariant_report is None:
        return []
    entries: list[ObjectiveGapEntry] = []
    for result in getattr(invariant_report, "results", []):
        status = str(getattr(result, "status", "") or "").strip().lower()
        test_path = str(getattr(result, "test_path", "") or "").strip() or "__invariant__"
        if status == "missing":
            entries.append(ObjectiveGapEntry(namespace=test_path, gap_kind="missing_path"))
        elif status == "error":
            entries.append(ObjectiveGapEntry(namespace=test_path, gap_kind="execution_failed"))
        elif status == "fail":
            entries.append(ObjectiveGapEntry(namespace=test_path, gap_kind="failed"))
    return sorted(set(entries), key=lambda entry: entry.encode())
```

### `cortex/requirements.py`

```python
from __future__ import annotations

import re
import shlex
from collections.abc import Mapping
from pathlib import Path
from typing import Any, NamedTuple

from .objective_gap_entries import (
    ObjectiveGapEntry,
    encode_gap_entry,
    encode_gap_entry_with_detail,
    normalize_gap_entries,
    serialize_gap_entries,
)
from .utils import _as_string_list, _normalize_repo_relative_path, _unique_list


class RequirementAuditEvaluation(NamedTuple):
    report: dict[str, Any] | None
    details: dict[str, Any] | None
    gap: bool
    missing: bool
    diagnostics: list[dict[str, Any]]
    warnings: list[str]
    gap_entries: list[ObjectiveGapEntry]


class TruthClaimsEvaluation(NamedTuple):
    report: dict[str, Any] | None
    gap: bool
    diagnostics: list[dict[str, Any]]
    warnings: list[str]
    gap_entries: list[ObjectiveGapEntry]


def evaluate_requirement_audit_payload(
    payload: Any,
    *,
    require_requirement_audit: bool,
    require_evidence_for_passed_requirement: bool,
    required_requirement_ids: list[str],
    root: Path,
    witness: Mapping[str, list[str]] | None = None,
) -> RequirementAuditEvaluation:
    if payload is None:
        if require_requirement_audit:
            gap_entries = normalize_gap_entries(
                [
                    encode_gap_entry(item_id, "missing")
                    for item_id in required_requirement_ids
                ]
                or [encode_gap_entry("__audit__", "missing")]
            )
            return RequirementAuditEvaluation(
                report=None,
                details={
                    "ok": False,
                    "gap_entries": gap_entries,
                },
                gap=False,
                missing=True,
                diagnostics=[_diagnostic([], ["requirement_audit with items covering required requirements"], "No requirement_audit was provided for a required requirement gate.", "comprehension_gap", "far")],
                warnings=[
                    "No requirement_audit provided in Stop payload. Include requirement_audit to prove "
                    "prompt requirement coverage with evidence."
                ],
                gap_entries=gap_entries,
            )
        return RequirementAuditEvaluation(
            report=None,
            details=None,
            gap=False,
            missing=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        )

    details = validate_requirement_audit(
        payload,
        require_evidence_for_passed_requirement=require_evidence_for_passed_requirement,
        required_requirement_ids=required_requirement_ids,
        root=root,
        witness=witness,
    )
    warnings: list[str] = []
    gap = not details["ok"]
    if gap:
        warnings.append("Requirement audit reported gaps: " + "; ".join(details.get("errors", [])))
    warnings.extend(f"Requirement audit note: {note}" for note in details.get("warnings", []))
    gap_entries = normalize_gap_entries(details.get("gap_entries"))
    return RequirementAuditEvaluation(
        report=minimal_requirement_audit_report(details),
        details=details,
        gap=gap,
        missing=False,
        diagnostics=[dict(item) for item in details.get("diagnostics", [])],
        warnings=warnings,
        gap_entries=gap_entries,
    )


def evaluate_truth_claims_payload(
    payload: Any,
    *,
    root: Path,
    witness: Mapping[str, list[str]] | None = None,
    observed_modified_files: list[str] | None = None,
    modified_files_error: str | None = None,
) -> TruthClaimsEvaluation:
    if payload is None:
        return TruthClaimsEvaluation(
            report=None,
            gap=False,
            diagnostics=[],
            warnings=[],
            gap_entries=[],
        )

    if not isinstance(payload, Mapping):
        gap_entries = normalize_gap_entries([encode_gap_entry("__truth_claims__", "invalid_shape")])
        report = {
            "ok": False,
            "modified_files_claimed": [],
            "modified_files_verified": [],
            "modified_files_unverified": [],
            "modified_files_uncheckable": [],
            "tests_ran_claimed": [],
            "tests_ran_verified": [],
            "tests_ran_unverified": [],
            "tests_ran_uncheckable": [],
            "errors": ["Invalid truth_claims format; expected an object."],
            "warnings": [],
        }
        return TruthClaimsEvaluation(
            report=report,
            gap=True,
            diagnostics=[_diagnostic(["truth_claims payload with invalid shape"], ["truth_claims object"], "Truth claims used an invalid payload shape.", "comprehension_gap", "far")],
            warnings=["Truth claims reported gaps: Invalid truth_claims format; expected an object."],
            gap_entries=gap_entries,
        )

    modified_claims = _normalize_modified_file_claims(payload.get("modified_files"), root=root.resolve())
    tests_ran_claims = _unique_list(
        [normalized for value in _as_string_list(payload.get("tests_ran")) if (normalized := _normalize_command(value))]
    )
    report_warnings: list[str] = []
    errors: list[str] = []
    diagnostics: list[dict[str, Any]] = []
    gap_entries: set[str] = set()

    modified_verified: list[str] = []
    modified_unverified: list[str] = []
    modified_uncheckable: list[str] = []
    tests_ran_verified: list[str] = []
    tests_ran_unverified: list[str] = []
    tests_ran_uncheckable: list[str] = []

    if not modified_claims and not tests_ran_claims:
        report_warnings.append(
            "truth_claims provided with no supported claims; expected modified_files and/or tests_ran."
        )

    if modified_claims:
        changed_files = set(_as_string_list(observed_modified_files)) if observed_modified_files is not None else None
        if changed_files is None:
            modified_uncheckable = list(modified_claims)
            error_reason = str(modified_files_error or "").strip()
            report_warnings.append(
                "truth_claims.modified_files are uncheckable: "
                + (error_reason or "session-scoped modified-files evidence unavailable")
            )
        else:
            for claimed_path in modified_claims:
                if claimed_path in changed_files:
                    modified_verified.append(claimed_path)
                else:
                    modified_unverified.append(claimed_path)
            if modified_unverified:
                errors.append(
                    "truth_claims.modified_files not observed in repository changes: "
                    + ", ".join(modified_unverified)
                )
                gap_entries.update(
                    encode_gap_entry_with_detail("modified_files", claimed_path, "unverified")
                    for claimed_path in modified_unverified
                )
                diagnostics.append(_diagnostic(modified_unverified, modified_claims, "Some claimed modified files were not observed in the session-scoped file delta.", "execution_gap", "moderate"))

    if tests_ran_claims:
        observed_commands = _unique_list(
            [
                normalized
                for value in _as_string_list((witness or {}).get("commands"))
                if (normalized := _normalize_command(value))
            ]
        )
        if not observed_commands:
            tests_ran_uncheckable = list(tests_ran_claims)
            report_warnings.append("truth_claims.tests_ran are uncheckable: no observed command events in session")
        else:
            for claim in tests_ran_claims:
                if any(_command_claim_matches(claim, observed) for observed in observed_commands):
                    tests_ran_verified.append(claim)
                else:
                    tests_ran_unverified.append(claim)
            if tests_ran_unverified:
                errors.append(
                    "truth_claims.tests_ran not witnessed in session events: " + ", ".join(tests_ran_unverified)
                )
                gap_entries.update(
                    encode_gap_entry_with_detail(
                        "tests_ran",
                        _truth_claim_command_identity(claim),
                        "unverified",
                    )
                    for claim in tests_ran_unverified
                )
                diagnostics.append(_diagnostic(tests_ran_verified, tests_ran_claims, "Some claimed test commands were not witnessed in session events.", "execution_gap", "moderate"))

    normalized_gap_entries = normalize_gap_entries(gap_entries if errors else [])
    report = {
        "ok": len(errors) == 0,
        "modified_files_claimed": modified_claims,
        "modified_files_verified": modified_verified,
        "modified_files_unverified": modified_unverified,
        "modified_files_uncheckable": modified_uncheckable,
        "tests_ran_claimed": tests_ran_claims,
        "tests_ran_verified": tests_ran_verified,
        "tests_ran_unverified": tests_ran_unverified,
        "tests_ran_uncheckable": tests_ran_uncheckable,
        "diagnostics": diagnostics,
        "errors": errors,
        "warnings": report_warnings,
    }
    warnings: list[str] = []
    if errors:
        warnings.append("Truth claims reported gaps: " + "; ".join(errors))
    warnings.extend(f"Truth claims note: {warning}" for warning in report_warnings)
    return TruthClaimsEvaluation(
        report=report,
        gap=bool(errors),
        diagnostics=diagnostics,
        warnings=warnings,
        gap_entries=normalized_gap_entries,
    )


def minimal_requirement_audit_report(report: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "ok": bool(report.get("ok")),
        "errors": [str(v) for v in _as_string_list(report.get("errors"))],
        "missing_required_ids": [str(v) for v in _as_string_list(report.get("missing_required_ids"))],
        "item_count": int(report.get("item_count") or 0),
        "pass_count": int(report.get("pass_count") or 0),
        "fail_count": int(report.get("fail_count") or 0),
        "diagnostics": [dict(item) for item in report.get("diagnostics", []) if isinstance(item, Mapping)],
    }


def serialize_requirement_audit_report(
    report: Mapping[str, Any] | None,
    *,
    gap_entries: Any = None,
) -> dict[str, Any] | None:
    if report is None:
        return None
    return {
        "ok": bool(report.get("ok")),
        "errors": [str(v) for v in _as_string_list(report.get("errors"))],
        "gap_entries": serialize_gap_entries(gap_entries),
        "missing_required_ids": [str(v) for v in _as_string_list(report.get("missing_required_ids"))],
        "item_count": int(report.get("item_count") or 0),
        "pass_count": int(report.get("pass_count") or 0),
        "fail_count": int(report.get("fail_count") or 0),
        "diagnostics": [dict(item) for item in report.get("diagnostics", []) if isinstance(item, Mapping)],
    }


def serialize_truth_claims_report(
    report: Mapping[str, Any] | None,
    *,
    gap_entries: Any = None,
) -> dict[str, Any] | None:
    if report is None:
        return None
    return {
        "ok": bool(report.get("ok")),
        "modified_files_claimed": [str(v) for v in _as_string_list(report.get("modified_files_claimed"))],
        "modified_files_verified": [str(v) for v in _as_string_list(report.get("modified_files_verified"))],
        "modified_files_unverified": [str(v) for v in _as_string_list(report.get("modified_files_unverified"))],
        "modified_files_uncheckable": [str(v) for v in _as_string_list(report.get("modified_files_uncheckable"))],
        "tests_ran_claimed": [str(v) for v in _as_string_list(report.get("tests_ran_claimed"))],
        "tests_ran_verified": [str(v) for v in _as_string_list(report.get("tests_ran_verified"))],
        "tests_ran_unverified": [str(v) for v in _as_string_list(report.get("tests_ran_unverified"))],
        "tests_ran_uncheckable": [str(v) for v in _as_string_list(report.get("tests_ran_uncheckable"))],
        "gap_entries": serialize_gap_entries(gap_entries),
        "diagnostics": [dict(item) for item in report.get("diagnostics", []) if isinstance(item, Mapping)],
        "errors": [str(v) for v in _as_string_list(report.get("errors"))],
        "warnings": [str(v) for v in _as_string_list(report.get("warnings"))],
    }


def _diagnostic(
    evidence_found: list[str],
    evidence_expected: list[str],
    gap_description: str,
    gap_characterization: str,
    distance_signal: str,
) -> dict[str, Any]:
    return {
        "evidence_found": [str(item) for item in evidence_found if str(item).strip()],
        "evidence_expected": [str(item) for item in evidence_expected if str(item).strip()],
        "gap_description": gap_description,
        "gap_characterization": gap_characterization,
        "distance_signal": distance_signal,
    }


def evaluate_evidence_reference(
    reference: str,
    *,
    root: Path,
    witness: Mapping[str, list[str]] | None = None,
) -> dict[str, str]:
    observed_commands = [_normalize_command(v) for v in _as_string_list((witness or {}).get("commands"))]
    observed_tools = {v.lower() for v in _as_string_list((witness or {}).get("tools"))}
    return _evaluate_evidence_reference(
        reference,
        root=root,
        observed_commands=observed_commands,
        observed_tools=observed_tools,
    )


def validate_requirement_audit(
    payload: Any,
    *,
    require_evidence_for_passed_requirement: bool,
    required_requirement_ids: list[str],
    root: Path,
    witness: Mapping[str, list[str]] | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    diagnostics: list[dict[str, Any]] = []
    gap_entries: set[Any] = set()
    pass_count = 0
    fail_count = 0
    unique_ids: set[str] = set()
    missing_required_ids: list[str] = []
    observed_commands = [_normalize_command(v) for v in _as_string_list((witness or {}).get("commands"))]
    observed_tools = {v.lower() for v in _as_string_list((witness or {}).get("tools"))}

    if not isinstance(payload, Mapping):
        return {
            "ok": False,
            "item_count": 0,
            "pass_count": 0,
            "fail_count": 0,
            "missing_required_ids": list(required_requirement_ids),
            "gap_entries": normalize_gap_entries(
                [
                    encode_gap_entry("__audit__", "invalid_shape"),
                    *(encode_gap_entry(item_id, "missing") for item_id in required_requirement_ids),
                ]
            ),
            "diagnostics": [_diagnostic(["requirement_audit payload with invalid shape"], ["requirement_audit object with items"], "Requirement audit used an invalid payload shape.", "comprehension_gap", "far")],
            "warnings": [],
            "errors": ["Invalid requirement_audit format; expected an object."],
        }

    items = payload.get("items") if isinstance(payload.get("items"), list) else []
    if not items:
        errors.append("requirement_audit.items must be a non-empty list.")
        gap_entries.add(encode_gap_entry("__audit__", "missing"))
        diagnostics.append(_diagnostic([], ["requirement_audit.items with at least one requirement entry"], "Requirement audit did not provide any requirement items.", "comprehension_gap", "far"))

    for idx, item in enumerate(items):
        if not isinstance(item, Mapping):
            errors.append(f"requirement_audit.items[{idx}] must be an object.")
            gap_entries.add(encode_gap_entry(f"__item_{idx}__", "invalid_shape"))
            diagnostics.append(_diagnostic([f"items[{idx}]={type(item).__name__}"], [f"items[{idx}] as requirement object"], "Requirement audit item used an invalid shape.", "comprehension_gap", "far"))
            continue
        item_id = str(item.get("id") or "").strip()
        if not item_id:
            errors.append(f"requirement_audit.items[{idx}] is missing a non-empty id.")
            gap_entries.add(encode_gap_entry(f"__item_{idx}__", "missing"))
            diagnostics.append(_diagnostic([f"items[{idx}] without id"], [f"items[{idx}].id"], "Requirement audit item is missing its requirement id.", "comprehension_gap", "far"))
            continue
        if item_id in unique_ids:
            errors.append(f"requirement_audit.items[{idx}] has duplicate id '{item_id}'.")
            gap_entries.add(encode_gap_entry(item_id, "duplicate_id"))
            diagnostics.append(_diagnostic([item_id], ["unique requirement ids"], f"Requirement '{item_id}' was reported more than once.", "comprehension_gap", "moderate"))
        unique_ids.add(item_id)

        status = str(item.get("status") or "").strip().lower()
        if status == "pass":
            pass_count += 1
            evidence = _as_string_list(item.get("evidence"))
            if require_evidence_for_passed_requirement and not evidence:
                errors.append(f"requirement '{item_id}' is pass but has no evidence.")
                gap_entries.add(encode_gap_entry(item_id, "evidence_missing"))
                diagnostics.append(_diagnostic([f"requirement '{item_id}' marked pass without evidence"], [f"verified evidence for requirement '{item_id}'"], f"Requirement '{item_id}' was marked pass without evidence.", "execution_gap", "close"))
            for evidence_ref in evidence:
                check = _evaluate_evidence_reference(
                    evidence_ref,
                    root=root,
                    observed_commands=observed_commands,
                    observed_tools=observed_tools,
                )
                if check["status"] == "unverified":
                    errors.append(f"requirement '{item_id}' evidence is unverified: {check['reason']}")
                    gap_entries.add(encode_gap_entry(item_id, "evidence_unverified"))
                    diagnostics.append(_diagnostic([evidence_ref], [f"verified evidence for requirement '{item_id}'"], f"Requirement '{item_id}' evidence could not be verified.", "execution_gap", "moderate"))
                elif check["status"] == "uncheckable":
                    warnings.append(f"requirement '{item_id}' evidence is uncheckable: {check['reason']}")
        elif status == "fail":
            fail_count += 1
            gap_entries.add(encode_gap_entry(item_id, "fail_declared"))
            if not str(item.get("gap") or "").strip():
                errors.append(f"requirement '{item_id}' is fail but has no gap description.")
                gap_entries.add(encode_gap_entry(item_id, "gap_missing"))
                diagnostics.append(_diagnostic([f"requirement '{item_id}' marked fail"], [f"gap description for requirement '{item_id}'"], f"Requirement '{item_id}' failed without describing the gap.", "execution_gap", "close"))
        else:
            errors.append(f"requirement '{item_id}' has invalid status '{status}' (expected pass|fail).")
            gap_entries.add(encode_gap_entry(item_id, "status_invalid"))
            diagnostics.append(_diagnostic([f"requirement '{item_id}' status={status or 'missing'}"], ["status=pass|fail"], f"Requirement '{item_id}' used an invalid status value.", "comprehension_gap", "far"))

    if required_requirement_ids:
        missing_required_ids = [rid for rid in required_requirement_ids if rid not in unique_ids]
        if missing_required_ids:
            errors.append("requirement_audit missing required ids: " + ", ".join(missing_required_ids))
            gap_entries.update(encode_gap_entry(item_id, "missing") for item_id in missing_required_ids)
            diagnostics.append(_diagnostic(sorted(unique_ids), required_requirement_ids, "Requirement audit omitted required requirement ids from the session contract.", "comprehension_gap", "moderate"))

    expected_verdict = "pass" if (items and fail_count == 0 and not errors) else "fail"
    completeness_verdict = payload.get("completeness_verdict")
    if completeness_verdict is not None:
        normalized_verdict = str(completeness_verdict).strip().lower()
        if normalized_verdict not in {"pass", "fail"}:
            errors.append("requirement_audit.completeness_verdict must be 'pass' or 'fail'.")
            gap_entries.add(encode_gap_entry("__audit__", "incomplete"))
            diagnostics.append(_diagnostic([f"completeness_verdict={normalized_verdict}"], ["completeness_verdict=pass|fail"], "Requirement audit used an invalid completeness verdict value.", "comprehension_gap", "far"))
        elif normalized_verdict != expected_verdict:
            errors.append(
                f"requirement_audit.completeness_verdict={normalized_verdict} "
                f"does not match computed verdict={expected_verdict}."
            )
            gap_entries.add(encode_gap_entry("__audit__", "incomplete"))
            diagnostics.append(_diagnostic([f"completeness_verdict={normalized_verdict}"], [f"completeness_verdict={expected_verdict}"], "Requirement audit completeness verdict did not match the computed result.", "execution_gap", "close"))

    return {
        "ok": len(errors) == 0 and fail_count == 0,
        "item_count": len(items),
        "pass_count": pass_count,
        "fail_count": fail_count,
        "missing_required_ids": missing_required_ids,
        "gap_entries": normalize_gap_entries(gap_entries),
        "diagnostics": diagnostics,
        "warnings": warnings,
        "errors": errors,
    }


def _evaluate_evidence_reference(
    reference: str,
    *,
    root: Path,
    observed_commands: list[str],
    observed_tools: set[str],
) -> dict[str, str]:
    kind, claim = _classify_evidence_reference(reference, root=root)
    if kind == "path":
        path = _evidence_reference_path(reference, root)
        if path is not None and path.exists():
            return {"kind": "path", "status": "verified", "reason": "path exists"}
        return {
            "kind": "path",
            "status": "unverified",
            "reason": f"path does not exist: {path}",
        }

    if kind == "tool":
        if not observed_tools:
            return {"kind": "tool", "status": "uncheckable", "reason": "no observed tool events in session"}
        if claim in observed_tools:
            return {"kind": "tool", "status": "verified", "reason": f"tool observed: {claim}"}
        return {"kind": "tool", "status": "unverified", "reason": f"tool not observed: {claim}"}

    if kind == "command":
        if not observed_commands:
            return {
                "kind": "command",
                "status": "uncheckable",
                "reason": "no observed command events in session",
            }
        if claim and any(_command_claim_matches(claim, cmd) for cmd in observed_commands):
            return {"kind": "command", "status": "verified", "reason": "command matched session witness"}
        return {
            "kind": "command",
            "status": "unverified",
            "reason": "command not witnessed in session events",
        }

    return {"kind": "note", "status": "uncheckable", "reason": "reference is non-verifiable note text"}


def _classify_evidence_reference(reference: str, *, root: Path) -> tuple[str, str]:
    text = str(reference).strip()
    lower = text.lower()
    if lower.startswith("tool:"):
        return "tool", lower.split(":", 1)[1].strip()
    if lower.startswith("cmd:"):
        return "command", _normalize_command(text.split(":", 1)[1].strip())
    if _looks_like_command(text):
        return "command", _normalize_command(text)
    if _evidence_reference_path(text, root) is not None:
        return "path", text
    return "note", ""


def _evidence_reference_path(reference: str, root: Path) -> Path | None:
    text = str(reference).strip()
    if not text or text.startswith(("http://", "https://")):
        return None

    path_text = text.split("#", 1)[0].strip()
    if " " in path_text:
        first_token = path_text.split(None, 1)[0].strip()
        if first_token and (
            any(sep in first_token for sep in ("/", "\\"))
            or first_token.startswith((".", "~"))
        ):
            path_text = first_token
    path_text = re.sub(r":\d+(?::\d+|-\d+)?$", "", path_text).strip()
    path_text = path_text.rstrip(".,;:")
    if not path_text:
        return None
    if not any(sep in path_text for sep in ("/", "\\")) and not path_text.startswith((".", "~")):
        return None

    path = Path(path_text).expanduser()
    if not path.is_absolute():
        path = root / path
    return path.resolve()


def _looks_like_command(text: str) -> bool:
    return bool(
        re.search(
            r"\b(pytest|npm|pnpm|yarn|npx|ruff|mypy|go test|cargo test|python\s+-m)\b",
            text.lower(),
        )
    )


def _normalize_command(text: str) -> str:
    value = text.strip().strip("`").lower()
    value = re.sub(r"[.,;:!?]+$", "", value).strip()
    value = re.sub(r"\s+", " ", value)
    value = re.sub(r"[:\-]\s*(ok|pass|passed|success|succeeded)$", "", value).strip()
    return value


def _command_claim_matches(claim: str, observed: str) -> bool:
    claim_tokens = _command_tokens(claim)
    observed_tokens = _command_tokens(observed)
    if not claim_tokens or not observed_tokens:
        return False
    return claim_tokens == observed_tokens or (
        len(claim_tokens) <= len(observed_tokens) and observed_tokens[: len(claim_tokens)] == claim_tokens
    )


def _command_tokens(command: str) -> tuple[str, ...]:
    normalized = _normalize_command(command)
    if not normalized:
        return ()
    try:
        raw_tokens = shlex.split(normalized)
    except ValueError:
        raw_tokens = normalized.split()
    tokens = [token.strip().lower() for token in raw_tokens if token.strip()]
    if not tokens:
        return ()

    while True:
        if len(tokens) >= 3 and tokens[0] in {"bash", "sh"} and tokens[1] == "-lc":
            return _command_tokens(" ".join(tokens[2:]))
        if len(tokens) >= 2 and tuple(tokens[:2]) in {("uv", "run"), ("poetry", "run"), ("pipenv", "run")}:
            tokens = tokens[2:]
            continue
        if len(tokens) >= 3 and tokens[0] in {"python", "python3", "py"} and tokens[1:3] == ["-m", "pytest"]:
            tokens = ["pytest", *tokens[3:]]
            continue
        break

    return tuple(tokens)


def _truth_claim_command_identity(command: str) -> str:
    tokens = _command_tokens(command)
    if not tokens:
        return "command"
    if "pytest" in tokens:
        return "pytest"
    if "unittest" in tokens:
        return "unittest"
    if tokens[0] in {"npm", "pnpm", "yarn", "bun"} and len(tokens) >= 2:
        return f"{tokens[0]} {tokens[1]}"
    return tokens[0]


def _normalize_modified_file_claims(value: Any, *, root: Path) -> list[str]:
    return _unique_list(
        [normalized for raw in _as_string_list(value) if (normalized := _normalize_repo_relative_path(raw, root=root))]
    )
```

### `cortex/invariants.py`

```python
from __future__ import annotations

import os
import shutil
import subprocess
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from .genome import HooksConfig, InvariantsConfig
from .store import SQLiteStore


def _derived_invariant_had_errors(results: Iterable["InvariantCaseResult"]) -> bool:
    return any(result.status == "error" for result in results)


def _derived_invariant_ok(
    results: Iterable["InvariantCaseResult"],
    *,
    diagnostics: Iterable[Mapping[str, Any]] = (),
) -> bool:
    seen_result = False
    for result in results:
        seen_result = True
        if result.status in {"fail", "error", "missing"}:
            return False
    if seen_result:
        return True
    return not any(isinstance(item, Mapping) for item in diagnostics)


@dataclass(slots=True)
class InvariantCaseResult:
    test_path: str
    status: str
    duration_ms: int
    stdout: str
    stderr: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "test_path": self.test_path,
            "status": self.status,
            "duration_ms": self.duration_ms,
            "stdout": self.stdout,
            "stderr": self.stderr,
        }


@dataclass(slots=True)
class InvariantReport:
    configured_paths: list[str]
    results: list[InvariantCaseResult] = field(default_factory=list)
    diagnostics: list[dict[str, Any]] = field(default_factory=list)
    ok: bool = True
    had_errors: bool = False
    recommend_revert: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "configured_paths": self.configured_paths,
            "results": [r.to_dict() for r in self.results],
            "diagnostics": self.diagnostics,
            "ok": _derived_invariant_ok(self.results, diagnostics=self.diagnostics),
            "had_errors": _derived_invariant_had_errors(self.results),
            "recommend_revert": self.recommend_revert,
        }


@dataclass(slots=True)
class HostPytestResolution:
    command_prefix: list[str] | None
    configured_pytest_bin: str
    fallback_display: str | None = None
    error_message: str | None = None

    @property
    def ok_message(self) -> str:
        return f"Invariant host pytest runner available: {self.configured_pytest_bin}"

    @property
    def warning_message(self) -> str | None:
        if self.command_prefix is None or self.fallback_display is None:
            return None
        return (
            f"invariants.pytest_bin='{self.configured_pytest_bin}' is unavailable; "
            f"host mode will fallback to '{self.fallback_display}' when invariants run"
        )


def resolve_host_pytest(
    *,
    repo_root: Path,
    pytest_bin: str,
    which: Callable[[str], str | None] = shutil.which,
    run_exec: Callable[..., Any] = subprocess.run,
) -> HostPytestResolution:
    configured = str(pytest_bin).strip() or "pytest"
    configured_path = Path(configured).expanduser()
    if configured_path.is_absolute() and configured_path.exists():
        return HostPytestResolution(command_prefix=[str(configured_path)], configured_pytest_bin=configured)
    if any(sep in configured for sep in ("/", "\\")):
        repo_relative = (repo_root / configured_path).resolve()
        if repo_relative.exists():
            return HostPytestResolution(
                command_prefix=[str(repo_relative)],
                configured_pytest_bin=configured,
            )
        if configured_path.exists():
            return HostPytestResolution(
                command_prefix=[str(configured_path.resolve())],
                configured_pytest_bin=configured,
            )
    elif which(configured):
        return HostPytestResolution(command_prefix=[configured], configured_pytest_bin=configured)

    attempted_fallbacks: list[str] = []
    for interpreter in ("python3", "python"):
        interpreter_path = which(interpreter)
        if interpreter_path is None:
            continue
        attempted_fallbacks.append(f"{interpreter} -m pytest")
        try:
            proc = run_exec(
                [interpreter_path, "-c", "import pytest"],
                cwd=repo_root,
                capture_output=True,
                text=True,
                check=False,
            )
        except (FileNotFoundError, OSError):
            continue
        if proc.returncode == 0:
            return HostPytestResolution(
                command_prefix=[interpreter_path, "-m", "pytest"],
                configured_pytest_bin=configured,
                fallback_display=f"{interpreter} -m pytest",
            )

    attempted_display = ", ".join(attempted_fallbacks or ["python3 -m pytest", "python -m pytest"])
    return HostPytestResolution(
        command_prefix=None,
        configured_pytest_bin=configured,
        error_message=(
            "invariants.execution_mode='host' but pytest is unavailable "
            f"(configured pytest_bin='{configured}' not found and no usable fallback found; "
            f"tried {attempted_display})"
        ),
    )


class InvariantRunner:
    def __init__(
        self,
        repo_root: Path,
        store: SQLiteStore,
        config: InvariantsConfig,
        hooks_config: HooksConfig,
        *,
        trust_profile: str = "trusted",
    ) -> None:
        self.repo_root = repo_root.resolve()
        self.store = store
        self.config = config
        self.hooks_config = hooks_config
        self.trust_profile = trust_profile if trust_profile in {"trusted", "untrusted"} else "untrusted"

    def run(self, session_id: str, extra_pytest_args: Iterable[str] | None = None) -> InvariantReport:
        report = InvariantReport(configured_paths=list(self.config.suite_paths))
        args = list(extra_pytest_args or [])
        if self.trust_profile == "untrusted" and self.config.execution_mode == "host":
            result = InvariantCaseResult(
                test_path="__policy__",
                status="error",
                duration_ms=0,
                stdout="",
                stderr=(
                    "Host invariant execution is blocked for trust_profile='untrusted'. "
                    "Set [invariants].execution_mode='container' or [project].trust_profile='trusted'."
                ),
            )
            report.results.append(result)
            report.diagnostics.append(_invariant_diagnostic(result))
            report.ok = False
            report.had_errors = True
            self.store.record_invariant_result(
                session_id=session_id,
                test_path=result.test_path,
                status=result.status,
                duration_ms=result.duration_ms,
                stdout=result.stdout,
                stderr=result.stderr,
            )
            report.recommend_revert = self.hooks_config.recommend_revert_on_invariant_failure
            return report

        for suite_path in self.config.suite_paths:
            result = self._run_one(session_id=session_id, suite_path=suite_path, extra_args=args)
            report.results.append(result)
            if result.status in {"fail", "error", "missing"}:
                report.diagnostics.append(_invariant_diagnostic(result))
            self.store.record_invariant_result(
                session_id=session_id,
                test_path=result.test_path,
                status=result.status,
                duration_ms=result.duration_ms,
                stdout=result.stdout,
                stderr=result.stderr,
            )
            if result.status in {"fail", "error", "missing"}:
                report.ok = False
            if result.status == "error":
                report.had_errors = True

        if not report.ok:
            report.recommend_revert = self.hooks_config.recommend_revert_on_invariant_failure
        return report

    def promote_session_test(self, session_id: str, source_path: str | Path) -> Path:
        source = (self.repo_root / source_path).resolve() if not Path(source_path).is_absolute() else Path(source_path)
        target_dir = self.repo_root / self.config.graduation.target_dir
        target_dir.mkdir(parents=True, exist_ok=True)
        target = target_dir / source.name
        shutil.copy2(source, target)
        self.store.record_invariant_result(
            session_id=session_id,
            test_path=str(target.relative_to(self.repo_root)),
            status="graduated",
            duration_ms=0,
            stdout="",
            stderr="",
            graduated_from=str(source),
        )
        return target

    def _run_one(self, *, session_id: str, suite_path: str, extra_args: list[str]) -> InvariantCaseResult:
        path = self.repo_root / suite_path
        if not path.exists():
            return InvariantCaseResult(
                test_path=suite_path,
                status="missing",
                duration_ms=0,
                stdout="",
                stderr=f"Invariant path not found: {suite_path}",
            )

        started = time.perf_counter()
        try:
            cmd = self._pytest_command(path=path, suite_path=suite_path, extra_args=extra_args, session_id=session_id)
        except ValueError as exc:
            return InvariantCaseResult(
                test_path=suite_path,
                status="error",
                duration_ms=int((time.perf_counter() - started) * 1000),
                stdout="",
                stderr=str(exc),
            )
        env = None
        if self.config.execution_mode != "container":
            env = os.environ.copy()
            env["CORTEX_SESSION_ID"] = str(session_id)
            env["CORTEX_PROJECT_ROOT"] = str(self.repo_root)
        try:
            proc = subprocess.run(
                cmd,
                cwd=self.repo_root,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
        except FileNotFoundError as exc:
            return InvariantCaseResult(
                test_path=suite_path,
                status="error",
                duration_ms=int((time.perf_counter() - started) * 1000),
                stdout="",
                stderr=str(exc),
            )

        duration_ms = int((time.perf_counter() - started) * 1000)
        status = "pass" if proc.returncode == 0 else "fail"
        return InvariantCaseResult(
            test_path=suite_path,
            status=status,
            duration_ms=duration_ms,
            stdout=proc.stdout.strip(),
            stderr=proc.stderr.strip(),
        )

    def _pytest_command(
        self,
        *,
        path: Path,
        suite_path: str,
        extra_args: list[str],
        session_id: str,
    ) -> list[str]:
        if self.config.execution_mode != "container":
            return self._host_pytest_command(path=path, extra_args=extra_args)
        target = self._container_suite_path(path, suite_path)
        return [
            self.config.container_engine,
            "run",
            "--rm",
            "-e",
            f"CORTEX_SESSION_ID={session_id}",
            "-e",
            f"CORTEX_PROJECT_ROOT={self.config.container_workdir}",
            "-v",
            f"{self.repo_root}:{self.config.container_workdir}",
            "-w",
            self.config.container_workdir,
            self.config.container_image,
            "python",
            "-m",
            "pytest",
            target,
            *extra_args,
        ]

    def _host_pytest_command(self, *, path: Path, extra_args: list[str]) -> list[str]:
        resolution = resolve_host_pytest(
            repo_root=self.repo_root,
            pytest_bin=self.config.pytest_bin,
            which=shutil.which,
            run_exec=subprocess.run,
        )
        if resolution.command_prefix is None:
            raise ValueError(resolution.error_message or "Host pytest resolution failed.")
        return [*resolution.command_prefix, str(path), *extra_args]

    def _container_suite_path(self, path: Path, suite_path: str) -> str:
        try:
            return str(path.resolve().relative_to(self.repo_root))
        except ValueError as exc:
            raise ValueError(
                f"Container invariant path is outside repo root: {path.resolve()} (root: {self.repo_root})"
            ) from exc


def _invariant_diagnostic(result: InvariantCaseResult) -> dict[str, Any]:
    if result.status == "missing":
        return {"evidence_found": [result.test_path], "evidence_expected": ["configured invariant test path to exist"], "gap_description": f"Invariant path '{result.test_path}' was missing.", "gap_characterization": "comprehension_gap", "distance_signal": "far"}
    if result.status == "error":
        return {"evidence_found": [result.stderr[:200]] if result.stderr else [result.test_path], "evidence_expected": [f"invariant '{result.test_path}' to run successfully"], "gap_description": f"Invariant '{result.test_path}' could not execute cleanly.", "gap_characterization": "execution_gap", "distance_signal": "moderate"}
    return {"evidence_found": [result.test_path], "evidence_expected": [f"invariant '{result.test_path}' to pass"], "gap_description": f"Invariant '{result.test_path}' failed.", "gap_characterization": "execution_gap", "distance_signal": "close"}
```

### `cortex/objective_gap_entries.py`

```python
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ObjectiveGapEntry:
    namespace: str
    gap_kind: str
    detail: str | None = None

    def encode(self) -> str:
        if self.detail is None:
            return f"{self.namespace}:{self.gap_kind}"
        return f"{self.namespace}:{self.detail}:{self.gap_kind}"


OBJECTIVE_GAP_KEYS = ("contract", "challenges", "requirements", "truth_claims", "invariants")

ObjectiveGapSignature = dict[str, list[ObjectiveGapEntry]]


def encode_gap_entry(namespace: str, gap_kind: str) -> str:
    return ObjectiveGapEntry(
        namespace=_require_token(namespace),
        gap_kind=_require_token(gap_kind),
    ).encode()


def encode_gap_entry_with_detail(namespace: str, detail: str, gap_kind: str) -> str:
    return ObjectiveGapEntry(
        namespace=_require_token(namespace),
        detail=_require_token(detail),
        gap_kind=_require_token(gap_kind),
    ).encode()


def parse_objective_gap_entry(entry: str) -> ObjectiveGapEntry | None:
    text = str(entry).strip()
    if not text:
        return None
    head, sep, gap_kind = text.rpartition(":")
    if sep != ":":
        return None
    gap_kind = gap_kind.strip()
    head = head.strip()
    if not head or not gap_kind:
        return None
    namespace, detail = _split_head(head)
    if not namespace:
        return None
    if detail is not None and not detail:
        return None
    return ObjectiveGapEntry(namespace=namespace, detail=detail, gap_kind=gap_kind)


def normalize_objective_gap_signature(signature: Mapping[str, Any] | None) -> ObjectiveGapSignature:
    normalized: ObjectiveGapSignature = {key: [] for key in OBJECTIVE_GAP_KEYS}
    if not isinstance(signature, Mapping):
        return normalized

    for key in OBJECTIVE_GAP_KEYS:
        entries: set[ObjectiveGapEntry] = set()
        for raw in _iter_gap_values(signature.get(key)):
            parsed = _normalize_gap_entry(raw)
            if parsed is not None:
                entries.add(parsed)
        normalized[key] = sorted(entries, key=lambda entry: entry.encode())
    return normalized


def serialize_objective_gap_signature(signature: Mapping[str, Any] | None) -> dict[str, list[str]]:
    normalized = normalize_objective_gap_signature(signature)
    return {
        key: [entry.encode() for entry in normalized[key]]
        for key in OBJECTIVE_GAP_KEYS
    }


def normalize_gap_entries(entries: Iterable[Any] | None) -> list[ObjectiveGapEntry]:
    if entries is None:
        return []
    normalized = {
        parsed
        for parsed in (_normalize_gap_entry(raw) for raw in entries)
        if parsed is not None
    }
    return sorted(normalized, key=lambda entry: entry.encode())


def serialize_gap_entries(entries: Iterable[Any] | None) -> list[str]:
    return [entry.encode() for entry in normalize_gap_entries(entries)]


def _split_head(head: str) -> tuple[str, str | None]:
    namespace, sep, detail = head.partition(":")
    namespace = namespace.strip()
    if sep != ":":
        return namespace, None
    return namespace, detail.strip()


def _iter_gap_values(value: Any) -> Iterable[Any]:
    if value is None:
        return ()
    if isinstance(value, (str, ObjectiveGapEntry)):
        return (value,)
    if isinstance(value, Iterable):
        return value
    return ()


def _normalize_gap_entry(value: Any) -> ObjectiveGapEntry | None:
    if isinstance(value, ObjectiveGapEntry):
        return value
    return parse_objective_gap_entry(str(value))


def _require_token(value: str) -> str:
    token = str(value).strip()
    if not token:
        raise ValueError("objective gap entry tokens must be non-empty")
    return token
```

### `cortex/executive.py`

```python
from __future__ import annotations

import json
import math
import re
from collections.abc import Mapping
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable

_LAYER1_PART_A_PATH = Path(__file__).resolve().parent / "data" / "layer1_part_a.md"
_LAYER1_PART_B_PATH = Path(__file__).resolve().parent / "data" / "layer1_part_b.md"
_IDENTITY_PREAMBLE_PATH = Path(__file__).resolve().parent / "data" / "identity_preamble.md"
_WORD_RE = re.compile(r"[A-Za-z0-9_]+")

_STOPWORDS = set(
    "a an and agent are as at be by code error file for from human in into is it its of on or output claim "
    "contradicted that the their then this to was were with".split()
)
_TOKEN_CANONICAL = {
    "verification": "verify",
    "verifications": "verify",
    "verified": "verify",
    "verifying": "verify",
    "defense": "defend",
    "defences": "defend",
}


def _tokenize_keywords(text: str) -> set[str]:
    return {
        token
        for raw in _WORD_RE.findall(text.lower())
        if (token := _normalize_keyword(raw))
        and len(token) >= 3
        and token not in _STOPWORDS
        and not token.isdigit()
    }


def _normalize_keyword(raw: str) -> str:
    token = str(raw).strip().lower().strip("_")
    if not token:
        return ""
    if token.startswith("verif"):
        token = "verify"
    elif token.startswith("defenc") or token.startswith("defens"):
        token = "defend"
    if token.endswith("ies") and len(token) > 4:
        token = token[:-3] + "y"
    elif token.endswith("ing") and len(token) > 5:
        token = token[:-3]
    elif token.endswith("ed") and len(token) > 4:
        token = token[:-2]
    elif token.endswith("s") and len(token) > 3:
        token = token[:-1]
    return _TOKEN_CANONICAL.get(token, token)


def _keyword_overlap(left: str, right: str) -> int:
    return len(_tokenize_keywords(left) & _tokenize_keywords(right))


def _canonical_phrase(text: str) -> str:
    return " ".join(str(text).strip().lower().split())


def effective_weight(entry: dict[str, Any], current_session_count: int, halflife_sessions: int = 30) -> float:
    current = max(0, int(current_session_count))
    half = max(1, int(halflife_sessions))
    last_accessed = max(0, int(entry.get("last_accessed_at_session", 0)))
    strength = max(1, int(entry.get("strength", 1)))
    sessions_since = max(0, current - last_accessed)
    # Honor the config surface literally: each configured half-life halves weight.
    recency = math.pow(0.5, sessions_since / half)
    return strength * recency


@lru_cache(maxsize=1)
def get_base_executive_function() -> tuple[str, str]:
    return (
        _read_layer1_asset(_LAYER1_PART_A_PATH, "Part A"),
        _read_layer1_asset(_LAYER1_PART_B_PATH, "Part B"),
    )


@lru_cache(maxsize=1)
def get_identity_preamble() -> str:
    return _read_layer1_asset(_IDENTITY_PREAMBLE_PATH, "Identity preamble")


def _read_layer1_asset(path: Path, label: str) -> str:
    try:
        content = path.read_text(encoding="utf-8").strip()
    except OSError as exc:
        raise ValueError(f"Unable to read Layer 1 {label} asset: {path}") from exc
    if not content:
        raise ValueError(f"Layer 1 {label} asset is empty: {path}")
    return content


def _find_consolidation_match(entries: list[dict[str, Any]], *, event_type: str, trigger_pattern: str, error_pattern: str) -> dict[str, Any] | None:
    for entry in entries:
        if str(entry.get("type") or "") != event_type:
            continue
        existing_trigger = str(entry.get("trigger_pattern") or "")
        existing_error = str(entry.get("error_pattern") or "")
        if (
            _canonical_phrase(existing_trigger) == _canonical_phrase(trigger_pattern)
            and _canonical_phrase(existing_error) == _canonical_phrase(error_pattern)
        ):
            return entry
        trigger_overlap = _keyword_overlap(existing_trigger, trigger_pattern)
        error_overlap = _keyword_overlap(existing_error, error_pattern)
        if trigger_overlap >= 2 and error_overlap >= 2:
            return entry
    return None


def consolidate_event(store: Any, *, event_type: str, trigger_pattern: str, error_pattern: str, resolution: str, session_id: str) -> dict[str, Any]:
    current_session = store.get_session_count()
    entries = store.get_executive_memory()
    match = _find_consolidation_match(
        entries,
        event_type=str(event_type),
        trigger_pattern=str(trigger_pattern),
        error_pattern=str(error_pattern),
    )
    if match:
        updated_strength = int(match.get("strength", 1)) + 1
        store.update_executive_entry(
            str(match["id"]),
            strength=updated_strength,
            last_accessed_at_session=current_session,
        )
        merged = dict(match)
        merged["strength"] = updated_strength
        merged["last_accessed_at_session"] = current_session
        return merged
    return store.record_executive_event(
        str(event_type),
        str(trigger_pattern),
        str(error_pattern),
        str(resolution),
        str(session_id),
    )


def run_decay(store: Any, *, halflife_sessions: int = 30, threshold: float = 0.3, min_hold_sessions: int = 3) -> int:
    current_session = store.get_session_count()
    prune_ids: list[str] = []
    for entry in store.get_executive_memory():
        created_at = max(0, int(entry.get("created_at_session", 0)))
        if current_session - created_at < max(0, int(min_hold_sessions)):
            continue
        if effective_weight(entry, current_session, halflife_sessions) < float(threshold):
            prune_ids.append(str(entry.get("id") or ""))
    store.delete_executive_entries(prune_ids)
    return len([eid for eid in prune_ids if eid])


def record_stop_failure_event(
    store: Any,
    *,
    session_id: str,
    structured_stop_violation: bool,
    challenge_coverage_missing: bool,
    challenge_report: Mapping[str, Any] | None,
    requirements_gate_gap: bool,
    requirement_audit_report: Mapping[str, Any] | None,
    truth_claims_report: Mapping[str, Any] | None,
    invariant_report: Mapping[str, Any] | None,
    previous_signature: str | None = None,
    signature_claim: Callable[[str], bool] | None = None,
) -> tuple[dict[str, Any] | None, str | None]:
    missing = (
        [str(item).strip() for item in challenge_report["missing_categories"] if str(item).strip()]
        if isinstance(challenge_report, Mapping) and isinstance(challenge_report.get("missing_categories"), list)
        else []
    )
    req_errors = (
        [str(item).strip() for item in requirement_audit_report["errors"] if str(item).strip()][:2]
        if isinstance(requirement_audit_report, Mapping) and isinstance(requirement_audit_report.get("errors"), list)
        else []
    )
    truth_errors = (
        [str(item).strip() for item in truth_claims_report["errors"] if str(item).strip()][:2]
        if isinstance(truth_claims_report, Mapping) and isinstance(truth_claims_report.get("errors"), list)
        else []
    )
    invariant_failed = isinstance(invariant_report, Mapping) and invariant_report.get("ok") is False
    if structured_stop_violation:
        kind, event_type = "structured_stop_violation", "metacognitive"
        trigger = "stop payload lacked structured evidence fields"
        error = "completion claim submitted without machine-readable stop fields"
        resolution = "emit payload.stop_fields or STOP_FIELDS_JSON with evidence before claiming completion"
    elif requirements_gate_gap:
        kind, event_type = "requirements_gate_gap", "technical"
        trigger = "stop requirement or truth evidence gap"
        error = "completion claim included unverified requirement/truth evidence"
        resolution = "add requirement_audit and truth_claims entries backed by observed evidence"
    elif challenge_coverage_missing or missing:
        kind, event_type = "challenge_coverage_gap", "technical"
        scope = ", ".join(missing) if missing else "required categories"
        trigger = f"stop challenge coverage missing ({scope})"
        error = "completion claim omitted required challenge coverage evidence"
        resolution = "provide challenge_coverage covering all active categories before completion"
    elif invariant_failed:
        kind, event_type = "invariant_failure", "technical"
        trigger = "stop invariant suite failure"
        error = "completion claim submitted while invariants were failing"
        resolution = "fix failing invariants and rerun invariant suite before completion"
    else:
        return None, None
    signature = json.dumps(
        {"kind": kind, "missing_categories": missing, "req_errors": req_errors, "truth_errors": truth_errors},
        sort_keys=True,
        separators=(",", ":"),
    )
    if signature == str(previous_signature or ""):
        return None, signature
    if signature_claim is not None and not signature_claim(signature):
        return None, signature
    return (
        consolidate_event(
            store,
            event_type=event_type,
            trigger_pattern=trigger,
            error_pattern=error,
            resolution=resolution,
            session_id=session_id,
        ),
        signature,
    )


def _format_learned_entry(entry: dict[str, Any], *, sessions_since: int) -> str:
    strength = max(1, int(entry.get("strength", 1)))
    trigger = str(entry.get("trigger_pattern") or "").strip()
    error = str(entry.get("error_pattern") or "").strip()
    resolution = str(entry.get("resolution") or "").strip()
    guidance = f"When {trigger}, avoid {error}. Correct action: {resolution}."
    return f"[reinforced {strength} times, last relevant {sessions_since} sessions ago]\n{guidance}"


def _approx_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def get_learned_executive_function(store: Any, *, halflife_sessions: int, inject_threshold: float, decay_threshold: float, max_entries: int, max_tokens: int, min_hold_sessions: int) -> str:
    current_session = store.get_session_count()
    candidates: list[dict[str, Any]] = []
    for entry in store.get_executive_memory():
        weight = effective_weight(entry, current_session, halflife_sessions)
        sessions_since = max(0, current_session - int(entry.get("last_accessed_at_session", 0)))
        is_recent_hold = sessions_since <= max(0, int(min_hold_sessions))
        if weight >= float(inject_threshold) or (is_recent_hold and weight >= float(decay_threshold)):
            candidate = dict(entry)
            candidate["effective_weight"] = weight
            candidate["sessions_since"] = sessions_since
            candidates.append(candidate)
    candidates.sort(
        key=lambda item: (
            float(item["effective_weight"]),
            int(item.get("strength", 1)),
            -int(item.get("sessions_since", 0)),
        ),
        reverse=True,
    )

    selected: list[dict[str, Any]] = []
    token_budget = max(0, int(max_tokens))
    used_tokens = _approx_tokens("## Learned patterns from this project")
    for entry in candidates:
        if len(selected) >= max(1, int(max_entries)):
            break
        rendered = _format_learned_entry(entry, sessions_since=int(entry["sessions_since"]))
        rendered_tokens = _approx_tokens(rendered)
        if used_tokens + rendered_tokens > token_budget:
            continue
        used_tokens += rendered_tokens
        selected.append(entry)

    if not selected:
        return ""

    for entry in selected:
        store.update_executive_entry(
            str(entry["id"]),
            last_accessed_at_session=current_session,
        )

    lines = ["## Learned patterns from this project", ""]
    for entry in selected:
        lines.append(_format_learned_entry(entry, sessions_since=int(entry["sessions_since"])))
        lines.append("")
    return "\n".join(lines).strip()
```

### `cortex/graveyard.py`

```python
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Any, Iterable

from .genome import GraveyardConfig
from .store import SQLiteStore


_WORD_RE = re.compile(r"[A-Za-z0-9_]+")
_SYNONYM_CANONICAL = {
    "redis": "cache",
    "caching": "cache",
    "latency": "timeout",
    "slow": "timeout",
    "slowness": "timeout",
    "crash": "fail",
    "crashed": "fail",
    "failure": "fail",
    "failed": "fail",
    "error": "fail",
    "errors": "fail",
    "exception": "fail",
    "exceptions": "fail",
    "connection": "connect",
    "connections": "connect",
    "verification": "verify",
    "verifications": "verify",
    "verified": "verify",
    "verifying": "verify",
    "defense": "defend",
    "defences": "defend",
}


@dataclass(slots=True)
class GraveyardMatch:
    entry_id: int
    score: float
    summary: str
    reason: str
    files: list[str]
    keyword_overlap: list[str]
    file_overlap: list[str]
    token_jaccard_score: float
    created_at: str

    def to_dict(self) -> dict[str, object]:
        return {
            "entry_id": self.entry_id,
            "score": round(self.score, 3),
            "summary": self.summary,
            "reason": self.reason,
            "files": self.files,
            "keyword_overlap": self.keyword_overlap,
            "file_overlap": self.file_overlap,
            "token_jaccard_score": round(self.token_jaccard_score, 3),
            "created_at": self.created_at,
        }


class Graveyard:
    def __init__(self, store: SQLiteStore, config: GraveyardConfig) -> None:
        self.store = store
        self.config = config

    def record_failure(
        self,
        session_id: str | None,
        summary: str,
        reason: str,
        files: Iterable[str] = (),
    ) -> None:
        if not self.config.enabled:
            return
        file_list = [str(path) for path in files]
        keywords = sorted(self._keywords(summary) | self._keywords(reason))
        self.store.insert_graveyard(
            session_id=session_id,
            summary=summary,
            reason=reason,
            files=file_list,
            keywords=keywords,
        )

    def find_similar(
        self,
        summary: str,
        files: Iterable[str] = (),
        *,
        max_matches: int | None = None,
    ) -> list[GraveyardMatch]:
        if not self.config.enabled:
            return []

        query_keywords = self._keywords(summary)
        query_tokens = self._tokenize(summary)
        query_token_set = set(query_tokens)
        query_files = {self._norm_path(p) for p in files if p}
        if not query_tokens and not query_files:
            return []

        corpus_entries = self.store.list_graveyard(limit=200)
        entries = self._load_candidate_entries(query_tokens=query_tokens)
        idf_source = corpus_entries or entries
        df = Counter(token for entry in idf_source for token in {str(v) for v in entry.get("keywords", [])})
        query_idf = {token: math.log((len(idf_source) + 1) / (df.get(token, 0) + 1)) + 1.0 for token in query_keywords}
        query_weight = sum(query_idf.values()) or 1.0
        scored: list[GraveyardMatch] = []
        for entry in entries:
            entry_keywords = {str(k) for k in entry.get("keywords", [])}
            entry_tokens = self._tokenize(f"{entry.get('summary', '')} {entry.get('reason', '')}")
            entry_files = {self._norm_path(p) for p in entry.get("files", [])}
            keyword_overlap = sorted(query_keywords & entry_keywords)
            file_overlap = sorted(query_files & entry_files)

            keyword_score = sum(query_idf[token] for token in keyword_overlap) / query_weight
            file_score = len(file_overlap) / max(1, len(query_files)) if query_files else 0.0
            token_jaccard_score = self._token_jaccard(query_token_set, set(entry_tokens))
            if (
                len(keyword_overlap) < self.config.min_keyword_overlap
                and not file_overlap
                and token_jaccard_score < self.config.similarity_threshold
            ):
                continue

            score = (keyword_score * 0.45) + (file_score * 0.25) + (token_jaccard_score * 0.30)
            if score < self.config.similarity_threshold:
                continue
            scored.append(
                GraveyardMatch(
                    entry_id=int(entry["id"]),
                    score=score,
                    summary=str(entry["summary"]),
                    reason=str(entry["reason"]),
                    files=list(entry["files"]),
                    keyword_overlap=keyword_overlap,
                    file_overlap=file_overlap,
                    token_jaccard_score=token_jaccard_score,
                    created_at=str(entry["created_at"]),
                )
            )

        scored.sort(key=lambda m: (m.score, m.entry_id), reverse=True)
        return scored[: (max_matches or self.config.max_matches)]

    def _load_candidate_entries(self, *, query_tokens: list[str]) -> list[dict[str, object]]:
        if not query_tokens:
            return self.store.list_graveyard(limit=200)
        candidates = self.store.list_graveyard_fts_candidates(tokens=query_tokens, limit=200, candidate_limit=80)
        if not candidates:
            return self.store.list_graveyard(limit=200)
        return candidates

    @staticmethod
    def _keywords(text: str) -> set[str]:
        return set(Graveyard._tokenize(text))

    @staticmethod
    def _tokenize(text: str) -> list[str]:
        tokens: list[str] = []
        for raw in _WORD_RE.findall(text):
            token = Graveyard._normalize_token(raw)
            if token:
                tokens.append(token)
        return tokens

    @staticmethod
    def _normalize_token(token: str) -> str:
        value = token.lower().strip("_")
        if len(value) <= 2:
            return ""
        if value.startswith("verif"):
            value = "verify"
        elif value.startswith("defenc") or value.startswith("defens"):
            value = "defend"
        if value.endswith("ies") and len(value) > 4:
            value = value[:-3] + "y"
        elif value.endswith("ing") and len(value) > 5:
            value = value[:-3]
        elif value.endswith("ed") and len(value) > 4:
            value = value[:-2]
        elif value.endswith("s") and len(value) > 3:
            value = value[:-1]
        return _SYNONYM_CANONICAL.get(value, value)

    @staticmethod
    def _token_jaccard(left: set[str], right: set[str]) -> float:
        if not left or not right:
            return 0.0
        union = left | right
        if not union:
            return 0.0
        return len(left & right) / len(union)

    @staticmethod
    def _norm_path(path: str) -> str:
        parts = [p for p in str(PurePosixPath(path)).split("/") if p not in {"", "."}]
        return "/".join(parts)


def explainability_warnings(matches: list[dict[str, Any]]) -> list[str]:
    if not matches:
        return []
    top = matches[0]
    summary = str(top.get("summary") or "").strip()
    score = top.get("score")
    token_jaccard_score = top.get("token_jaccard_score")
    keyword_overlap = [str(v).strip() for v in top.get("keyword_overlap", []) if str(v).strip()]
    file_overlap = [str(v).strip() for v in top.get("file_overlap", []) if str(v).strip()]
    parts = ["Top graveyard match"]
    if summary:
        parts.append(f"summary='{summary[:120]}'")
    if isinstance(score, (int, float)):
        parts.append(f"score={float(score):.3f}")
    if isinstance(token_jaccard_score, (int, float)):
        parts.append(f"token_jaccard={float(token_jaccard_score):.3f}")
    if keyword_overlap:
        parts.append("keyword_overlap=" + ",".join(keyword_overlap[:5]))
    if file_overlap:
        parts.append("file_overlap=" + ",".join(file_overlap[:3]))
    return ["; ".join(parts)]
```

### `cortex/retry.py`

```python
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

RETRYABLE_STATUSES: frozenset[str] = frozenset({"error", "failed", "fail"})
NON_RETRYABLE_REASONS: frozenset[str] = frozenset({"invariant_violation", "stop_gate_failure", "policy_violation", "challenge_failure", "permission_denied", "authentication_failure"})
CORRECTIVE_RETRYABLE: str = "corrective_retryable"
TERMINAL_HARD_GATE: str = "terminal_hard_gate"
_CORRECTIVE_CANONICAL: frozenset[str] = frozenset({"tool_error", "timeout", "shape_mismatch", "range_error", "format_error"})
_REASON_RETRY_LIMITS: Mapping[str, int] = {
    "timeout": 3,
    "tool_error": 3,
    "shape_mismatch": 2,
    "format_error": 2,
    "range_error": 1,
}
_OBJECTIVE_FILE_DELTA_KEYS: tuple[str, ...] = ("changed_files", "updated_files")
_OBJECTIVE_FILE_DELTA_SENSITIVE_REASONS: frozenset[str] = frozenset(
    {"shape_mismatch", "range_error", "format_error"}
)


@dataclass(slots=True)
class FailureVerdict:
    reason: str
    hard_stop: bool = False


@dataclass(slots=True)
class RetryVerdict:
    should_retry: bool
    hard_stop: bool
    failure_class: str
    reason: str
    budget_remaining: int
    budget_exhausted: bool
    decision_code: str
    failure_signature: str


def compute_retry_verdict(
    *,
    store: Any,
    session_id: str,
    payload: Mapping[str, Any],
    max_retries: int,
) -> RetryVerdict | None:
    failure = classify_failure(payload)
    if failure is None:
        return None
    reason = failure.reason
    reason_limit = reason_retry_limit(reason, default_limit=max_retries)
    attempts_state = store.get_retry_attempts(session_id, reason=reason)
    budget_state = _retry_budget_state(
        attempts=int(attempts_state["attempts"]),
        reason_attempts=int(attempts_state["reason_attempts"]),
        max_retries=max_retries,
        reason_limit=reason_limit,
    )
    signature = failure_signature(payload, reason=reason)
    file_delta_hash = objective_file_delta_hash(payload)
    objective_file_delta_sensitive = reason in _OBJECTIVE_FILE_DELTA_SENSITIVE_REASONS
    previous_file_delta_hash = (
        store.get_retry_delta_hash(session_id, reason, signature)
        if objective_file_delta_sensitive
        else None
    )
    remaining_session = int(budget_state["remaining"])
    remaining_reason = int(budget_state["reason_remaining"])
    remaining = int(budget_state["budget_remaining"])
    terminal_code = (
        "hard_stop"
        if failure.hard_stop
        else "reason_budget_exhausted"
        if remaining_reason <= 0
        else "session_budget_exhausted"
        if remaining_session <= 0
        else ""
    )
    if terminal_code:
        return RetryVerdict(
            should_retry=False,
            hard_stop=terminal_code == "hard_stop",
            failure_class=TERMINAL_HARD_GATE if terminal_code == "hard_stop" else CORRECTIVE_RETRYABLE,
            reason=reason,
            budget_remaining=remaining,
            budget_exhausted=remaining == 0 or terminal_code != "hard_stop",
            decision_code=terminal_code,
            failure_signature=signature,
        )

    if (
        objective_file_delta_sensitive
        and previous_file_delta_hash is not None
        and not previous_file_delta_hash
        and not file_delta_hash
    ):
        store.upsert_retry_delta_hash(
            session_id,
            reason=reason,
            failure_signature=signature,
            delta_hash=file_delta_hash,
        )
        return RetryVerdict(
            should_retry=False,
            hard_stop=False,
            failure_class=CORRECTIVE_RETRYABLE,
            reason=reason,
            budget_remaining=remaining,
            budget_exhausted=remaining == 0,
            decision_code="no_objective_file_delta",
            failure_signature=signature,
        )

    outcome = _consume_retry_with_budget(
        store=store,
        session_id=session_id,
        reason=reason,
        max_retries=max_retries,
        reason_limit=reason_limit,
    )
    if objective_file_delta_sensitive:
        store.upsert_retry_delta_hash(
            session_id,
            reason=reason,
            failure_signature=signature,
            delta_hash=file_delta_hash,
        )
    return RetryVerdict(
        should_retry=bool(outcome["consumed"]),
        hard_stop=False,
        failure_class=CORRECTIVE_RETRYABLE,
        reason=reason,
        budget_remaining=int(outcome["budget_remaining"]),
        budget_exhausted=bool(outcome["budget_exhausted"]),
        decision_code=str(outcome["decision_code"]),
        failure_signature=signature,
    )


def reason_retry_limit(reason: str, *, default_limit: int) -> int:
    return max(0, min(default_limit, int(_REASON_RETRY_LIMITS.get(reason, default_limit))))


def _retry_budget_state(
    *,
    attempts: int,
    reason_attempts: int,
    max_retries: int,
    reason_limit: int,
) -> dict[str, int | str]:
    session_limit = max(0, int(max_retries))
    reason_cap = max(0, int(reason_limit))
    session_attempts = max(0, int(attempts))
    reason_attempts = max(0, int(reason_attempts))
    remaining = max(0, session_limit - session_attempts)
    reason_remaining = max(0, reason_cap - reason_attempts)
    decision_code = "retry_allowed"
    if remaining <= 0:
        decision_code = "session_budget_exhausted"
    elif reason_remaining <= 0:
        decision_code = "reason_budget_exhausted"
    return {
        "attempts": session_attempts,
        "reason_attempts": reason_attempts,
        "remaining": remaining,
        "reason_remaining": reason_remaining,
        "budget_remaining": min(remaining, reason_remaining),
        "decision_code": decision_code,
    }


def _consume_retry_with_budget(
    *,
    store: Any,
    session_id: str,
    reason: str,
    max_retries: int,
    reason_limit: int,
) -> dict[str, int | bool | str]:
    for _ in range(16):
        attempts_state = store.get_retry_attempts(session_id, reason=reason)
        state = _retry_budget_state(
            attempts=int(attempts_state["attempts"]),
            reason_attempts=int(attempts_state["reason_attempts"]),
            max_retries=max_retries,
            reason_limit=reason_limit,
        )
        if state["decision_code"] != "retry_allowed":
            return {
                "consumed": False,
                "attempts": int(state["attempts"]),
                "reason_attempts": int(state["reason_attempts"]),
                "budget_remaining": int(state["budget_remaining"]),
                "decision_code": str(state["decision_code"]),
                "budget_exhausted": True,
            }

        write_outcome = store.try_increment_retry_attempts(
            session_id,
            reason=reason,
            expected_attempts=int(state["attempts"]),
            expected_reason_attempts=int(state["reason_attempts"]),
        )
        if bool(write_outcome["consumed"]):
            post = _retry_budget_state(
                attempts=int(write_outcome["attempts"]),
                reason_attempts=int(write_outcome["reason_attempts"]),
                max_retries=max_retries,
                reason_limit=reason_limit,
            )
            return {
                "consumed": True,
                "attempts": int(post["attempts"]),
                "reason_attempts": int(post["reason_attempts"]),
                "budget_remaining": int(post["budget_remaining"]),
                "decision_code": "retry_allowed",
                "budget_exhausted": int(post["budget_remaining"]) == 0,
            }

    final_attempts = store.get_retry_attempts(session_id, reason=reason)
    final_state = _retry_budget_state(
        attempts=int(final_attempts["attempts"]),
        reason_attempts=int(final_attempts["reason_attempts"]),
        max_retries=max_retries,
        reason_limit=reason_limit,
    )
    return {
        "consumed": False,
        "attempts": int(final_state["attempts"]),
        "reason_attempts": int(final_state["reason_attempts"]),
        "budget_remaining": int(final_state["budget_remaining"]),
        "decision_code": (
            str(final_state["decision_code"])
            if final_state["decision_code"] != "retry_allowed"
            else "retry_contention"
        ),
        "budget_exhausted": final_state["decision_code"] != "retry_allowed",
    }


def objective_file_delta_hash(payload: Mapping[str, Any]) -> str:
    files = _collect_objective_file_delta_files(payload)
    if not files:
        return ""
    return hashlib.sha256(
        json.dumps(files, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    ).hexdigest()


def failure_signature(payload: Mapping[str, Any], *, reason: str) -> str:
    canonical = {
        "reason": reason,
        "tool_name": _normalize_token(payload.get("tool_name")),
        "status": _normalize_token(payload.get("status")),
        "message": _normalize_token(payload.get("error") or payload.get("message") or payload.get("stderr"))[:240],
        "target_files": _normalize_files(payload.get("target_files")),
        "planned_files": _normalize_files(payload.get("planned_files")),
    }
    return hashlib.sha256(
        json.dumps(canonical, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def _canonical_reason(raw_reason: Any) -> str:
    token = re.sub(r"[^a-z0-9_]+", "_", re.sub(r"[\s\-]+", "_", str(raw_reason or "").lower().strip())).strip("_")
    if not token or token in _CORRECTIVE_CANONICAL:
        return token
    parts = set(token.split("_"))
    if {"shape", "mismatch"} <= parts:
        return "shape_mismatch"
    if {"range", "error"} <= parts:
        return "range_error"
    if {"format", "error"} <= parts:
        return "format_error"
    return "timeout" if "timeout" in parts else token


def classify_failure(payload: Mapping[str, Any]) -> FailureVerdict | None:
    if str(payload.get("status", "")).lower().strip() not in RETRYABLE_STATUSES:
        return None
    reason = _canonical_reason(payload.get("failure_reason") or payload.get("reason"))
    if reason in NON_RETRYABLE_REASONS:
        return FailureVerdict(reason=reason, hard_stop=True)
    if not reason:
        inferred = _canonical_reason(payload.get("error") or payload.get("message") or payload.get("stderr"))
        if inferred in _CORRECTIVE_CANONICAL:
            return FailureVerdict(reason=inferred)
        return FailureVerdict(reason="tool_error")
    if reason in _CORRECTIVE_CANONICAL:
        return FailureVerdict(reason=reason)
    return FailureVerdict(reason=reason, hard_stop=True)


def _normalize_token(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "").strip().lower())


def _normalize_files(value: Any) -> list[str]:
    if not isinstance(value, list):
        return []
    tokens = [str(item).strip() for item in value]
    return sorted({token for token in tokens if token})


def _collect_objective_file_delta_files(payload: Mapping[str, Any]) -> list[str]:
    files: list[str] = []
    for key in _OBJECTIVE_FILE_DELTA_KEYS:
        value = payload.get(key)
        if not isinstance(value, list):
            continue
        files.extend(str(item).strip() for item in value)
    return sorted({token for token in files if token})
```
