# Kernel Implementation Dossier

Status: critique-support synthesis for the live kernel snapshot on `codex/kernel-math-method-hardening` at `3eee93b1d9f643382bfa997c26f179ef7bc2b14e`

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

This dossier exists to let another agent critique the kernel as it currently is,
without having to reconstruct the live boundary from many scattered files.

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
of cooperating modules.

Core runtime and semantics:

- `cortex/core.py`
- `cortex/stop_runtime.py`
- `cortex/stop_policy.py`
- `cortex/stop_signals.py`
- `cortex/requirements.py`
- `cortex/objective_gap_entries.py`

Supportive but still kernel-adjacent layers:

- `cortex/executive.py`
- `cortex/graveyard.py`
- `cortex/retry.py`

Adapter-facing realization layers that should remain downstream of kernel truth:

- `cortex_ops_cli/gemini_hooks.py`
- `cortex_ops_cli/openai_app_server_bridge.py`

The active formal docs treat the current returned stop boundary in
`cortex/stop_runtime.py` as the closest live embodiment of the kernel, but not
yet the final minimal kernel object (`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:155-171`,
`docs/KERNEL_MATH_PAPER_DRAFT.md:132-150`, `docs/KERNEL_MATH_PAPER_DRAFT.md:364-380`).

## 3. End-To-End Runtime Flow

The live product flow is:

1. `SessionStart`
2. `PreToolUse`
3. `PostToolUse`
4. `Stop`

`cortex/core.py` is the orchestration shell around those hooks.

### 3.1 SessionStart

`CortexKernel.on_session_start(...)` in `cortex/core.py:122-225` does not issue
stop verdicts. It prepares humane support around the stop kernel:

- loads genome/config and store state
- records session metadata and git snapshot
- computes foundation warnings
- looks up graveyard matches
- injects identity / Part A / learned executive material when enabled
- builds completion preview and evidence expectation

This is executive-layer support, not claim-core stop truth.

### 3.2 PreToolUse / PostToolUse

`CortexKernel.on_pre_tool_use(...)` in `cortex/core.py:227-269` applies tool
blocklist and foundation warnings.

`CortexKernel.on_post_tool_use(...)` in `cortex/core.py:282-364` records tool
events, graveyard similarity warnings, and bounded retry verdicts.

Again, these are bounded support/control surfaces around the stop kernel rather
than the stop kernel itself.

### 3.3 Stop

`CortexKernel.on_stop(...)` in `cortex/core.py:366-475` is the main kernel entry
point. It:

- normalizes the stop contract
- records the stop event
- calls `StopPathRunner.run(...)`
- closes the session with kernel-derived metadata
- returns kernel-derived warnings and response payload

This is where the repo's current live kernel boundary is assembled and then
projected outward.

## 4. The Live Returned Boundary

The current returned stop object is in `cortex/stop_runtime.py:60-112`.

It is:

- `StopPathOutcome(kernel, evidence)`

Where:

- `kernel` is a `StopPathKernelBoundary(state, transition, claims)`
- `evidence` is optional `StopPathEvidence(...)`

The current kernel carrier is therefore already split into:

- `kernel.state`
- `kernel.transition`
- `kernel.claims`

And the current evidence carrier is separate and optional.

This is already much stronger than the older mixed-boundary runtime, but the
formal docs still say it is explicit rather than final-minimal
(`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:155-171`).

## 5. Current Kernel Data Model

### 5.1 `StopPathKernelState`

Defined in `cortex/stop_runtime.py:60-63`.

Current fields:

- `hard_facts: StopPathHardFacts`
- `objective_gap_signature: dict[str, list[ObjectiveGapEntry]]`

Interpretation:

- `hard_facts` is the closest live embodiment of hard-gate truth
- `objective_gap_signature` is the closest live embodiment of canonical deficit
  state

### 5.2 `StopPathTransition`

Defined in `cortex/stop_runtime.py:71-75`.

Current fields:

- `stop_attempt_signature`
- `objective_gap_state`
- `objective_gap_unchanged_attempts`

Interpretation:

- current stop signature for bounded dynamics support
- current progress relation / residue
- bounded unchanged-gap memory update output

### 5.3 `StopPathClaims`

Defined in `cortex/stop_runtime.py:77-80`.

Current fields:

- `session_status`
- `recommend_revert`

Interpretation:

- the returned claim-core has already been compressed down to a very small
  explicit surface
- the current live question is not whether this carrier exists, but whether
  `recommend_revert` is still true claim-core transport or should someday become
  a more explicit control/policy carrier

### 5.4 `StopPathEvidence`

Defined in `cortex/stop_runtime.py:65-68`.

Current optional carriers:

- `challenge_report`
- `invariant_report`
- `requirement_audit`
- `truth_claims`

Important late-phase improvement already landed:

- `StopPathOutcome.evidence` is absent when all four carriers are absent
  (`cortex/stop_runtime.py:714-733`)

So the empty top-level evidence envelope is already gone.

## 6. How The Stop Kernel Is Computed

Inside `StopPathRunner.run(...)` in `cortex/stop_runtime.py:149-363`, the live
kernel path is:

1. Resolve challenge coverage evidence
2. Evaluate requirement audit payload
3. Evaluate truth claims payload
4. Run invariants if configured
5. Build `stop_attempt_signature`
6. Build canonical `objective_gap_signature`
7. Build `StopPathHardFacts`
8. Compute stop verdict from policy plus hard facts
9. Build transition state
10. Recompute final verdict against explicit transition
11. Build returned claim core
12. Build returned evidence bundle

