# Kernel Math Next Slice Decision C-S-85

Date: 2026-03-13

Status note:

- This note defines the exact Phase 3 carrier boundary from the true
  post-Phase-2 branch state.
- It is a blocker artifact for explicit `C_t` ownership, not permission to
  start the Phase 3 runtime refactor in the same slice.
- It does not reopen the landed `kernel.action`, `kernel.signature`, or
  `kernel.state.memory` / `kernel.transition.next_memory` boundaries.

## 1. Purpose

This note fixes the exact carrier boundary that Phase 3 runtime work must use.

It answers:

- which exact fields belong in `CanonicalClaims`;
- which semantics stay on `ControlAction`, `TransitionResult`, and witness
  projection;
- whether public hard facts or canonical deficits enter `C_t` directly;
- which current primitives disappear first in `C1` and `C2`;
- whether Phase 3 should now be treated as `active` or remain `open`.

## 2. Grounded Current Reality

- `observed`: the live returned boundary is now
  `StopPathOutcome(kernel, evidence)` with
  `kernel = StopPathKernelBoundary(state, signature, transition, action, claims)`,
  but `claims` still carries only `session_status`
  (`docs/KERNEL_COMPLETION_MASTER_GUIDE.md:87-103`,
  `cortex/stop_runtime.py:94-125`).
- `observed`: the current shared outward claim surface is still reconstructed
  from three sibling carriers, not from an explicit canonical-claims object:
  `_project_stop_claim_surface(...)` reads `session_status` from `claims`,
  control posture from `action`, and progress residue from `transition`
  (`cortex/stop_runtime.py:754-780`).
- `observed`: `response_payload(...)` and `close_session_metadata(...)` still
  read claim-bearing public hard-fact and deficit fields directly from
  `kernel.state.hard_facts`, `kernel.state.objective_gap_signature`, and
  report-specific helpers rather than from `kernel.claims`
  (`cortex/stop_runtime.py:469-537`, `cortex/stop_runtime.py:575-639`).
- `observed`: the active guide already says Phase 3 must introduce
  `CanonicalClaims` and make payload builders, session-close metadata, and
  bridges consume `C_t` rather than raw `H`, `D`, or policy flags, but it does
  not yet fix the exact code-level field boundary for that carrier
  (`docs/KERNEL_COMPLETION_MASTER_GUIDE.md:199-217`).
- `observed`: the active formal outline already says `Sigma(H, D, M, R, A)`
  should carry hard verdict, public hard facts, and canonical deficits as
  claim-bearing semantics, while the live code still approximates that surface
  with only `session_status` on `kernel.claims`
  (`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:95-111`,
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:138-142`,
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:203-210`).

## 3. Exact Carrier Boundary Decision

### 3.1 `CanonicalClaims`

Chosen location:

- `CanonicalClaims` should replace `StopPathClaims` on the returned kernel
  boundary as `kernel.claims`

Why:

- `C_t` is not part of `K_t = (H_t, D_t, M_t)`, so it should not be nested
  inside `kernel.state`;
- the returned boundary already has explicit sibling carriers for `A_t` and
  `R_t`, so the smallest honest move is to replace the one-field claim carrier
  rather than widen the top-level boundary again;
- this keeps Phase 3 scoped to explicit claim ownership rather than reopening
  earlier carrier work.

### 3.2 Exact `CanonicalClaims` fields

Chosen exact fields:

- `session_status`
- `contract_gap_kind`
- `challenge_ok`
- `challenge_coverage_missing`
- `invariant_ok`
- `requirements_gate_gap`
- `requirement_audit_missing`
- `stuck_declared`
- `objective_gap_signature`

Field ownership rule:

- `session_status` is the surviving verdict core `B_t`;
- `contract_gap_kind`, `challenge_ok`, `challenge_coverage_missing`,
  `invariant_ok`, `requirements_gate_gap`, `requirement_audit_missing`, and
  `stuck_declared` are the public hard-fact summaries from `H_t` that current
  payload and metadata surfaces still expose as top-level claim-bearing fields;
- `objective_gap_signature` enters `C_t` directly as the public canonical
  deficit surface from `D_t`, using the same typed shape already embodied by
  the returned `kernel.state.objective_gap_signature`.

Why this is the smallest honest set:

- it is bigger than the current one-field `session_status` carrier, so it
  actually earns Phase 3 rather than renaming the old field;
- it does not duplicate raw `ControlAction` or raw `TransitionResult`;
- it does not invent a second public-deficit summary when the repo already has
  one explicit canonical deficit surface.

### 3.3 What stays out of `CanonicalClaims`

Remain on `ControlAction`:

- `recommend_revert`
- `stop_stage`

Remain on `TransitionResult`:

- `objective_gap_state`
- `next_memory`
- outward `objective_gap_unchanged_attempts` as compatibility projection from
  `next_memory`

