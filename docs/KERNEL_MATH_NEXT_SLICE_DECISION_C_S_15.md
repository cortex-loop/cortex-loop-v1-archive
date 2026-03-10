# Kernel Math Next Slice Decision C-S-15

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_SLICE_C_S_14_AUDIT.md`.
- It is the current live next-slice artifact until a later implementation
  audit consumes it.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references once this note is consumed.

## 1. Why This Note Exists

After `C-S-14`, the branch returned to a clean slice boundary again. The
campaign rebaseline still says the next move must come from fresh candidate
comparison rather than implementation momentum
(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:310-339`).

The remaining pressure is now:

- state/object-model structure is still the main structural elegance gap;
- outward requirement-audit `gap_entries` compatibility still survives, but it
  remains farther from the kernel core than the remaining mixed stop-object
  transport.

So the next question is:

- which remaining primitive disappearance best improves the kernel now without
  reopening runtime/product drift?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: the branch is back at a clean slice boundary after `C-S-14`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The campaign-level rebaseline still says the remaining major areas are:

1. evidence / deficit representation
2. state / object-model structure
3. heuristic / policy rationalization

(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:268-301`)

The ideal formalism still says later slices should delete broad mixed outcome
transport that is not part of irreducible `X_t = (B_t, D_t, M_t)` where
possible (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`,
`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:336-350`).

After `C-S-14`, the strongest surviving state/object pressure remains the broad
`StopPathOutcome` surface in `cortex/stop_runtime.py:49-67`. The strongest
nearby evidence-side competitor is still outward requirement-audit
`gap_entries` compatibility, not a new internal typed-deficit seam.

## 4. Surviving Candidate Set

### Candidate S-15: Internal `StopPathOutcome.stuck_declaration` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-67`
- stop-contract normalization in `cortex/stop_contract.py:82-99` and
  `cortex/stop_contract.py:151-175`
- live stop verdict/objective-gap consumption in
  `cortex/stop_runtime.py:286-316` and `cortex/stop_runtime.py:320-334`
- outward metadata/response emission in
  `cortex/stop_runtime.py:415-416` and `cortex/stop_runtime.py:474-475`
- live outward proof in `tests/test_core.py:1866-1914`

**Current grounded reality**

- `observed`: `stuck_declaration` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:59`.
- `observed`: the kernel already consumes only the boolean fact
  `stop_contract.stuck_declaration is not None` during verdict and
  objective-gap-state classification in `cortex/stop_runtime.py:286-316` and
  `cortex/stop_runtime.py:320-334`.
- `observed`: the full declaration object is already normalized once at the
  contract layer in `cortex/stop_contract.py:82-99` and
  `cortex/stop_contract.py:151-175`.
- `observed`: after `run(...)`, the stored value is only echoed outward as
  `stuck_declared` / `stuck_declaration` in
  `cortex/stop_runtime.py:415-416` and `cortex/stop_runtime.py:474-475`.

**What it would remove**

- internal `StopPathOutcome.stuck_declaration`

**What it leaves untouched**

- outward response/metadata `stuck_declared`
- outward response/metadata `stuck_declaration`
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- stop-contract normalization in `cortex/stop_contract.py:151-175`
- objective-gap-state semantics for truthful stuck declarations

**Why it is viable**

- it removes one more stored stop-object field that already survives on
  `stop_contract`, which both outward boundary methods already receive;
- the controller does not need the full object after `run(...)`, only the
  normalized boolean fact already consumed directly from `stop_contract`;
- it pressures the mixed stop object directly without widening into outward
  compatibility changes.

**What it risks**

- if preserving outward `stuck_declaration` requires reparsing raw payload data
  or duplicating stop-contract normalization, reject it;
- if implementation has to widen `response_payload(...)` or
  `close_session_metadata(...)` with new state transport instead of reusing the
  existing `stop_contract`, reject it;
- if the seam grows into stop-contract redesign or stuck-policy redesign rather
  than one stored field removal, reject it.

### Candidate B-8: Outward `requirement_audit_report["gap_entries"]` Compatibility Removal

**Exact seam**

- outward requirement-audit report assembly in `cortex/requirements.py:246-255`
- outward stop response emission in `cortex/stop_runtime.py:463-464`
- live outward proof in `tests/test_core.py:1521-1529`

**Current grounded reality**

- `observed`: internal requirement deficit state is already typed in
  `RequirementAuditEvaluation.details["gap_entries"]` and consumed typed by
  `_requirement_gap_entries(...)`
  (`cortex/requirements.py:16-22`, `cortex/requirements.py:74-82`,
  `cortex/stop_signals.py:251-270`).
- `observed`: the surviving `gap_entries` field on outward
  `requirement_audit_report` is now compatibility-only in
  `cortex/requirements.py:246-255`.
- `observed`: current assisted consumer logic reads requirement `errors`, not
  `gap_entries`, in `cortex_ops_cli/gemini_hooks.py:218-223`.

**What it would remove**

- outward `requirement_audit_report["gap_entries"]`

**Why it loses**

- it is now mostly outward payload drift, not internal kernel compression;
- it yields less mathematical gain than shrinking `StopPathOutcome`, because
  the internal requirement deficit representation is already typed and
  canonical;
- it would spend the next slice on compatibility churn instead of the broader
  stop object, which the current formalism still identifies as the main
  structural pressure.

## 5. Selected Slice

Selected winner:

- `Slice C-S-15 — internal StopPathOutcome.stuck_declaration transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.stuck_declaration`

Required invariants:

- outward response/metadata `stuck_declared` compatibility preserved
- outward response/metadata `stuck_declaration` compatibility preserved
- hard verdict law unchanged
- bounded action set unchanged
- stop-contract stuck normalization unchanged
- objective-gap-state semantics for truthful stuck declarations unchanged
- no outward stop-response drift

Abort conditions:

- stop if preserving outward `stuck_declaration` requires reparsing raw payload
  fields instead of reusing `stop_contract.stuck_declaration`;
- stop if implementation duplicates `_resolve_stuck_declaration(...)` or adds a
  second normalization path;
- stop if the seam grows into broader stop-contract or stuck-policy redesign
  rather than one internal field removal.

## 6. Why This Is The Best Next Move

This is the best next move because the surviving requirement-audit
`gap_entries` field is now outward compatibility only, while `StopPathOutcome`
still stores a normalized `stuck_declaration` object that the live kernel
already carries on `stop_contract` and only consumes as a boolean fact during
controller decisions.

So the next honest gain is not another outward wire-shape change. It is one
more bounded stop-object compression slice, provided the outward stuck surfaces
can be preserved by derivation from existing normalized contract state rather
than storage.
