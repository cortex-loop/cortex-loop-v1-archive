# Kernel Math Next Slice Decision C-B-10

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_33.md`.
- It is now consumed decision provenance after
  `docs/KERNEL_MATH_SLICE_C_B_10_AUDIT.md`.
- It is a decision artifact, not a release note or a license to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-33`, the branch still needed one more exact decision artifact inside
the winning `evidence / deficit representation` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the kernel's still-partially-canonical deficit representation, not from
another stop-object shave or heuristic tune
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_33.md:189-240`).

So the next question is:

- which exact deficit-representation primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-33`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove reparsing
and duplicated deficit derivation where canonical typed state already exists
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `evidence / deficit representation` family, the strongest
exact remaining pressure is now the report-present challenge fallback in
`cortex/stop_signals.py:226-239`, because `ChallengeReport.gap_entries` are
already canonical in `cortex/challenges.py:126-136`.

## 4. Surviving Candidate Set

### Candidate B-10: Remove Report-Present Challenge Gap Fallback Derivation

**Exact seam**

- report-present challenge deficit extraction in
  `cortex/stop_signals.py:226-239`
- canonical challenge gap-entry production in `cortex/challenges.py:126-136`
- report-present challenge object shape in `cortex/challenges.py:24-50`
- current proof surfaces in `tests/test_challenges.py:24-42`,
  `tests/test_stop_signals.py:65-168`, and
  `tests/test_stop_runtime.py:714-780`

**Current grounded reality**

- `observed`: `ChallengeEnforcer.evaluate(...)` already emits canonical typed
  `ChallengeReport.gap_entries` in `cortex/challenges.py:126-136`.
- `observed`: `ChallengeReport.to_dict()` already serializes those entries only
  at the outward boundary in `cortex/challenges.py:37-50`.
- `observed`: when `challenge_report is not None`,
  `_challenge_gap_entries(...)` still falls back to recomputing challenge
  deficits from `missing_categories`, `unverified_categories`, and
  `uncheckable_categories` if `challenge_report.gap_entries` is empty in
  `cortex/stop_signals.py:226-239`.
- `inferred`: under current live code, that fallback is parallel internal
  derivation, not the canonical challenge-deficit object, because the
  canonical typed entries already exist on the report-present path.

**What it would remove**

- the report-present category-based fallback branch in
  `_challenge_gap_entries(...)`
- internal use of `missing_categories`, `unverified_categories`, and
  `uncheckable_categories` as a secondary challenge-deficit carrier into `D_t`
  when `ChallengeReport.gap_entries` is already present canonically

**What it leaves untouched**

- outward `challenge_report.gap_entries` compatibility
- outward `challenge_diagnostics` compatibility
- no-report challenge fallback behavior
- challenge missing / uncovered / unverified / uncheckable taxonomy
- challenge repair-target taxonomy and humane explanatory text
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it makes the report-present challenge path feed `D_t` only through its
  canonical typed entries;
- it removes a live duplicated derivation seam without requiring broader
  challenge-object redesign;
- it keeps Cortex's humane-executive / hard-enforcement product mission
  central because the category summaries and diagnostics remain available as
  outward explanatory surfaces.

**What it risks**

- if any live internal path still constructs a report-present `ChallengeReport`
  with empty `gap_entries` while expecting deficit reconstruction from category
  lists, reject it;
- if preserving current outward challenge surfaces requires keeping the
  fallback as an internal truth source, reject it.

### Candidate B-11: Remove Truth-Claims Report-Error Invalid-Shape Fallback

**Exact seam**

- truth-claims invalid-shape fallback in `cortex/stop_signals.py:254-264`
- typed truth-claims gap-entry construction in `cortex/requirements.py:94-136`
  and `cortex/requirements.py:217-243`

**Current grounded reality**

- `observed`: `TruthClaimsEvaluation.gap_entries` are already typed internally
  and include invalid-shape entries at construction time in
  `cortex/requirements.py:94-136`.
- `observed`: `_truth_claims_gap_entries(...)` still carries a fallback that
  adds `__truth_claims__:invalid_shape` from `report["errors"]` if
  `gap_entries` is empty in `cortex/stop_signals.py:254-264`.
- `inferred`: this is a real duplicated derivation seam, but a smaller and
  more edge-case one than the challenge report-present fallback.

**What it would remove**

- the `report["errors"]` invalid-shape fallback branch in
  `_truth_claims_gap_entries(...)`

**Why it loses**

- it is narrower and closer to dead-edge defensive logic than the challenge
  report-present fallback;
- removing it would be a smaller internal cleanup, but not as strong a
  whole-kernel gain for making `D_t` more obviously canonical;
- from this boundary, the challenge report-present fallback is the stronger
  bounded answer to the current formalism pressure.

## 5. Selected Slice

Selected winner:

- `Slice C-B-10 — remove report-present challenge gap fallback derivation`

Exact primitives expected to disappear:

- the report-present category-based fallback branch in
  `_challenge_gap_entries(...)`
- internal use of `missing_categories`, `unverified_categories`, and
  `uncheckable_categories` as a secondary challenge-deficit carrier into `D_t`
  when `ChallengeReport.gap_entries` is already canonical

Required invariants:

- outward `challenge_report.gap_entries` compatibility preserved
- outward `challenge_diagnostics` compatibility preserved
- no-report challenge fallback preserved
- challenge taxonomy preserved
- challenge repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live internal report-present path still depends on empty
  `ChallengeReport.gap_entries` plus category-list fallback for deficit truth;
- stop if preserving outward challenge surfaces requires turning category lists
  back into the internal challenge-deficit source;
- stop if the slice weakens challenge taxonomy or humane explanatory output.

## 6. Why This Is The Best Next Move

This is the best next move because it removes a live duplicated report-present
challenge-deficit derivation from the challenge side of `D_t` without spending
the slice on weaker outward compatibility churn or a narrower truth-claims edge
case.

`ChallengeReport.gap_entries` are already the canonical internal object on the
report-present path. The category lists and diagnostics still matter to outward
product behavior, but they no longer need to be a secondary internal challenge
deficit source. Removing that fallback would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `D_t` by relying on canonical
  report-present challenge entries instead of a recomputed fallback;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward challenge explanation while shrinking internal
  representation noise.

The nearby truth-claims fallback candidate loses because it is the weaker and
more local duplicated derivation seam from this boundary.
