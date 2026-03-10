# Kernel Math Next Slice Decision C-S-26

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_41.md`.
- It is now consumed decision provenance after implementation audit
  `docs/KERNEL_MATH_SLICE_C_S_26_AUDIT.md`.
- It is a decision artifact, not a release note or a license to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-41`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object rather than the next weaker evidence residue
or heuristic seam (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_41.md:181-216`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-41`.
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
`TruthClaimsEvaluation.diagnostics`, because outward truth-claims report data
already carries the same diagnostic surface and the current stop object still
duplicates it only for post-run metadata, response, and repair-target helpers.

## 4. Surviving Candidate Set

### Candidate S-26: Remove Post-Run `TruthClaimsEvaluation.diagnostics` Transport

**Exact seam**

- post-run truth-claims diagnostics transport through the returned outcome in
  `cortex/stop_runtime.py:307-312`
- metadata/response consumers in `cortex/stop_runtime.py:407-409` and
  `cortex/stop_runtime.py:503-506`
- repair-target consumer in `cortex/stop_runtime.py:1115-1118`
- canonical outward truth surface already carried by `TruthClaimsEvaluation.report`
  in `cortex/requirements.py:228-239`

**Current grounded reality**

- `observed`: `TruthClaimsEvaluation.report` already carries outward
  `diagnostics`, `warnings`, `errors`, `gap_entries`, and the truth-claims
  verdict in `cortex/requirements.py:228-239`.
- `observed`: after `run(...)`, `truth_claims.diagnostics` is read only by
  outward metadata, outward response, and repair-target description helpers in
  `cortex/stop_runtime.py:407-409`, `cortex/stop_runtime.py:503-506`, and
  `cortex/stop_runtime.py:1115-1118`.
- `inferred`: once the truth-claims report and typed `gap_entries` are already
  present, post-run `diagnostics` are redundant state/object transport rather
  than kernel state.

**What it would remove**

- post-run transport of `TruthClaimsEvaluation.diagnostics` through
  `StopPathOutcome`
- reliance on that nested field for metadata/response payloads and repair-target
  gap-description derivation when the same diagnostic truth already exists in
  `truth_claims.report["diagnostics"]`

**What it leaves untouched**

- canonical typed `truth_claims.gap_entries`
- outward `truth_claims_report`
- outward `truth_claims_diagnostics`
- truth-claims taxonomy
- truth-claims warning wording
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it makes the returned stop object smaller without weakening truth-claims gap
  truth;
- it removes a nested transport field that no longer carries live stop-time
  kernel information after report assembly;
- it keeps Cortex's humane-executive / hard-enforcement product mission
  central because outward truth-claims explanation remains unchanged.

**What it risks**

- if any live post-run path still needs truth-claims diagnostics not already
  preserved by `report["diagnostics"]`, reject it;
- if preserving outward metadata or repair-target description requires keeping
  the nested diagnostics field as a distinct post-run truth source, reject it.

### Candidate S-27: Remove Post-Run `RequirementAuditEvaluation.diagnostics` Transport

**Exact seam**

- post-run requirement diagnostics transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- metadata/response consumers in `cortex/stop_runtime.py:403-405` and
  `cortex/stop_runtime.py:503-504`
- repair-target consumer in `cortex/stop_runtime.py:1063-1066`
- outward requirement report already carrying diagnostics in
  `cortex/requirements.py:250-258`

**Current grounded reality**

- `observed`: `RequirementAuditEvaluation.report` already carries outward
  `diagnostics` in `cortex/requirements.py:250-258`.
- `observed`: requirement diagnostics are also still transported separately on
  the returned stop object and consumed post-run by metadata, response, and
  repair-target helpers.
- `inferred`: this is also a real redundant transport seam, but it loses
  slightly from this boundary because `RequirementAuditEvaluation` still owns
  post-run `missing` and warning semantics not present in the public report,
  making the truth-claims diagnostics seam the cleaner next deletion.

**What it would remove**

- post-run `RequirementAuditEvaluation.diagnostics` transport

**Why it loses**

- it is viable, but it is the weaker candidate from this boundary because the
  requirement-audit object remains more mixed after `C-S-25` than the
  truth-claims object does;
- removing truth-claims diagnostics first is the cleaner minimal step toward a
  smaller returned stop object.

## 5. Selected Slice

Selected winner:

- `Slice C-S-26 — remove post-run TruthClaimsEvaluation.diagnostics transport`

Exact primitives expected to disappear:

- post-run transport of `TruthClaimsEvaluation.diagnostics` through
  `StopPathOutcome`
- reliance on `truth_claims.diagnostics` after `run(...)` when
  `truth_claims.report["diagnostics"]` already carries the same outward truth

Required invariants:

- outward `truth_claims_report` compatibility preserved
- outward `truth_claims_diagnostics` preserved
- truth-claims taxonomy preserved
- truth-claims warnings preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live post-run consumer still needs diagnostics only available on
  `truth_claims.diagnostics`;
- stop if preserving current outward metadata or repair-target wording requires
  a separate nested diagnostics field;
- stop if the slice widens into truth-claims report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly redundant nested
state transport from the stop-time object without spending the slice on richer
report objects that still own live humane and policy behavior.

The truth-claims report already preserves the outward explanation and typed
truth-claims deficit state already remains canonical. So this slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by removing
  post-run transport that no longer belongs to the kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving truth-claims explanation while shrinking internal state.

The nearby requirement-diagnostics candidate loses because it is still slightly
less clean from this boundary: the requirement-audit object retains more
non-report post-run truth than the truth-claims object does.
