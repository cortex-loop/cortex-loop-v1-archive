# Kernel Math Next Slice Decision C-B-7

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_21.md`.
- It is now consumed decision provenance after
  `docs/KERNEL_MATH_SLICE_C_B_7_AUDIT.md`.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-21`, the branch still needed one more exact decision artifact inside
the winning `evidence / deficit representation` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the kernel's still-heterogeneous deficit representation, not from another
state/object shave or heuristic tune
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_21.md:185-254`).

So the next question is:

- which exact deficit-representation primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-21`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove parallel
representation paths and broad mixed deficit assembly where possible
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `evidence / deficit representation` family, the strongest
exact remaining pressure is now the challenge-side parallel input path into
objective-gap assembly in `cortex/stop_runtime.py:126-174`,
`cortex/stop_runtime.py:254-265`, `cortex/challenges.py:139-160`, and
`cortex/stop_signals.py:221-231`.

## 4. Surviving Candidate Set

### Candidate B-7: Internal `missing_challenge_coverage` Transport Removal From Objective-Gap Assembly

**Exact seam**

- local missing-coverage boolean computation in `cortex/stop_runtime.py:129-174`
- objective-gap construction call in `cortex/stop_runtime.py:254-265`
- challenge-gap assembly signature and fallback in
  `cortex/stop_signals.py:58-83` and `cortex/stop_signals.py:221-231`
- structured missing/invalid challenge diagnostics in
  `cortex/challenges.py:139-160`
- current proof in `tests/test_stop_signals.py:499-526` and
  `tests/test_core.py:831-853`

**Current grounded reality**

- `observed`: `build_objective_gap_signature(...)` still accepts
  `missing_challenge_coverage` as a separate input in `cortex/stop_signals.py:58-69`.
- `observed`: when `challenge_report is None`, `_challenge_gap_entries(...)`
  first reparses structured `gap_entries` from `challenge_diagnostics` and only
  falls back to the boolean if those diagnostics yield no entries in
  `cortex/stop_signals.py:227-231`.
- `observed`: current missing-coverage and invalid-shape challenge cases already
  produce structured challenge diagnostics with `gap_entries` via
  `ChallengeEnforcer.missing_coverage_diagnostics()` and
  `ChallengeEnforcer.invalid_coverage_diagnostics()` in
  `cortex/challenges.py:139-160`.
- `observed`: the hard verdict law still needs the local
  `missing_challenge_coverage` boolean in `cortex/stop_policy.py:13-55`, but
  the objective-gap builder only needs the challenge deficit representation.
- `observed`: outward `challenge_coverage_missing` is already derived later
  from objective-gap state plus challenge-policy config in
  `cortex/stop_runtime.py:475-479` and `cortex/stop_runtime.py:612-624`.

**What it would remove**

- internal `missing_challenge_coverage` transport into
  `build_objective_gap_signature(...)`
- the boolean fallback branch inside `_challenge_gap_entries(...)`

**What it leaves untouched**

- local `missing_challenge_coverage` boolean for `compute_stop_outcome(...)`
- outward `challenge_coverage_missing`
- missing vs `invalid_shape` challenge taxonomy
- outward `challenge_diagnostics`
- challenge repair-target taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes a parallel internal deficit input because missing/invalid
  challenge deficits are already encoded in structured challenge diagnostics;
- it sharpens `D_t` by making challenge deficits come from one evidence path
  inside objective-gap assembly rather than from both diagnostics and a local
  boolean transport;
- it stays inside Cortex's product mission because humane challenge diagnostics
  and hard challenge gating remain intact.

**What it risks**

- if any live missing/invalid challenge case can reach objective-gap assembly
  without structured diagnostic `gap_entries`, reject it;
- if preserving outward `challenge_coverage_missing` would require replaying the
  hard verdict law or adding a new parallel typed challenge-null object, reject
  it;
- if removing the fallback collapses the current `missing` vs `invalid_shape`
  distinction, reject it.

### Candidate B-8: Challenge-Diagnostic Gap Reparse Removal In `_challenge_gap_entries(...)`

**Exact seam**

- challenge-gap fallback and diagnostic reparsing in
  `cortex/stop_signals.py:221-231` and `cortex/stop_signals.py:290-297`
- structured missing/invalid diagnostics in `cortex/challenges.py:139-160`

**Current grounded reality**

- `observed`: when `challenge_report is None`, the current kernel's only
  canonical missing/invalid challenge deficits come from structured diagnostic
  `gap_entries` strings in `cortex/challenges.py:147-159`.
- `observed`: `_challenge_gap_entries(...)` reparses those strings through
  `_diagnostic_gap_entries(...)` in `cortex/stop_signals.py:228-231` and
  `cortex/stop_signals.py:290-297`.
- `observed`: there is not yet a separate typed null-report challenge object
  carrying those same missing/invalid entries.

**What it would remove**

- diagnostic string reparsing inside `_challenge_gap_entries(...)`

**Why it loses**

- unlike `missing_challenge_coverage` transport removal, this does not yet have
  a bounded replacement path already present in live code;
- removing it now would either collapse current challenge deficit semantics or
  force a broader challenge null-object redesign / new typed transport object;
- that would widen logic and risk product drift in the humane challenge
  explanation path before the representation is ready.

## 5. Selected Slice

Selected winner:

- `Slice C-B-7 — internal missing_challenge_coverage transport removal from objective-gap assembly`

Exact primitives expected to disappear:

- internal `missing_challenge_coverage` transport into
  `build_objective_gap_signature(...)`
- boolean fallback branch inside `_challenge_gap_entries(...)`

Required invariants:

- local `missing_challenge_coverage` boolean for `compute_stop_outcome(...)`
  preserved
- outward `challenge_coverage_missing` compatibility preserved
- outward `challenge_diagnostics` preserved
- missing vs `invalid_shape` challenge taxonomy preserved
- challenge repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live missing/invalid challenge path reaches objective-gap
  assembly without structured challenge diagnostic `gap_entries`;
- stop if preserving outward `challenge_coverage_missing` requires replaying
  the hard verdict law or introducing a broader challenge-null transport object;
- stop if the slice would weaken current challenge deficit taxonomy.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one more parallel deficit input
without weakening Cortex's humane explanatory surfaces or hard challenge gate.

`missing_challenge_coverage` still matters locally for the hard verdict law,
but the challenge deficit representation that feeds `D_t` is already available
through structured diagnostics for the no-report cases. Removing the extra
boolean transport from objective-gap assembly would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `D_t` by shrinking parallel
  challenge deficit paths;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving both challenge explanation and strict challenge-gate truth.

The nearby diagnostic-reparse-removal candidate loses because the current repo
does not yet have a bounded typed replacement for those no-report challenge
cases; removing that path now would widen the design rather than compress it.
