# Kernel Math Next Slice Decision C-S-33

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_56.md`.
- It is now consumed decision provenance after implementation audit
  `docs/KERNEL_MATH_SLICE_C_S_33_AUDIT.md`.
- It is not a release note or permission to widen the kernel.

## 1. Why This Note Exists

After `C-F-56`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or heuristic seam
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_56.md:173-219`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-56`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove mixed stop
object transport that no longer belongs to the returned kernel object
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the post-run transport of
`InvariantReport.had_errors`, because the returned stop object still carries
that boolean through `cortex/stop_runtime.py:314-317`, while no post-run
kernel reader consumes it and the same truth is derivable from invariant
`results` in `cortex/invariants.py:100-120`.

## 4. Surviving Candidate Set

### Candidate S-33: Remove Post-Run `InvariantReport.had_errors` Transport

**Exact seam**

- `InvariantReport.had_errors` field and outward serialization in
  `cortex/invariants.py:35-52`
- post-run transport through `StopPathOutcome.invariant_report` in
  `cortex/stop_runtime.py:314-317`
- canonical invariant result statuses already carried in
  `cortex/invariants.py:100-120`
- outward `invariant_report` projection in `cortex/stop_runtime.py:520`

**Current grounded reality**

- `observed`: `InvariantRunner.run(...)` still computes `had_errors` directly
  from invariant `results` in `cortex/invariants.py:100-120`.
- `observed`: after `run(...)`, no post-run kernel reader in
  `cortex/stop_runtime.py` or `cortex/core.py` consumes
  `outcome.invariant_report.had_errors`.
- `observed`: the returned stop object still transports the boolean inside the
  nested invariant report via `cortex/stop_runtime.py:314-317`.
- `observed`: outward `invariant_report` still serializes `had_errors`
  directly from the field in `cortex/invariants.py:44-52`.
- `inferred`: from this boundary, `had_errors` has become pure post-run nested
  transport rather than irreducible stop-time state.

**What it would remove**

- post-run transport of `InvariantReport.had_errors` through the returned stop
  object
- reliance on stored `had_errors` for outward invariant serialization when the
  same truth is derivable from `results`

**What it leaves untouched**

- invariant execution semantics
- invariant result recording
- outward `invariant_report.results`
- outward `invariant_report.diagnostics`
- outward `invariant_report.had_errors`
- invariant repair-target taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes one live nested post-run boolean that no longer carries unique
  kernel truth after invariant result assembly;
- it keeps the humane outward invariant report intact by deriving
  `had_errors` from canonical `results` at serialization time;
- it is smaller and cleaner than the nearby invariant `ok` and
  `recommend_revert` candidates.

**What it risks**

- if preserving outward `invariant_report.had_errors` requires adding a new
  parallel transport field elsewhere, reject it;
- if direct `InvariantRunner.run(...)` behavior changes, reject it;
- if the slice widens into broader invariant-report redesign, reject it.

### Candidate S-34: Remove Post-Run `InvariantReport.ok` Transport

**Exact seam**

- invariant `ok` field and outward serialization in
  `cortex/invariants.py:35-52`
- post-run readers in `cortex/stop_runtime.py:385`,
  `cortex/stop_runtime.py:700`, `cortex/stop_runtime.py:889`, and
  `cortex/stop_runtime.py:1232`
- verdict recomputation input in `cortex/stop_runtime.py:889`

**Current grounded reality**

- `observed`: post-run `invariant_report.ok` is still read by metadata,
  warning aggregation, repair-target construction, and verdict recomputation.
- `observed`: the same truth is derivable from `results`, but converting all
  post-run readers would require a broader helper and more state-object churn
  than `had_errors`.

**Why it loses**

- it is broader from this boundary because it still has multiple live post-run
  kernel readers;
- it is a valid later candidate, but not the smallest honest next cut.

### Candidate S-35: Remove Post-Run `InvariantReport.recommend_revert` Transport

**Exact seam**

- invariant `recommend_revert` field and outward serialization in
  `cortex/invariants.py:35-52`
- stop-law inputs in `cortex/stop_runtime.py:242`, `cortex/stop_runtime.py:290`,
  and `cortex/stop_runtime.py:890`

**Current grounded reality**

- `observed`: post-run `recommend_revert` still feeds verdict recomputation.
- `observed`: unlike `had_errors`, it depends not only on `results` but also
  on hook policy in `cortex/invariants.py:97` and `cortex/invariants.py:118-119`.

**Why it loses**

- it is more entangled than `had_errors`;
- from this boundary it would require broader policy replay, not the smallest
  honest state/object deletion.

## 5. Selected Slice

Selected winner:

- `Slice C-S-33 — remove post-run InvariantReport.had_errors transport`

Exact primitive expected to disappear:

- post-run transport of `InvariantReport.had_errors` through the returned stop
  object

Required invariants:

- outward `invariant_report.had_errors` preserved
- outward `invariant_report.results` and `diagnostics` preserved
- direct `InvariantRunner.run(...)` behavior preserved
- invariant repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving outward `had_errors` requires a new parallel transport
  path;
- stop if the slice changes direct invariant runner behavior;
- stop if the slice widens into a broader invariant-report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes the smallest surviving nested
post-run invariant boolean that no longer belongs to the returned stop object.

It wins from this boundary because:

- it clearly beats closure by removing one live redundant post-run primitive;
- it is cleaner than the still-live `ok` and `recommend_revert` alternatives;
- it keeps Cortex moving toward a decently small formal core without widening
  into broader invariant or warning redesign.
