# Kernel Math Next Slice Decision C-S-32

Date: 2026-03-10

Status note:

- This note recorded the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_54.md`.
- It now serves as consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_32_AUDIT.md`.

## 1. Why This Note Exists

After `C-F-54`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or heuristic seam
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_54.md:173-219`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-54`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove mixed
transport that no longer belongs to the stop-time kernel object
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the post-run transport of
`RequirementAuditEvaluation.missing`, because the returned stop object still
transports that boolean only for post-run metadata, response payloads, and
verdict recomputation, while the same truth is now derivable from the
surviving report/no-report boundary plus `objective_gap_signature`.

## 4. Surviving Candidate Set

### Candidate S-32: Remove Post-Run `RequirementAuditEvaluation.missing` Transport

**Exact seam**

- post-run requirement-missing transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- post-run consumers in `cortex/stop_runtime.py:412`,
  `cortex/stop_runtime.py:515`,
  `cortex/stop_runtime.py:771-776`,
  `cortex/stop_runtime.py:858-867`, and
  `cortex/core.py:394-398`
- canonical requirement gap signature already carried in
  `cortex/stop_runtime.py:320-325` and
  `cortex/stop_runtime.py:373-375`

**Current grounded reality**

- `observed`: when the requirement audit is optional and absent,
  `RequirementAuditEvaluation.report` is `None` and `missing=False` in
  `cortex/requirements.py:61-74`.
- `observed`: when the requirement audit is required and absent,
  `RequirementAuditEvaluation.report` is also `None` but `details["gap_entries"]`
  encode missing requirement deficits in `cortex/requirements.py:47-60`.
- `observed`: those typed missing deficits already feed
  `objective_gap_signature["requirements"]` before the returned outcome is
  assembled through `cortex/stop_runtime.py:224-234` and
  `cortex/stop_signals.py:230-239`.
- `observed`: after `C-S-31`, post-run `requirement_audit_missing` is the main
  remaining requirement boolean transported through the returned stop object.
- `inferred`: from this boundary, `missing` is now derivable post-run from
  `requirement_audit.report is None` plus the surviving requirement
  `objective_gap_signature`, so the nested boolean no longer looks like
  irreducible stop-time state.

**What it would remove**

- post-run transport of `RequirementAuditEvaluation.missing` through
  `StopPathOutcome`
- reliance on `requirement_audit.missing` after `run(...)` when the same
  post-run truth can be derived from the already-carried report/no-report
  boundary plus requirement gap signature

**What it leaves untouched**

- canonical typed requirement `gap_entries`
- outward `requirement_audit_report`
- outward `requirement_audit_missing`
- outward `requirement_audit_gap`
- outward `requirements_gate_gap`
- requirement taxonomy
- requirement warnings
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes one nested post-run boolean that no longer carries unique kernel
  truth after report assembly and gap-signature assembly;
- it makes the returned stop object smaller without weakening
  requirement-missing truth;
- it advances the returned kernel object toward explicit stop-time state rather
  than outward compatibility churn.

**What it risks**

- if any live post-run consumer still needs `requirement_audit.missing` as
  unique truth rather than signature-derived truth, reject it;
- if deriving missing from `report is None` plus requirement gap signature
  changes the optional-absent or required-absent behavior, reject it.

### Candidate S-33: Remove Post-Run `RequirementAuditEvaluation.warnings` Transport

**Exact seam**

- post-run requirement warnings transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- warning aggregation consumer in `cortex/stop_runtime.py:685-687`

**Current grounded reality**

- `observed`: post-run requirement warnings are still read directly by
  `_derived_stop_warnings(...)` in `cortex/stop_runtime.py:685-687`.
- `observed`: the outward requirement report does not preserve a `warnings`
  field in `cortex/requirements.py:246-255`.
- `inferred`: unlike requirement missing, requirement warnings are not yet a
  clean redundant transport because they still own unique outward warning text
  after `run(...)`.

**What it would remove**

- post-run `RequirementAuditEvaluation.warnings` transport

**Why it loses**

- it is less clean from this boundary because removing it would require a
  broader outward warning redesign or a new requirement-warning derivation
  path;
- from this boundary that would widen the slice beyond the smallest honest
  state/object deletion.

### Candidate S-34: Remove Post-Run `ChallengeReport` Transport

**Exact seam**

- post-run `challenge_report` transport through `StopPathOutcome` in
  `cortex/stop_runtime.py:314-325`
- post-run consumers in metadata, response, warnings, repair-targets, and
  executive recording across `cortex/stop_runtime.py` and `cortex/core.py`

**Current grounded reality**

- `observed`: `challenge_report` still owns report-present humane evidence,
  active categories, and outward response shape in
  `cortex/challenges.py:17-30` and `cortex/stop_runtime.py:380-407`.
- `inferred`: this is still broader and less bounded than the requirement
  missing seam from the current boundary.

**What it would remove**

- post-run `challenge_report` transport

**Why it loses**

- it is a broader redesign candidate, not the smallest honest next cut;
- from this boundary it loses decisively to the cleaner requirement-missing
  boolean seam.

## 5. Selected Slice

Selected winner:

- `Slice C-S-32 — remove post-run RequirementAuditEvaluation.missing transport`

Exact primitives expected to disappear:

- post-run transport of `RequirementAuditEvaluation.missing` through
  `StopPathOutcome`
- reliance on `requirement_audit.missing` after `run(...)` when the same
  post-run truth is derivable from `requirement_audit.report is None` plus the
  requirement gap signature

Required invariants:

- outward `requirement_audit_report` compatibility preserved
- outward `requirement_audit_missing` preserved
- outward `requirement_audit_gap` preserved
- outward `requirements_gate_gap` preserved
- requirement taxonomy preserved
- requirement warnings preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live post-run consumer still needs `requirement_audit.missing`
  as unique truth rather than signature-derived truth;
- stop if the optional-absent or required-absent requirement cases are not
  preserved exactly;
- stop if the slice widens into requirement-report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly redundant nested
post-run boolean from the stop-time object without spending the slice on a
broader warning redesign or a larger challenge-report reduction.

The returned outcome already carries the requirement gap signature and the
report/no-report boundary. So this slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by removing
  post-run transport that no longer belongs to the kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving requirement explanation while shrinking internal state.

The nearby warnings and challenge-report candidates lose because they still own
unique humane output or broader evidence transport from this boundary.