Remain witness or compatibility projection rather than entering `C_t`:

- `objective_gap_reason`
- `feedback_mode`
- `terminate_session`
- `proceed`
- `enforcement_pass`
- `requirement_audit_gap`
- `truth_claims_gap`
- `requirement_audit_ok`
- `truth_claims_ok`
- `contract_diagnostic`
- challenge diagnostics and category summaries
- repair targets

Why:

- `recommend_revert` and `stop_stage` are already the explicit bounded `A_t`
  carrier and should not be copied back into claims;
- `objective_gap_state` is the surviving `R_t` field and should not be copied
  into claims before any stronger top-level compression is earned;
- `objective_gap_reason`, `feedback_mode`, `terminate_session`, `proceed`, and
  `enforcement_pass` are deterministic output projections over the already
  landed `C_t` / `A_t` / `R_t` boundary, not irreducible claim-core transport;
- `requirement_audit_gap`, `truth_claims_gap`, `requirement_audit_ok`, and
  `truth_claims_ok` are report-specific witness summaries rather than the
  kernel's canonical requirement/truth claim core; the claim-bearing kernel read
  remains `requirements_gate_gap` plus the typed requirement/truth slices inside
  `objective_gap_signature`.

## 4. Chosen Returned Boundary After Phase 3

The exact target boundary is:

- `StopPathOutcome(kernel, evidence)`
- `kernel = StopPathKernelBoundary(state, signature, transition, action, claims)`
- `state = (hard_facts, objective_gap_signature, memory)`
- `signature = StopSignature`
- `transition = TransitionResult(objective_gap_state, next_memory)`
- `action = ControlAction(recommend_revert, stop_stage)`
- `claims = CanonicalClaims(session_status, contract_gap_kind, challenge_ok, challenge_coverage_missing, invariant_ok, requirements_gate_gap, requirement_audit_missing, stuck_declared, objective_gap_signature)`

This means:

- `kernel.claims` becomes the explicit public claim-bearing quotient over the
  returned hard-fact and deficit carriers;
- `kernel.action` and `kernel.transition` remain separate sibling carriers and
  are still consumed jointly at projection time rather than copied into claims;
- the returned evidence boundary remains unchanged in this blocker slice.

## 5. First Implementation Slices

### 5.1 `C1`

`C1` should be the carrier introduction slice:

- replace `StopPathClaims(session_status)` with `CanonicalClaims(...)`
- build `kernel.claims` from explicit hard facts plus explicit
  `objective_gap_signature`
- switch the shared outward claim helper to read `CanonicalClaims` instead of
  the one-field `StopPathClaims`

Exact current primitives that disappear first in `C1`:

- `StopPathClaims.session_status` as the complete returned claim carrier
- `_build_stop_path_claims(...)` returning only `session_status`
- `StopPathRunner.canonical_claims(...)` as a one-field wrapper over
  `final_verdict(...)`

What does not disappear first:

- `kernel.action`
- `kernel.transition`
- the shared `_project_stop_claim_surface(...)` compatibility helper itself

### 5.2 `C2`

`C2` should be the projection-adoption slice:

- make `response_payload(...)`, `close_session_metadata(...)`, and bridge-facing
  stop projections consume `kernel.claims` for claim-bearing public hard-fact
  and deficit fields
- leave witness/report projections on evidence and the existing projection
  helpers

Exact current primitives that disappear first in `C2`:

- direct claim-bearing reads of `kernel.state.hard_facts` in
  `response_payload(...)` and `close_session_metadata(...)` for
  `challenge_ok`, `challenge_coverage_missing`, `invariant_ok`,
  `requirements_gate_gap`, `requirement_audit_missing`, `stuck_declared`,
  `structured_stop_violation`, and `strict_message_fallback_violation`
- direct top-level claim-bearing serialization of `objective_gap_signature` from
  `kernel.state.objective_gap_signature`

What should not disappear in `C2`:

- witness/report serializers such as `challenge_report`,
  `requirement_audit_report`, and `truth_claims_report`
- witness-only projection helpers for diagnostics, warnings, repair targets,
  loop similarity, and objective-gap reason prose

## 6. Consequence

Phase 3 should now be marked `active`, not `open`.

Why:

- the remaining blocker was exact `CanonicalClaims` ownership, and this note
  resolves it from live repo truth;
- the first disappearing primitives are now explicit for both the carrier
  introduction slice (`C1`) and the projection-adoption slice (`C2`);
- no stronger blocker still beats this object-model boundary from the current
  post-Phase-2 state.

This does not mean:

- Phase 3 implementation is already landed;
- `ControlAction` or `TransitionResult` should be collapsed back into claims;
- witness-boundary work should begin in the same slice;
- theorem re-close, adapter work, or release work is now opened.
