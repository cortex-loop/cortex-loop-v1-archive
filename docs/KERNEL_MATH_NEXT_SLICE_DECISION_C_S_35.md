# Kernel Math Next Slice Decision C-S-35

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_60.md`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_35_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-60`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin again.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or closure
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_60.md:173-204`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-62`.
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
`InvariantReport.recommend_revert`, because the returned stop object still
carries that boolean only for post-run response/executive recomputation while
the same truth is recoverable from canonical invariant results plus the already
configured hook policy flag in `cortex/invariants.py:117-139` and
`cortex/genome.py:90-99`.

## 4. Surviving Candidate Set

### Candidate S-35: Remove Post-Run `InvariantReport.recommend_revert` Transport

**Exact seam**

- post-run invariant `recommend_revert` transport through the returned outcome
  in `cortex/stop_runtime.py:314-317`
- post-run consumers in `cortex/stop_runtime.py:523`,
  `cortex/stop_runtime.py:890-915`, and `cortex/core.py:420`
- canonical invariant result surface already carried by
  `InvariantReport.results`, `InvariantReport.diagnostics`, and the hook
  policy flag in `cortex/invariants.py:64-72`, `cortex/invariants.py:117-139`,
  and `cortex/genome.py:90-99`

**Current grounded reality**

- `observed`: after `C-S-34`, post-run `outcome.invariant_report.ok` and
  `outcome.invariant_report.had_errors` are already gone, but
  `outcome.invariant_report.recommend_revert` still feeds post-run response and
  executive surfaces.
- `observed`: `recommend_revert` is not irreducible evidence; it is a bounded
  policy consequence of invariant failure plus the existing
  `recommend_revert_on_invariant_failure` hook flag.
- `inferred`: from this boundary, `recommend_revert` is now the cleanest
  surviving invariant boolean that still looks like redundant post-run
  transport rather than irreducible stop-time state.

**What it would remove**

- post-run transport of `InvariantReport.recommend_revert` through
  `StopPathOutcome`
- reliance on `outcome.invariant_report.recommend_revert` after `run(...)`
  when the same post-run truth can be derived from invariant results plus the
  existing hook policy input

**What it leaves untouched**

- outward `invariant_report.results`
- outward `invariant_report.diagnostics`
- outward `invariant_report.ok`
- outward `invariant_report.had_errors`
- outward `invariant_report.recommend_revert`
- stop response `recommend_revert`
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes one nested post-run boolean that no longer carries unique kernel
  truth after invariant result assembly;
- unlike a broader `ChallengeReport` removal, it does not attack a rich humane
  evidence object that adapters and user-facing explanation still consume
  directly;
- it continues shrinking the returned stop object toward explicit stop-time
  state without widening into report redesign.

**What it risks**

- if preserving outward `invariant_report["recommend_revert"]` requires
  broader invariant report redesign instead of one bounded derivation helper,
  reject it;
- if preserving stop response `recommend_revert` requires broader policy replay
  than threading the existing hook flag into boundary helpers, reject it;
- if current adapter-facing invariant surfaces depend on stored post-run
  `recommend_revert` as unique truth, reject it.

### Candidate S-37: Remove Post-Run `ChallengeReport` Transport

**Exact seam**

- top-level post-run `challenge_report` transport through `StopPathOutcome` in
  `cortex/stop_runtime.py:317-326`
- post-run consumers in `cortex/stop_runtime.py:366-412`,
  `cortex/stop_runtime.py:477-523`, `cortex/stop_runtime.py:661-675`,
  `cortex/stop_runtime.py:943-947`, and `cortex/core.py:397-420`

**Current grounded reality**

- `observed`: `challenge_report` still carries report-present humane evidence,
  category detail, config warnings, and outward adapter-visible explanation.
- `observed`: `response_payload(...)` still emits full outward
  `challenge_report` in `cortex/stop_runtime.py:520`.
- `observed`: executive recording also still serializes `challenge_report` in
  `cortex/core.py:416`.

**Why it loses**

- it is a broader transport seam than the invariant-side boolean and would
  force a much larger projection redesign;
- from this boundary, it does not satisfy `PHI_MINIFY`;
- under the updated adapter/product gates, it is not yet the smallest honest
  next cut.

### Candidate Closure: Stop Slicing And Begin Closure Audit

**Current grounded reality**

- `observed`: closure is now the default challenger under
  `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:172-187`.
- `observed`: the returned stop object is still broad in
  `cortex/stop_runtime.py:55-65`.
- `inferred`: closure still loses from this boundary because one clearer
  bounded next slice remains: a post-run invariant policy boolean that is now
  more cleanly derivable than any broader transport seam.

**Why it loses**

- the residual-seam gate does not pass yet;
- one stronger bounded next slice still beats closure from this boundary.

## 5. Selected Slice

Selected winner:

- `Slice C-S-35 — remove post-run InvariantReport.recommend_revert transport`

Exact primitives expected to disappear:

- post-run transport of `InvariantReport.recommend_revert` through
  `StopPathOutcome`
- reliance on `outcome.invariant_report.recommend_revert` after `run(...)`
  when the same post-run truth is derivable from invariant results plus the
  existing hook policy flag

Required invariants:

- outward `invariant_report.recommend_revert` preserved
- stop response `recommend_revert` preserved
- outward `invariant_report.results` preserved
- outward `invariant_report.diagnostics` preserved
- outward `invariant_report.ok` preserved
- outward `invariant_report.had_errors` preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift
- no adapter-facing invariant explanation drift

Abort conditions:

- stop if preserving outward invariant `recommend_revert` requires broader
  invariant report redesign;
- stop if the slice widens into general policy replay rather than a bounded
  derivation from existing hook input;
- stop if adapter-facing invariant surfaces require the stored post-run field
  as unique truth rather than derived truth.

## 6. Why This Is The Best Next Move

`C-S-35` is the strongest next bounded slice because it removes a redundant
post-run invariant policy consequence without widening into report redesign or
the much broader `ChallengeReport` transport seam.

It beats closure from this boundary because the returned stop object still
contains a clearer removable primitive than any remaining evidence residue, and
because removing that primitive more directly advances the kernel toward a
decently small formal core than stopping now would.
