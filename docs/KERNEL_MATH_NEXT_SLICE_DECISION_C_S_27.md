# Kernel Math Next Slice Decision C-S-27

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_43.md`.
- It is now consumed decision provenance after implementation audit
  `docs/KERNEL_MATH_SLICE_C_S_27_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-43`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object rather than the next weaker evidence residue
or heuristic seam (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_43.md:173-205`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-43`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove mixed
transport that no longer belongs to the stop-time kernel object
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the post-run transport of
`RequirementAuditEvaluation.diagnostics`, because the requirement audit report
already carries the same outward diagnostic surface and the returned stop object
still duplicates it only for post-run metadata, response, and repair-target
helpers.

## 4. Surviving Candidate Set

### Candidate S-27: Remove Post-Run `RequirementAuditEvaluation.diagnostics` Transport

**Exact seam**

- post-run requirement diagnostics transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- metadata/response consumers in `cortex/stop_runtime.py:410-411` and
  `cortex/stop_runtime.py:510-511`
- repair-target consumer in `cortex/stop_runtime.py:1082-1085`
- canonical outward requirement surface already carried by
  `minimal_requirement_audit_report(...)` in `cortex/requirements.py:246-255`

**Current grounded reality**

- `observed`: `RequirementAuditEvaluation.report` already carries outward
  `diagnostics` in `cortex/requirements.py:246-255`.
- `observed`: after `run(...)`, `requirement_audit.diagnostics` is read only by
  outward metadata, outward response, and repair-target description helpers in
  `cortex/stop_runtime.py:410-411`,
  `cortex/stop_runtime.py:510-511`, and
  `cortex/stop_runtime.py:1082-1085`.
- `inferred`: once the requirement report already preserves the same outward
  diagnostic truth, post-run `diagnostics` are redundant state/object transport
  rather than kernel state.

**What it would remove**

- post-run transport of `RequirementAuditEvaluation.diagnostics` through
  `StopPathOutcome`
- reliance on that nested field for metadata/response payloads and repair-target
  gap-description derivation when the same diagnostic truth already exists in
  `requirement_audit.report["diagnostics"]`

**What it leaves untouched**

- canonical typed requirement `gap_entries`
- outward `requirement_audit_report`
- outward `requirement_audit_diagnostics`
- requirement taxonomy
- requirement warning wording
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it makes the returned stop object smaller without weakening
  requirement-gap truth;
- it removes a nested transport field that no longer carries live stop-time
  kernel information after report assembly;
- it keeps Cortex's humane-executive / hard-enforcement product mission
  central because outward requirement explanation remains unchanged.

**What it risks**

- if any live post-run path still needs diagnostics not already preserved by
  `report["diagnostics"]`, reject it;
- if preserving outward metadata or repair-target description requires keeping
  the nested diagnostics field as a distinct post-run truth source, reject it.

### Candidate S-28: Remove Post-Run `RequirementAuditEvaluation.warnings` Transport

**Exact seam**

- post-run requirement warnings transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- warning aggregation consumer in `cortex/stop_runtime.py:685`

**Current grounded reality**

- `observed`: post-run requirement warnings are still read directly by
  `_derived_stop_warnings(...)` in `cortex/stop_runtime.py:685`.
- `observed`: the outward requirement report does not preserve a `warnings`
  field in `cortex/requirements.py:246-255`.
- `inferred`: unlike requirement diagnostics, requirement warnings are not yet a
  clean redundant transport because they still own unique outward warning text
  after `run(...)`.

**What it would remove**

- post-run `RequirementAuditEvaluation.warnings` transport

**Why it loses**

- it is less clean from this boundary because removing it would require a
  broader outward warning redesign or a new warning derivation path;
- from this boundary that would widen the slice beyond the smallest honest
  state/object deletion.

## 5. Selected Slice

Selected winner:

- `Slice C-S-27 — remove post-run RequirementAuditEvaluation.diagnostics transport`

Exact primitives expected to disappear:

- post-run transport of `RequirementAuditEvaluation.diagnostics` through
  `StopPathOutcome`
- reliance on `requirement_audit.diagnostics` after `run(...)` when
  `requirement_audit.report["diagnostics"]` already carries the same outward
  truth

Required invariants:

- outward `requirement_audit_report` compatibility preserved
- outward `requirement_audit_diagnostics` preserved
- requirement taxonomy preserved
- requirement warnings preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live post-run consumer still needs diagnostics only available on
  `requirement_audit.diagnostics`;
- stop if preserving current outward metadata or repair-target wording requires
  a separate nested diagnostics field;
- stop if the slice widens into requirement report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly redundant nested state
transport from the stop-time object without spending the slice on a richer
warning redesign that still owns unique outward humane text.

The requirement report already preserves the outward diagnostics and typed
requirement deficit state already remains canonical. So this slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by removing
  post-run transport that no longer belongs to the kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving requirement explanation while shrinking internal state.

The nearby warnings candidate loses because it is still less clean from this
boundary: requirement warnings are still unique post-run humane output and are
not yet preserved by the public requirement report.
