# Kernel Math Next Slice Decision C-S-36

Date: 2026-03-11

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_64.md`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_36_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-64`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin again.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or closure
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_64.md:180-208`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-64`.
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
result-backed `InvariantReport.diagnostics`, because the returned stop object still carries
that list only for post-run serialization and `ok` replay while the same
outward explanation is reconstructible from invariant `results` via
`_invariant_diagnostic(...)` in `cortex/invariants.py:273-278`.

## 4. Surviving Candidate Set

### Candidate S-36: Remove Post-Run `InvariantReport.diagnostics` Transport

**Exact seam**

- post-run result-backed invariant `diagnostics` transport through the returned
  outcome in `cortex/stop_runtime.py:314-317`
- post-run consumers in `cortex/stop_runtime.py:806-842`,
  `cortex/stop_runtime.py:527-530`, and `cortex/core.py:421-424`
- canonical invariant result surface already carried by
  `InvariantReport.results` and `_invariant_diagnostic(...)` in
  `cortex/invariants.py:58-72` and `cortex/invariants.py:273-278`

**Current grounded reality**

- `observed`: after `C-S-35`, post-run `outcome.invariant_report.ok`,
  `had_errors`, and `recommend_revert` are already gone, but result-backed
  `outcome.invariant_report.diagnostics` still feeds post-run outward
  serialization and derived `ok`.
- `observed`: diagnostics are not irreducible evidence; they are a structured
  explanation already derivable from invariant `results`.
- `inferred`: from this boundary, `diagnostics` are now the cleanest surviving
  invariant-side transport that still looks like redundant post-run object
  state rather than irreducible stop-time truth.

**What it would remove**

- post-run transport of result-backed `InvariantReport.diagnostics` through
  `StopPathOutcome`
- reliance on `outcome.invariant_report.diagnostics` after `run(...)` when the
  same outward explanation can be derived from invariant `results`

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
- no-result invariant diagnostics fallback preserved if no invariant `results`
  exist

**Why it is viable**

- it removes one nested post-run list that no longer carries unique kernel
  truth after invariant result assembly;
- unlike a broader `InvariantReport.results` or `ChallengeReport` removal, it
  does not attack the raw humane/adaptor-facing evidence object itself;
- it continues shrinking the returned stop object toward explicit stop-time
  state without widening into report redesign.

**What it risks**

- if preserving outward invariant diagnostics requires broader invariant-report
  redesign instead of one bounded derivation helper, reject it;
- if preserving outward invariant `ok` requires more than bounded derivation
  from `results` plus derived diagnostics, reject it;
- if adapter-facing invariant surfaces depend on stored post-run result-backed
  diagnostics as unique truth rather than derived truth, reject it.

### Candidate S-37: Remove Post-Run `InvariantReport.results` Transport

**Exact seam**

- post-run invariant `results` transport through the returned outcome in
  `cortex/stop_runtime.py:314-317`
- post-run consumers in `cortex/stop_runtime.py:806-842`,
  `cortex/stop_runtime.py:1282-1297`, and `cortex/core.py:421-424`

**Current grounded reality**

- `observed`: `results` still drive outward `invariant_report["results"]`,
  derived invariant diagnostics, derived invariant `ok`, and invariant repair
  target paths.
- `observed`: `results` are still the raw humane/adaptor-facing evidence for
  why an invariant failed.

**Why it loses**

- it is a broader transport seam than diagnostics and would force a much larger
  projection redesign;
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
  bounded next slice remains: a post-run invariant explanation list that is
  now more cleanly derivable than any broader transport seam.

**Why it loses**

- the residual-seam gate does not pass yet;
- one stronger bounded next slice still beats closure from this boundary.

## 5. Selected Slice

Selected winner:

- `Slice C-S-36 — remove post-run invariant diagnostics transport`

Exact primitives expected to disappear:

- post-run transport of result-backed `InvariantReport.diagnostics` through
  `StopPathOutcome`
- reliance on `outcome.invariant_report.diagnostics` after `run(...)` when the
  same post-run explanation is derivable from invariant results

Required invariants:

- outward `invariant_report.diagnostics` preserved
- outward `invariant_report.results` preserved
- outward `invariant_report.ok` preserved
- outward `invariant_report.had_errors` preserved
- outward `invariant_report.recommend_revert` preserved
- stop response `recommend_revert` preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift
- no adapter-facing invariant explanation drift

Abort conditions:

- stop if preserving outward invariant diagnostics requires broader
  invariant-report redesign;
- stop if preserving outward invariant `ok` requires more than bounded
  derivation from `results` plus derived diagnostics;
- stop if adapter-facing invariant surfaces require the stored post-run
  diagnostics list as unique truth rather than derived truth.

## 6. Why This Is The Best Next Move

`C-S-36` is the strongest next bounded slice because it removes a redundant
post-run invariant explanation transport without widening into report redesign
or the much broader raw-result seam.

It beats closure from this boundary because the returned stop object still
contains a clearer removable primitive than any remaining evidence residue, and
because removing that primitive more directly advances the kernel toward a
decently small formal core than stopping now would.
