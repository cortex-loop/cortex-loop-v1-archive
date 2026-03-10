# Kernel Math Next Slice Decision C-S-13

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_SLICE_C_S_12_AUDIT.md`.
- It is the current live next-slice artifact until a later implementation
  audit consumes it.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references once this note is consumed.

## 1. Why This Note Exists

After `C-S-12`, the branch returned to a clean slice boundary again. The
campaign rebaseline still says the next move must come from fresh candidate
comparison rather than implementation momentum
(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:310-339`).

The remaining pressure is now:

- state/object-model structure is still the main structural elegance gap;
- outward requirement-audit `gap_entries` compatibility still survives, but it
  is farther from the kernel core than the remaining mixed stop-object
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
- `observed`: the branch is back at a clean slice boundary after `C-S-12`.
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

After `C-S-12`, the strongest surviving state/object pressure remains the broad
`StopPathOutcome` surface in `cortex/stop_runtime.py:49-69`. The strongest
nearby evidence-side competitor is now outward requirement-audit
`gap_entries` compatibility, not an internal typed-deficit seam.

## 4. Surviving Candidate Set

### Candidate S-13: Internal `StopPathOutcome.strict_message_fallback_violation` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-69`
- local strict-fallback detection and contract normalization in
  `cortex/stop_runtime.py:120-131`
- objective-gap construction in `cortex/stop_runtime.py:242-272` and
  `cortex/stop_signals.py:207-220`
- outward metadata emission and repair-target derivation in
  `cortex/stop_runtime.py:420-427` and `cortex/stop_runtime.py:546-595`

**Current grounded reality**

- `observed`: `strict_message_fallback_violation` is still stored on
  `StopPathOutcome` in `cortex/stop_runtime.py:61`.
- `observed`: during `run(...)`, the stop path already normalizes strict
  message-fallback rejection into `contract_diagnostic` when needed in
  `cortex/stop_runtime.py:123-131`.
- `observed`: the contract gap taxonomy already distinguishes this exact case
  as `strict_message_fallback_rejected` in
  `cortex/stop_signals.py:214-220`.
- `observed`: after `run(...)`, the field is not part of the hard verdict law;
  it survives only to project outward metadata and to select the contract
  repair-target kind in `cortex/stop_runtime.py:427` and
  `cortex/stop_runtime.py:586-595`.

**What it would remove**

- internal `StopPathOutcome.strict_message_fallback_violation`

**What it leaves untouched**

- outward metadata `strict_message_fallback_violation`
- contract repair-target distinction between invalid message fallback and other
  structured-stop failures
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- objective-gap relation/state law in `cortex/stop_signals.py:97-177`

**Why it is viable**

- it removes one more stored stop-object field that is already encoded by
  other carried contract evidence;
- the same distinction is already present in both `contract_diagnostic` and the
  contract objective-gap namespace, so later projections should be derivable
  without preserving a separate stored flag;
- it pressures the mixed stop object directly instead of widening into outward
  compatibility changes.

**What it risks**

- if preserving outward metadata or repair-target `contract_kind` requires new
  parallel transport rather than bounded derivation, the slice is not worth
  taking;
- if implementation depends on parsing human-readable diagnostic text instead of
  current typed/taxonomic signals, reject it;
- if the seam grows into stop-contract redesign rather than one stored field
  removal, reject it.

### Candidate B-7: Outward `requirement_audit_report["gap_entries"]` Compatibility Removal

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

- `Slice C-S-13 — internal StopPathOutcome.strict_message_fallback_violation transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.strict_message_fallback_violation`

Required invariants:

- outward metadata `strict_message_fallback_violation` compatibility preserved
- contract repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no stop-contract redesign
- no outward stop-response drift

Abort conditions:

- stop if preserving outward metadata or repair-target `contract_kind`
  requires adding new parallel transport;
- stop if the derivation would depend on parsing prose from
  `gap_description` or warning strings instead of current typed/taxonomic
  signals;
- stop if the seam grows into broader stop-contract or objective-gap redesign
  rather than one internal field removal.

## 6. Why This Is The Best Next Move

This is the best next move because the surviving requirement-audit
`gap_entries` field is now outward compatibility only, while
`StopPathOutcome` still stores a fallback-specific contract flag that the live
kernel already encodes elsewhere.

So the next honest gain is not another outward wire-shape change. It is one
more bounded stop-object compression slice, provided the invalid-message-fallback
distinction can be preserved by derivation from current contract evidence rather
than storage.
