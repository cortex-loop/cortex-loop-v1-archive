# Kernel Math Next Slice Decision C-S-16

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_SLICE_C_S_15_AUDIT.md`.
- It is the current live next-slice artifact until a later implementation
  audit consumes it.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references once this note is consumed.

## 1. Why This Note Exists

After `C-S-15`, the branch returned to a clean slice boundary again. The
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
- `observed`: the branch is back at a clean slice boundary after `C-S-15`.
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

After `C-S-15`, the strongest surviving state/object pressure remains the broad
`StopPathOutcome` surface in `cortex/stop_runtime.py:49-66`. The strongest
nearby evidence-side competitor is still outward requirement-audit
`gap_entries` compatibility, not a new internal typed-deficit seam.

## 4. Surviving Candidate Set

### Candidate S-16: Internal `StopPathOutcome.required_requirement_ids` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-66`
- live requirement-id reconciliation during `run(...)` in
  `cortex/stop_runtime.py:180-187`
- outward metadata/response emission in
  `cortex/stop_runtime.py:410-411` and `cortex/stop_runtime.py:467`
- existing boundary reconciliation already performed in `cortex/core.py:404-413`
- live outward proof in `tests/test_core.py:1513-1538` and
  `tests/test_core.py:1570-1622`

**Current grounded reality**

- `observed`: `required_requirement_ids` is still stored on `StopPathOutcome`
  in `cortex/stop_runtime.py:58`.
- `observed`: the reconciled ids are needed during `run(...)` for requirement
  evaluation and objective-gap construction in `cortex/stop_runtime.py:180-187`
  and `cortex/stop_runtime.py:204-269`.
- `observed`: after `run(...)`, the stored list is used only for outward
  response/metadata projection in `cortex/stop_runtime.py:410-411` and
  `cortex/stop_runtime.py:467`.
- `observed`: `core.py` already recomputes the same reconciliation at the
  close-session boundary to derive `required_requirement_ids_source` in
  `cortex/core.py:404-413`, so the boundary already has the information needed
  to derive the outward id list without storing it on the outcome.

**What it would remove**

- internal `StopPathOutcome.required_requirement_ids`

**What it leaves untouched**

- outward response/metadata `required_requirement_ids`
- outward metadata `required_requirement_ids_source`
- requirement-audit enforcement semantics
- requirement gap taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`

**Why it is viable**

- it removes one more stored stop-object field whose post-`run(...)` role is
  only compatibility projection;
- the required reconciliation already exists in one boundary location, so this
  slice can reuse that decision rather than inventing a new one;
- it pressures the mixed stop object directly without widening into outward
  compatibility changes.

**What it risks**

- if preserving outward `required_requirement_ids` requires adding a second
  independent reconciliation path, reject it;
- if implementation widens into requirement-contract redesign rather than one
  stored field removal, reject it;
- if the seam requires carrying both stored ids and newly passed ids in
  parallel for compatibility, reject it.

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

- `Slice C-S-16 — internal StopPathOutcome.required_requirement_ids transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.required_requirement_ids`

Required invariants:

- outward response/metadata `required_requirement_ids` compatibility preserved
- outward metadata `required_requirement_ids_source` compatibility preserved
- requirement-audit enforcement semantics unchanged
- requirement gap taxonomy unchanged
- hard verdict law unchanged
- bounded action set unchanged
- no requirement-contract redesign
- no outward stop-response drift

Abort conditions:

- stop if implementation introduces a second independent required-id
  reconciliation path instead of reusing the existing boundary reconciliation;
- stop if preserving outward `required_requirement_ids` requires keeping the
  stored outcome field in parallel with newly passed boundary data;
- stop if the seam grows into broader requirement-contract or requirement-audit
  redesign rather than one internal field removal.

## 6. Why This Is The Best Next Move

This is the best next move because the surviving requirement-audit
`gap_entries` field is now outward compatibility only, while `StopPathOutcome`
still stores a reconciled `required_requirement_ids` list that the repo already
recomputes at the close-session boundary to emit
`required_requirement_ids_source`.

So the next honest gain is not another outward wire-shape change. It is one
more bounded stop-object compression slice, provided the outward id surfaces
can be preserved by reusing the existing reconciliation decision rather than
storing the list on the outcome.
