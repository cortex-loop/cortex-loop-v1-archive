# Kernel Math Next Slice Decision C-B-9

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_29.md`.
- It is now consumed decision provenance after
  `docs/KERNEL_MATH_SLICE_C_B_9_AUDIT.md`.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-29`, the branch still needed one more exact decision artifact inside
the winning `evidence / deficit representation` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the kernel's still-noncanonical deficit representation, not from another
state/object shave or heuristic tune
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_29.md:192-246`).

So the next question is:

- which exact deficit-representation primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-29`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove remaining
encoded outward compatibility and reparsing/duplicated deficit derivation where
canonical typed state already exists
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `evidence / deficit representation` family, the strongest
exact remaining pressure is now the no-report challenge-deficit path in
`cortex/stop_runtime.py:157-172`, `cortex/stop_runtime.py:252-262`, and
`cortex/stop_signals.py:218-287`.

## 4. Surviving Candidate Set

### Candidate B-9: Direct No-Report Challenge Gap-Entry Transport

**Exact seam**

- objective-gap assembly entry point in `cortex/stop_signals.py:58-89`
- no-report challenge deficit extraction in `cortex/stop_signals.py:218-287`
- no-report challenge diagnostic construction in `cortex/challenges.py:139-160`
- stop-runtime no-report challenge path in `cortex/stop_runtime.py:157-172`
  and `cortex/stop_runtime.py:252-262`
- current proof in `tests/test_stop_signals.py:492-541`,
  `tests/test_stop_runtime.py:616-648`, and `tests/test_core.py:831-838`

**Current grounded reality**

- `observed`: `ChallengeReport.gap_entries` are already typed internally and
  boundary-serialized in `cortex/challenges.py:37-50`.
- `observed`: no-report challenge diagnostics already carry typed
  `ObjectiveGapEntry` values in `gap_entries` in `cortex/challenges.py:139-160`.
- `observed`: `build_objective_gap_signature(...)` still takes
  `challenge_diagnostics` as the challenge-side no-report deficit carrier in
  `cortex/stop_signals.py:58-80`.
- `observed`: when `challenge_report is None`,
  `_challenge_gap_entries(...)` still derives the challenge deficit by reading
  `challenge_diagnostics[*]["gap_entries"]` through `_diagnostic_gap_entries(...)`
  in `cortex/stop_signals.py:223-225` and `cortex/stop_signals.py:283-287`.
- `observed`: `run(...)` still feeds no-report challenge deficits into
  `objective_gap_signature` indirectly through `challenge_diagnostics` in
  `cortex/stop_runtime.py:162-172` and `cortex/stop_runtime.py:252-262`.
- `inferred`: this is now a parallel internal deficit transport because
  challenge diagnostics remain a humane outward explanation surface, while the
  kernel still borrows their `gap_entries` as the internal no-report challenge
  deficit carrier into `D_t`.

**What it would remove**

- internal use of `challenge_diagnostics[*]["gap_entries"]` as the no-report
  challenge deficit carrier into `_challenge_gap_entries(...)`
- `_diagnostic_gap_entries(...)` in `cortex/stop_signals.py`
- the `challenge_diagnostics` argument as an objective-gap assembly input
  required for challenge deficits

**What it leaves untouched**

- outward `challenge_diagnostics` compatibility
- outward `challenge_coverage_missing` compatibility
- no-report humane diagnostic wording
- challenge missing / invalid_shape / uncovered / unverified / uncheckable
  taxonomy
- challenge repair-target taxonomy and humane explanatory text
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it makes the no-report challenge path feed `D_t` directly rather than
  piggybacking on the outward diagnostics transport;
- it removes a real duplicated derivation seam from challenge deficit assembly
  without requiring broader challenge-object redesign;
- it keeps Cortex's humane-executive / hard-enforcement product mission central
  because the outward diagnostics surface can remain intact at the response
  boundary.

**What it risks**

- if preserving outward `challenge_diagnostics` requires a broader challenge
  schema redesign, reject it;
- if a direct no-report challenge gap-entry path would introduce a second
  durable carrier instead of removing one, reject it;
- if the slice weakens no-report challenge taxonomy or humane repair wording,
  reject it.

### Candidate B-10: Outward Truth / Requirement `gap_entries` Compatibility Removal

**Exact seam**

- outward report serialization in `cortex/requirements.py:217-250`

**Current grounded reality**

- `observed`: truth-claims and requirement internals are already typed, while
  outward `gap_entries` remain string-encoded compatibility in
  `cortex/requirements.py:217-250`.
- `observed`: the active kernel no longer depends on those outward strings for
  internal deficit assembly.
- `observed`: this is now mainly a compatibility surface rather than a live
  internal kernel representation defect.

**What it would remove**

- outward string-encoded `gap_entries` compatibility from requirement/truth
  reports

**Why it loses**

- unlike the no-report challenge carrier, this is now mostly outward contract
  churn, not a live internal deficit-representation seam;
- removing it now would spend a Phase C slice on product-facing compatibility
  rather than making `D_t` itself more canonical;
- that is weaker against the current whole-kernel elegance and mission test.

## 5. Selected Slice

Selected winner:

- `Slice C-B-9 — direct no-report challenge gap-entry transport`

Exact primitives expected to disappear:

- internal use of `challenge_diagnostics[*]["gap_entries"]` as the no-report
  challenge deficit carrier into `_challenge_gap_entries(...)`
- `_diagnostic_gap_entries(...)` in `cortex/stop_signals.py`
- the `challenge_diagnostics` objective-gap input path that exists only to
  reconstruct no-report challenge deficits

Required invariants:

- outward `challenge_diagnostics` compatibility preserved
- outward `challenge_coverage_missing` compatibility preserved
- no-report humane diagnostic wording preserved
- challenge taxonomy preserved
- challenge repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving outward `challenge_diagnostics` requires broader
  challenge-schema redesign;
- stop if the new path would add another durable internal carrier instead of
  deleting one;
- stop if any live consumer still depends on `challenge_diagnostics` as the
  objective-gap deficit input rather than as a humane outward surface.

## 6. Why This Is The Best Next Move

This is the best next move because it removes a live internal no-report
challenge-deficit transport from the challenge side of `D_t` without spending
the slice on weaker outward compatibility churn.

`challenge_diagnostics` still matter to outward product behavior, but their
`gap_entries` are no longer the irreducible internal challenge deficit object.
They are now a leftover internal transport that the kernel still borrows only
to reconstruct no-report challenge deficits. Removing that transport would
therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `D_t` by making the no-report
  challenge path feed deficit state directly;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward challenge diagnostics and repair guidance while shrinking
  internal representation noise.

The nearby outward-compatibility candidate loses because it is now mostly a
contract-shape cleanup, not the strongest remaining internal deficit
representation gain.
