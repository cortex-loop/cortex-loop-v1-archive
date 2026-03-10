# Kernel Math Next Slice Decision C-S-12

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_SLICE_C_S_11_AUDIT.md`.
- It is now consumed decision provenance after
  `docs/KERNEL_MATH_SLICE_C_S_12_AUDIT.md`.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use `docs/KERNEL_MATH_SLICE_C_S_12_AUDIT.md` for live
  post-implementation references.

## 1. Why This Note Exists

After `C-S-11`, the branch returned to a clean slice boundary again. The
campaign rebaseline still says the next move must come from fresh candidate
comparison rather than implementation momentum
(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:310-339`).

The remaining pressure is now:

- state/object-model structure is still the main structural elegance gap;
- evidence-side outward `gap_entries` compatibility still survives, but it is
  now farther from the core than the remaining mixed stop-object transport.

So the next question is:

- which remaining primitive disappearance best improves the kernel now without
  reopening runtime/product drift?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: the branch is back at a clean slice boundary after `C-S-11`.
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

After `C-S-11`, the strongest surviving state/object pressure remains the broad
`StopPathOutcome` surface in `cortex/stop_runtime.py:49-70`. The strongest
nearby evidence-side competitor is now outward requirement-audit
`gap_entries` compatibility, not an internal typed-deficit seam.

## 4. Surviving Candidate Set

### Candidate S-12: Internal `StopPathOutcome.git_snapshot` Transport Removal

**Exact seam**

- session-start baseline capture in `cortex/core.py:125-130`
- session metadata loader in `cortex/core_helpers.py:27-39`
- internal stop-path loading and storage in `cortex/stop_runtime.py:116-119`
  and `cortex/stop_runtime.py:357-358`
- outward metadata emission in `cortex/stop_runtime.py:417-418`

**Current grounded reality**

- `observed`: `git_snapshot` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:60`.
- `observed`: stop-path execution still loads the session-start baseline
  snapshot from session metadata in `cortex/stop_runtime.py:116-119`.
- `observed`: after `run(...)`, the field is not used for internal controller
  logic or outward stop responses; it is only forwarded into close-session
  metadata in `cortex/stop_runtime.py:417-418`.
- `observed`: the same baseline snapshot is already persisted at SessionStart in
  `cortex/core.py:125-130` and is directly recoverable through
  `session_metadata(...)` in `cortex/core_helpers.py:27-39`.

**What it would remove**

- internal `StopPathOutcome.git_snapshot`

**What it leaves untouched**

- outward metadata `git_snapshot`
- session-scoped truth-claim modified-file verification
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- objective-gap relation/state law in `cortex/stop_signals.py:97-177`

**Why it is viable**

- it removes one more stored stop-object provenance field with no controller
  role after `run(...)`;
- it directly pressures the remaining broad outcome transport named in the
  ideal formalism;
- preserving the outward metadata field should require only boundary derivation
  from already-persisted session metadata, not another git probe.

**What it risks**

- if preserving the outward metadata field requires extra git probing or broad
  parallel transport, the slice is not worth taking;
- if implementation pressure spreads into truth-claim delta redesign or session
  lifecycle redesign, reject it.

### Candidate B-6: Outward `requirement_audit_report["gap_entries"]` Compatibility Removal

**Exact seam**

- outward requirement-audit report assembly in `cortex/requirements.py:246-255`
- outward stop response emission in `cortex/stop_runtime.py:464-469`
- live outward proof in `tests/test_requirements.py:75-95` and
  `tests/test_core.py:1521-1530`

**Current grounded reality**

- `observed`: internal requirement deficit state is already typed in
  `RequirementAuditEvaluation.details["gap_entries"]` and consumed typed by
  `_requirement_gap_entries(...)`
  (`cortex/requirements.py:19-25`, `cortex/requirements.py:76-95`,
  `cortex/stop_signals.py:251-270`).
- `observed`: the surviving `gap_entries` field on the outward
  `requirement_audit_report` is now compatibility-only.
- `observed`: current assisted consumer logic reads requirement `errors`, not
  `gap_entries`, in `cortex_ops_cli/gemini_hooks.py:218-223`.

**What it would remove**

- outward `requirement_audit_report["gap_entries"]`

**Why it loses**

- it is now mostly outward payload drift, not internal kernel compression;
- it yields less mathematical gain than shrinking `StopPathOutcome`, because the
  internal requirement deficit representation is already typed and canonical;
- there is no current authority pressure to spend the next slice on outward
  report shape instead of the remaining broad stop object.

## 5. Selected Slice

Selected winner:

- `Slice C-S-12 — internal StopPathOutcome.git_snapshot transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.git_snapshot`

Required invariants:

- outward metadata `git_snapshot` compatibility preserved
- session-scoped modified-file verification semantics unchanged
- no extra git probes at stop time
- hard verdict law unchanged
- bounded action set unchanged
- no truth-claim delta redesign
- no outward stop-response drift

Abort conditions:

- stop if preserving the outward metadata field requires extra git probes;
- stop if the slice forces new broad session/store transport rather than one
  bounded boundary derivation;
- stop if the seam grows into truth-claim delta redesign rather than one
  internal field removal.

## 6. Why This Is The Best Next Move

This is the best next move because the remaining evidence-side `gap_entries`
surface is outward compatibility only, while `StopPathOutcome` still stores a
baseline snapshot that the controller itself does not need after `run(...)`.

So the next honest gain is not another outward wire-shape change. It is one
more bounded stop-object compression slice, provided the baseline snapshot can
be preserved at the metadata boundary without new probes or broad transport.