This means the live kernel is not merely the response payload. The response
payload is projected from this returned kernel/evidence boundary.

## 7. The Main Semantic Modules

### 7.1 Hard Facts And Verdict Law

`cortex/stop_policy.py` defines:

- `StopPathHardFacts` in `cortex/stop_policy.py:6-22`
- `StopVerdict` in `cortex/stop_policy.py:24-29`
- `compute_stop_outcome(...)` in `cortex/stop_policy.py:31-90`

What it currently does:

- computes `session_status`
- computes `recommend_revert`
- computes `stop_stage`

Important current truth:

- `recommend_revert` still depends on external policy/config inputs plus hard
  facts (`cortex/stop_policy.py:31-40`, `cortex/stop_policy.py:75-89`)
- `stop_stage` is also policy/control shaped, but it is not carried in returned
  claims; it is projected later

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

### 7.3 Requirement And Truth Evaluation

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

### 7.4 Projection Layer

The central projection helper is `_project_stop_claim_surface(...)` in
`cortex/stop_runtime.py:654-682`.

It derives outward control/claim fields from returned `claims` plus returned
`transition`.

That helper currently derives:

- `session_status`
- `enforcement_pass`
- `feedback_mode`
- `terminate_session`
- `stop_stage`
- `objective_gap_state`
- `objective_gap_unchanged_attempts`
- `objective_gap_reason`
- `recommend_revert`
- `proceed`

This is one of the most important current kernel facts:

- the live outward stop/control surface is already a projection over the returned
  boundary rather than a second parallel claim carrier

## 8. What Is Claim-Core, What Is Evidence, What Is Projection

At the current boundary, the cleanest live reading is:

Claim-core transport:

- `kernel.claims.session_status`
- `kernel.claims.recommend_revert`

Transition residue / bounded dynamics support:

- `kernel.transition.stop_attempt_signature`
- `kernel.transition.objective_gap_state`
- `kernel.transition.objective_gap_unchanged_attempts`

Hard facts and deficits:

- `kernel.state.hard_facts`
- `kernel.state.objective_gap_signature`

Evidence / witness transport:

- the optional carriers inside `StopPathEvidence`

Projection-only outward compatibility/control fields:

- `stop_stage`
- `feedback_mode`
- `terminate_session`
- `proceed`
- `enforcement_pass`
- outward requirement/truth string `gap_entries`

This is exactly why recent decisions scoped:

- outward requirement/truth string `gap_entries` as compatibility residue
- `recommend_revert` as the surviving policy-shaped claim-core control bit

## 9. Where Policy Enters

The live kernel is not policy-free.

The key policy-dependent seam is `compute_stop_outcome(...)` in
`cortex/stop_policy.py:31-90`.

Given:

- `mode`
- challenge gate settings
- requirement gate settings
- hard facts
- reconsider / terminate flags

the function returns:

- `session_status`
- `recommend_revert`
- `stop_stage`

Current late-phase reality:

- `recommend_revert` is the remaining returned claim-core field whose value still
  depends on external policy inputs, not on returned kernel state alone
- this is why local compression of `kernel.claims` is currently blocked
- current state/object-model debt is therefore not just field clutter; it is an
  ownership question around control/policy representation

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

The active formal surface says:

- adapter preservation is still an active theorem family
- Gemini and OpenAI assisted currently have bounded local preservation theorems
- those theorems support one shared adapter control core plus runtime-specific
  residue

So the current implementation dossier should be read this way:

- kernel truth is computed in the stop path
- executive support and adapters realize that truth with bounded host-specific
  shaping
- if a bridge adds meaning the kernel does not own, that is drift, not product
  philosophy

## 12. Current Strengths

The live kernel is materially stronger than it used to be.

Most important current strengths:

- explicit returned split between kernel boundary and optional evidence boundary
- explicit hard facts carrier
- explicit typed canonical deficit transport
- explicit transition residue carrier
- smaller claim-core carrier
- one shared outward claim projection helper
- bounded adapter-preservation theorems on key shipped bridge surfaces
- many older evidence/report compatibility fields already pushed to projection
  or removed entirely

This means the kernel is now mathematically discussable without inventing a
fictional architecture.

## 13. Current Unresolved Design Debt

The most important remaining debt is not hidden.

It is:

- the returned stop object is still not the final explicit kernel object
- `recommend_revert` is still policy-shaped surviving claim-core transport
- no whole top-level returned transport is yet honestly removable from the
  current boundary
- evidence/deficit outward string compatibility has been scoped as residue under
  current constraints, not fully eliminated
- heuristic support remains transparent but hand-set rather than mathematically
  compressed

In short: the repo is no longer confused about where the debt is. But the debt
still exists.

## 14. Questions For An External Critic

If another agent is critiquing this kernel, the most useful questions are:

1. Is the current returned boundary the smallest honest live kernel boundary, or
   is one stronger top-level transport reduction already visible?
2. Is `kernel.claims.recommend_revert` genuinely claim-core transport under the
   current `A_t` / `C_t` reading, or is it actually compatibility residue being
   carried too long?
3. Is the current projection split between returned claims/transition and
   outward control summaries mathematically clean enough, or still hiding a
   missing first-class policy/control boundary?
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
- not yet the final explicit kernel object

The cleanest one-line description is:

- Cortex currently has an explicit returned stop boundary with kernel state,
  transition residue, a small claim core, and optional witness evidence, but it
  still has unresolved policy-boundary debt around surviving claim-core control
  and therefore is not yet the final mathematically minimal kernel.
