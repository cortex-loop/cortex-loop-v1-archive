# Kernel Math Next Slice Decision C-S-31

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_52.md`.
- It is now consumed decision provenance after implementation audit
  `docs/KERNEL_MATH_SLICE_C_S_31_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-52`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or heuristic seam
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_52.md:173-219`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-52`.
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
`RequirementAuditEvaluation.gap`, because the requirement report already
preserves the same outward boolean truth through `report["ok"]`, while the
returned stop object still transports `gap` only for post-run metadata,
response, and `requirements_gate_gap` recomputation.

## 4. Surviving Candidate Set

### Candidate S-31: Remove Post-Run `RequirementAuditEvaluation.gap` Transport

**Exact seam**

- post-run requirement-gap boolean transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- post-run consumers in `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:412-413`,
  `cortex/stop_runtime.py:516-518`, and
  `cortex/core.py:394-396`
- canonical outward requirement surface already carried by
  `minimal_requirement_audit_report(...)` in `cortex/requirements.py:246-255`

**Current grounded reality**

- `observed`: when requirement audit data is present, the canonical public
  report already carries `ok`, `errors`, `gap_entries`, and diagnostics in
  `cortex/requirements.py:246-255`.
- `observed`: after `run(...)`, `requirement_audit.gap` is read only by
  post-run metadata, post-run response payloads, and
  `requirements_gate_gap` composition in
  `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:412-413`,
  `cortex/stop_runtime.py:516-518`, and
  `cortex/core.py:394-396`.
- `observed`: `_derived_requirement_audit_ok(...)` already derives the same
  post-run audit truth from `report["ok"]` plus `missing` in
  `cortex/stop_runtime.py:771-776`.
- `inferred`: once the report already preserves `ok` and the surviving
  `missing` carrier disambiguates the no-report case, post-run
  `requirement_audit.gap` is redundant stop-object transport rather than
  irreducible stop-time state.

**What it would remove**

- post-run transport of `RequirementAuditEvaluation.gap` through
  `StopPathOutcome`
- reliance on `requirement_audit.gap` after `run(...)` when the same post-run
  truth can be derived from `requirement_audit.report` plus `missing`

**What it leaves untouched**

- canonical typed requirement `gap_entries`
- outward `requirement_audit_report`
- outward `requirement_audit_diagnostics`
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
  truth after report assembly;
- it makes the returned stop object smaller without weakening
  requirement-gap truth;
- it advances the returned kernel object toward explicit stop-time state rather
  than outward compatibility churn.

**What it risks**

- if any live post-run consumer still needs `requirement_audit.gap` as unique
  truth rather than report-derived truth, reject it;
- if deriving requirement gap from `report["ok"]` plus `missing` changes the
  no-report behavior, reject it.

### Candidate S-32: Remove Post-Run `RequirementAuditEvaluation.missing` Transport

**Exact seam**

- post-run requirement-missing transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- post-run consumers in `cortex/stop_runtime.py:412`,
  `cortex/stop_runtime.py:515`,
  `cortex/stop_runtime.py:774-776`, and
  `cortex/core.py:394-396`

**Current grounded reality**

- `observed`: when the requirement audit is optional and absent,
  `RequirementAuditEvaluation.report` is `None` and `missing=False` in
  `cortex/requirements.py:67-74`.
- `observed`: when the requirement audit is required and absent,
  `RequirementAuditEvaluation.report` is also `None` but `missing=True` in
  `cortex/requirements.py:47-66`.
- `inferred`: `missing` is not yet cleanly derivable from surviving post-run
  state, so it is not the smallest honest cut from this boundary.

**What it would remove**

- post-run `RequirementAuditEvaluation.missing` transport

**Why it loses**

- it is not yet cleanly derivable without widening into additional state or
  report redesign;
- from this boundary it loses decisively to the cleaner post-run
  requirement-gap boolean seam.

### Candidate S-33: Remove Post-Run `RequirementAuditEvaluation.warnings` Transport

**Exact seam**

- post-run requirement warnings transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- warning aggregation consumer in `cortex/stop_runtime.py:685`

**Current grounded reality**

- `observed`: post-run requirement warnings are still read directly by
  `_derived_stop_warnings(...)` in `cortex/stop_runtime.py:685`.
- `observed`: the outward requirement report does not preserve a `warnings`
  field in `cortex/requirements.py:246-255`.
- `inferred`: unlike requirement gap, requirement warnings are not yet a clean
  redundant transport because they still own unique outward warning text after
  `run(...)`.

**What it would remove**

- post-run `RequirementAuditEvaluation.warnings` transport

**Why it loses**

- it is less clean from this boundary because removing it would require a
  broader outward warning redesign or a new requirement-warning derivation
  path;
- from this boundary that would widen the slice beyond the smallest honest
  state/object deletion.

## 5. Selected Slice

Selected winner:

- `Slice C-S-31 — remove post-run RequirementAuditEvaluation.gap transport`

Exact primitives expected to disappear:

- post-run transport of `RequirementAuditEvaluation.gap` through
  `StopPathOutcome`
- reliance on `requirement_audit.gap` after `run(...)` when the same post-run
  truth is derivable from `requirement_audit.report` plus `missing`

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

- stop if any live post-run consumer still needs `requirement_audit.gap` as
  unique truth rather than report-derived truth;
- stop if the no-report requirement case is not preserved exactly;
- stop if the slice widens into requirement-report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly redundant nested
post-run boolean from the stop-time object without spending the slice on a
broader warning redesign or on the more entangled `missing` carrier.

The requirement report already preserves outward audit truth and the surviving
`missing` field already disambiguates the no-report case. So this slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by removing
  post-run transport that no longer belongs to the kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving requirement explanation while shrinking internal state.

The nearby `missing` and `warnings` candidates lose because they still own
unique or more entangled post-run truth from this boundary.
