# Kernel Math Next Slice Decision C-S-24

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_35.md`.
- It is now consumed decision provenance after the landed implementation audit
  for `C-S-24`.
- It is not a release note or a license to widen the kernel.

## 1. Why This Note Exists

After `C-F-35`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object, not from another evidence micro-slice or
heuristic tune (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_35.md:180-249`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-35`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove broad mixed
outcome transport and overlapping projections that are not actually part of
`B_t`, `D_t`, or `M_t`
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the no-report challenge diagnostics transport
in `cortex/stop_runtime.py:147-154`, `cortex/stop_runtime.py:366-369`,
`cortex/stop_runtime.py:471-474`, and `cortex/stop_runtime.py:711-717`.

## 4. Surviving Candidate Set

### Candidate S-24: Remove No-Report `StopPathOutcome.challenge_diagnostics` Transport

**Exact seam**

- no-report fallback construction in `cortex/stop_runtime.py:147-154`
- no-report diagnostic constructors in `cortex/challenges.py:139-159`
- effective challenge diagnostics helper in `cortex/stop_runtime.py:711-717`
- outward stop metadata and response projection in
  `cortex/stop_runtime.py:366-379` and `cortex/stop_runtime.py:471-484`
- repair-target usage in `cortex/stop_runtime.py:786-816`

**Current grounded reality**

- `observed`: after `C-S-22`, report-present challenge diagnostics are no
  longer stored separately on `StopPathOutcome`; only the no-report path still
  populates `outcome.challenge_diagnostics`.
- `observed`: after `C-B-9`, no-report challenge deficits already enter `D_t`
  directly through typed `challenge_gap_entries` in
  `cortex/stop_runtime.py:147-154` and `cortex/stop_signals.py:218-224`.
- `observed`: no-report `challenge_diagnostics` now exist primarily to preserve
  outward explanatory detail and repair-target wording through
  `_effective_challenge_diagnostics(...)` and `_build_repair_targets(...)` in
  `cortex/stop_runtime.py:711-717` and `cortex/stop_runtime.py:786-816`.
- `observed`: the necessary source inputs for regenerating those diagnostics are
  still available without storing them on `StopPathOutcome`:
  `stop_contract.challenge_coverage`, current challenge config, and the
  already-canonical challenge gap kinds in `objective_gap_signature`.
- `inferred`: this makes the stored no-report diagnostics a humane boundary
  explanation transport rather than irreducible kernel state.

**What it would remove**

- internal no-report `StopPathOutcome.challenge_diagnostics` transport

**What it leaves untouched**

- outward `challenge_diagnostics` compatibility
- outward `challenge_report` compatibility
- no-report missing-coverage and invalid-shape wording
- challenge repair-target taxonomy and wording
- challenge deficit taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- the internal challenge deficit is already carried directly by typed
  `challenge_gap_entries`, so `challenge_diagnostics` no longer own deficit
  truth on the no-report path;
- the outward no-report diagnostics can be derived at the boundary from
  existing `stop_contract.challenge_coverage` plus `ChallengeEnforcer`
  diagnostic constructors in `cortex/challenges.py:139-159`;
- it removes one more stored humane explanation transport from the stop object
  without weakening the challenge side of `D_t`.

**What it risks**

- if preserving exact invalid-payload or missing-coverage diagnostic detail
  requires adding new parallel transport to `StopPathOutcome`, reject it;
- if preserving current repair-target wording requires storing a different
  duplicate explanatory field on `StopPathOutcome`, reject it;
- if the slice changes outward challenge-diagnostic wording or ordering without
  a stronger product reason, reject it.

### Candidate S-25: Remove `StopPathOutcome.challenge_report` Transport

**Exact seam**

- `StopPathOutcome.challenge_report` in `cortex/stop_runtime.py:49-60`
- report-present evaluation in `cortex/stop_runtime.py:139-146`
- outward report projection in `cortex/stop_runtime.py:448-484`
- executive-memory and repair-target usage in `cortex/core.py:392-415` and
  `cortex/stop_runtime.py:786-816`
- canonical report object shape in `cortex/challenges.py:27-50`

**Current grounded reality**

- `observed`: `challenge_report` still carries report-present categories,
  results, diagnostics, config warnings, `ok`, and canonical `gap_entries` in
  `cortex/challenges.py:27-50`.
- `observed`: the current code still uses it for challenge status,
  executive-memory recording, outward `challenge_report`, challenge warning
  derivation, and repair-target generation in `cortex/core.py:392-415`,
  `cortex/stop_runtime.py:363-386`, `cortex/stop_runtime.py:448-485`, and
  `cortex/stop_runtime.py:786-816`.
- `inferred`: removing it cleanly would require either rerunning challenge
  evaluation at the boundary or introducing broader replacement transport for
  report-present evidence.

**What it would remove**

- internal `StopPathOutcome.challenge_report` transport

**Why it loses**

- unlike no-report `challenge_diagnostics`, `challenge_report` still carries
  the primary report-present humane evidence surface and multiple live inputs
  to response projection, executive memory, and repair targets;
- removing it cleanly would require broader redesign or new transport, which is
  too wide for the next bounded slice;
- from this boundary, it is less clearly a pure overlapping projection than the
  no-report `challenge_diagnostics` seam.

## 5. Selected Slice

Selected winner:

- `Slice C-S-24 — remove no-report StopPathOutcome.challenge_diagnostics transport`

Exact primitive expected to disappear:

- internal no-report `StopPathOutcome.challenge_diagnostics` transport

Required invariants:

- outward `challenge_diagnostics` compatibility preserved
- outward `challenge_report` compatibility preserved
- no-report missing-coverage and invalid-shape wording preserved
- challenge repair-target wording preserved
- challenge taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving no-report diagnostics requires adding new parallel
  explanatory transport to `StopPathOutcome`;
- stop if preserving current repair-target wording requires keeping a new
  duplicate challenge explanation object alive internally;
- stop if the slice weakens current humane outward challenge explanation.

## 6. Why This Is The Best Next Move

This is the best next move because it removes a real remaining humane
explanation transport from the still-broad stop-time object without attacking
the stronger report-present challenge surface.

The key fact is that after `C-B-9`, no-report challenge deficits already reach
`D_t` directly through typed `challenge_gap_entries`. The remaining
`challenge_diagnostics` transport on the no-report path now exists mainly to
preserve outward explanation and repair-target wording.

Removing that transport would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `B_t`, `D_t`, and `M_t` by
  shrinking the mixed stop object itself;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward challenge explanation while reducing internal overlap.

The nearby `challenge_report` candidate loses because it still owns the
report-present humane evidence surface and several live response/executive
inputs, so removing it now would be a broader redesign rather than the best
bounded next slice.
