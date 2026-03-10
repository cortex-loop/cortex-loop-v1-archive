# Kernel Math Next Slice Decision C-S-34

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_58.md`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_34_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-58`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or heuristic seam
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_58.md:173-219`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-58`.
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
exact remaining pressure is now the post-run transport of `InvariantReport.ok`,
because the returned stop object still carries that boolean only for post-run
metadata, warning aggregation, repair-target construction, and verdict
recomputation, while the same truth is already recoverable from the canonical
invariant result surface in `cortex/invariants.py:35-52`.

## 4. Surviving Candidate Set

### Candidate S-34: Remove Post-Run `InvariantReport.ok` Transport

**Exact seam**

- post-run invariant `ok` transport through the returned outcome in
  `cortex/stop_runtime.py:314-317`
- post-run consumers in `cortex/stop_runtime.py:367-388`,
  `cortex/stop_runtime.py:700-704`,
  `cortex/stop_runtime.py:885-909`,
  `cortex/stop_runtime.py:1235-1242`, and
  `cortex/core.py:398`
- canonical outward invariant surface already carried by
  `InvariantReport.results` and `InvariantReport.to_dict()` in
  `cortex/invariants.py:35-52`

**Current grounded reality**

- `observed`: after `C-S-33`, post-run `outcome.invariant_report.had_errors`
  is already gone, but `outcome.invariant_report.ok` still feeds metadata,
  warning aggregation, repair-target construction, and verdict recomputation.
- `observed`: the canonical invariant result surface already records the same
  underlying truth in `InvariantReport.results` in `cortex/invariants.py:35-52`.
- `observed`: `InvariantRunner.run(...)` already sets `ok=False` whenever a
  result status is `fail`, `error`, or `missing` in
  `cortex/invariants.py:104-121`.
- `inferred`: from this boundary, `ok` is now the cleanest remaining invariant
  boolean that still looks like redundant post-run transport rather than
  irreducible stop-time state.

**What it would remove**

- post-run transport of `InvariantReport.ok` through `StopPathOutcome`
- reliance on `outcome.invariant_report.ok` after `run(...)` when the same
  post-run truth can be derived from the surviving invariant report surface

**What it leaves untouched**

- outward `invariant_report.results`
- outward `invariant_report.diagnostics`
- outward `invariant_report.had_errors`
- outward `invariant_report.recommend_revert`
- invariant taxonomy
- invariant repair-target taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes one nested post-run boolean that no longer carries unique kernel
  truth after invariant result assembly;
- it is smaller and cleaner from this boundary than the still-policy-coupled
  `recommend_revert` seam;
- it continues shrinking the returned stop object toward explicit stop-time
  state without widening into report redesign.

**What it risks**

- if preserving outward `invariant_report["ok"]` requires a broader invariant
  report redesign rather than one bounded derivation helper, reject it;
- if custom or no-result invariant cases cannot preserve prior outward `ok`
  semantics honestly, reject it;
- if post-run readers still need stored `ok` as unique truth rather than
  report-derived truth, reject it.

### Candidate S-35: Remove Post-Run `InvariantReport.recommend_revert` Transport

**Exact seam**

- post-run invariant `recommend_revert` transport through the returned outcome
  in `cortex/stop_runtime.py:314-317`
- post-run consumers in `cortex/stop_runtime.py:242`,
  `cortex/stop_runtime.py:290`, and
  `cortex/stop_runtime.py:892-909`

**Current grounded reality**

- `observed`: `recommend_revert` still feeds stop-law recomputation.
- `observed`: unlike `ok`, it depends not only on invariant outcomes but also
  on hook policy in `cortex/invariants.py:101` and `cortex/invariants.py:123`.

**Why it loses**

- it is more entangled than `ok` because it requires policy replay rather than
  a narrower truth derivation;
- from this boundary it is not the smallest honest next cut.

### Candidate S-36: Remove Post-Run `RequirementAuditEvaluation.warnings` Transport

**Exact seam**

- post-run requirement warnings transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- warning aggregation consumer in `cortex/stop_runtime.py:698-701`

**Current grounded reality**

- `observed`: post-run requirement warnings are still read directly by
  `_derived_stop_warnings(...)`.
- `observed`: the outward requirement report does not preserve a `warnings`
  field in `cortex/requirements.py:246-255`.

**Why it loses**

- it is less clean from this boundary because removing it would require a
  broader outward warning redesign or a new requirement-warning derivation
  path;
- from this boundary that widens beyond the smallest honest state/object
  deletion.

## 5. Selected Slice

Selected winner:

- `Slice C-S-34 — remove post-run InvariantReport.ok transport`

Exact primitives expected to disappear:

- post-run transport of `InvariantReport.ok` through `StopPathOutcome`
- reliance on `outcome.invariant_report.ok` after `run(...)` when the same
  post-run truth is derivable from the surviving invariant report surface

Required invariants:

- outward `invariant_report.ok` preserved
- outward `invariant_report.results` preserved
- outward `invariant_report.diagnostics` preserved
- outward `invariant_report.had_errors` preserved
- outward `invariant_report.recommend_revert` preserved
- invariant repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving outward `invariant_report.ok` requires broader invariant
  report redesign;
- stop if custom or no-result invariant cases cannot preserve prior outward
  semantics honestly;
- stop if the slice widens into invariant policy replay instead of a bounded
  state/object deletion.

## 6. Why This Is The Best Next Move

`C-S-34` is the strongest next bounded slice because it removes a redundant
post-run invariant truth carrier without widening into report redesign or
policy replay.

It beats closure from this boundary because the returned stop object still
contains a clearer removable primitive than any remaining evidence or heuristic
seam.
