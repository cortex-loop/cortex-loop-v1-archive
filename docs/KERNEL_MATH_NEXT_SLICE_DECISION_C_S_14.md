# Kernel Math Next Slice Decision C-S-14

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_SLICE_C_S_13_AUDIT.md`.
- It is the current live next-slice artifact until a later implementation
  audit consumes it.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references once this note is consumed.

## 1. Why This Note Exists

After `C-S-13`, the branch returned to a clean slice boundary again. The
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
- `observed`: the branch is back at a clean slice boundary after `C-S-13`.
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

After `C-S-13`, the strongest surviving state/object pressure remains the broad
`StopPathOutcome` surface in `cortex/stop_runtime.py:49-68`. The strongest
nearby evidence-side competitor is still outward requirement-audit
`gap_entries` compatibility, not an internal typed-deficit seam.

## 4. Surviving Candidate Set

### Candidate S-14: Internal `StopPathOutcome.contract_diagnostic` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-68`
- local structured-stop diagnostic normalization in
  `cortex/stop_runtime.py:122-129`
- contract objective-gap taxonomy in `cortex/stop_signals.py:214-220`
- outward metadata/response emission and repair-target derivation in
  `cortex/stop_runtime.py:414-420`, `cortex/stop_runtime.py:473-477`, and
  `cortex/stop_runtime.py:558-606`
- canonical diagnostic constructor in `cortex/stop_contract.py:212-216`

**Current grounded reality**

- `observed`: `contract_diagnostic` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:59`.
- `observed`: the stored value is not controller state by itself; it is used
  after `run(...)` only for outward compatibility projections and repair-target
  `gap_description` in `cortex/stop_runtime.py:414-420`,
  `cortex/stop_runtime.py:473-477`, and `cortex/stop_runtime.py:593-606`.
- `observed`: the exact structured-stop cases already exist in the contract
  objective-gap namespace as `strict_message_fallback_rejected`,
  `trailer_fallback_rejected`, or `missing_structured_stop_fields` in
  `cortex/stop_signals.py:214-220`.
- `observed`: the repo already has a canonical constructor,
  `structured_stop_contract_diagnostic(...)`, that rebuilds the same diagnostic
  object from that case label in `cortex/stop_contract.py:212-216`.

**What it would remove**

- internal `StopPathOutcome.contract_diagnostic`

**What it leaves untouched**

- outward response/metadata `contract_diagnostic`
- outward `structured_stop_violation`
- contract repair-target `gap_description`
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- contract gap taxonomy in `cortex/stop_signals.py:214-220`

**Why it is viable**

- it removes one more stored stop-object field that is already encoded by
  current contract gap taxonomy;
- the surviving outward object can be rebuilt through one existing canonical
  helper rather than hand-built prose parsing;
- it pressures the mixed stop object directly instead of widening into outward
  compatibility changes.

**What it risks**

- if preserving outward compatibility requires inventing a synthetic diagnostic
  for `unknown_stop_failure`, the slice is not worth taking;
- if implementation has to parse human-readable `gap_description` text instead
  of current contract gap kinds, reject it;
- if the seam grows into broader stop-contract or contract taxonomy redesign
  rather than one stored field removal, reject it.

### Candidate B-8: Outward `requirement_audit_report["gap_entries"]` Compatibility Removal

**Exact seam**

- outward requirement-audit report assembly in `cortex/requirements.py:246-255`
- outward stop response emission in `cortex/stop_runtime.py:463-464`
- live outward proof in `tests/test_core.py:1521-1529`

**Current grounded reality**

- `observed`: internal requirement deficit state is already typed in
  `RequirementAuditEvaluation.details["gap_entries"]` and consumed typed by
  `_requirement_gap_entries(...)`
  (`cortex/requirements.py:19-25`, `cortex/requirements.py:76-95`,
  `cortex/stop_signals.py:251-270`).
- `observed`: the surviving `gap_entries` field on the outward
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
- there is still live outward contract proof expecting the field in
  `tests/test_core.py:1521-1529`, so this would spend the next slice on
  compatibility churn instead of the broader stop object.

## 5. Selected Slice

Selected winner:

- `Slice C-S-14 — internal StopPathOutcome.contract_diagnostic transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.contract_diagnostic`

Required invariants:

- outward response/metadata `contract_diagnostic` compatibility preserved
- outward `structured_stop_violation` compatibility preserved
- contract repair-target taxonomy and gap descriptions preserved
- hard verdict law unchanged
- bounded action set unchanged
- no stop-contract redesign
- no outward stop-response drift

Abort conditions:

- stop if preserving outward `contract_diagnostic` requires inventing a new
  diagnostic case for `unknown_stop_failure`;
- stop if derivation depends on parsing prose from warnings or existing
  `gap_description` text instead of current contract gap kinds;
- stop if the seam grows into broader stop-contract or contract taxonomy
  redesign rather than one internal field removal.

## 6. Why This Is The Best Next Move

This is the best next move because the surviving requirement-audit
`gap_entries` field is now outward compatibility only, while `StopPathOutcome`
still stores a structured-stop diagnostic that the live kernel already encodes
through contract gap taxonomy and a canonical diagnostic constructor.

So the next honest gain is not another outward wire-shape change. It is one
more bounded stop-object compression slice, provided the outward diagnostic can
be preserved by derivation from current contract-gap state rather than storage.
