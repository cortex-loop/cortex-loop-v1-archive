# Kernel Math Next Slice Decision C-B-11

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_37.md`.
- It is the live exact implementation artifact until consumed by a later
  implementation audit.
- It is a decision artifact, not a release note or a license to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-37`, the branch still needed one more exact decision artifact inside
the winning `evidence / deficit representation` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the kernel's still-partially-canonical deficit representation, not from
another stop-object shave or heuristic tune
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_37.md:174-225`).

So the next question is:

- which exact deficit-representation primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-37`.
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
exact remaining pressure is now the truth-claims invalid-shape fallback in
`cortex/stop_signals.py:242-252`, because canonical typed invalid-shape entries
already exist in `cortex/requirements.py:115-137`.

## 4. Surviving Candidate Set

### Candidate B-11: Remove Truth-Claims Report-Error Invalid-Shape Fallback

**Exact seam**

- truth-claims invalid-shape fallback in `cortex/stop_signals.py:242-252`
- typed truth-claims invalid-shape construction in
  `cortex/requirements.py:115-137`
- truth-claims outward string boundary in `cortex/requirements.py:217-242`
- proof surfaces in `tests/test_requirements.py:269-283` and
  `tests/test_stop_signals.py:461-486`

**Current grounded reality**

- `observed`: `TruthClaimsEvaluation.gap_entries` are already typed internally
  and include `ObjectiveGapEntry(namespace="__truth_claims__",
  gap_kind="invalid_shape")` at construction time for invalid payload shape in
  `cortex/requirements.py:115-137`.
- `observed`: that same invalid-shape truth is still serialized outward only at
  the reporting boundary in `cortex/requirements.py:217-242`.
- `observed`: `_truth_claims_gap_entries(...)` still carries a fallback that
  adds `__truth_claims__:invalid_shape` from `report["errors"]` if
  `gap_entries` is empty in `cortex/stop_signals.py:248-251`.
- `observed`: current proof already shows `_truth_claims_gap_entries(...)`
  prefers canonical typed entries over wrong string transport in
  `tests/test_stop_signals.py:461-486`.
- `inferred`: under current live code, that fallback is duplicated internal
  derivation, not the canonical truth-claims deficit object, because the typed
  invalid-shape entry already exists upstream.

**What it would remove**

- the `report["errors"]` invalid-shape fallback branch in
  `_truth_claims_gap_entries(...)`
- internal use of outward truth-claims error strings as a secondary invalid
  shape deficit carrier into `D_t`

**What it leaves untouched**

- outward `truth_claims.report["gap_entries"]` compatibility
- outward `truth_claims.report["errors"]` compatibility
- truth-claims invalid-shape taxonomy
- truth-claims diagnostics and warnings wording
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it makes the truth-claims path feed `D_t` only through canonical typed
  entries for the invalid-shape case;
- it removes a live duplicated derivation seam without requiring report-shape
  redesign;
- it keeps Cortex's humane-executive / hard-enforcement product mission
  central because outward human-readable truth-claims reports remain unchanged.

**What it risks**

- if any live internal path still constructs a truth-claims evaluation with
  `gap=True`, empty typed `gap_entries`, and only `report["errors"]` as the
  invalid-shape source, reject it;
- if preserving current outward truth-claims behavior requires keeping
  `report["errors"]` as an internal deficit source, reject it.

### Candidate B-12: Remove Outward Truth/Requirement String `gap_entries`
Compatibility

**Exact seam**

- outward truth-claims string `gap_entries` in `cortex/requirements.py:217-242`
- outward requirement string `gap_entries` in `cortex/requirements.py:246-253`

**Current grounded reality**

- `observed`: truth-claims and requirement gap entries are already typed
  internally in `cortex/requirements.py:18-28`, `cortex/requirements.py:115-137`,
  and `cortex/requirements.py:246-253`.
- `observed`: the surviving string forms are outward boundary compatibility for
  report payloads, not the internal deficit object.
- `inferred`: removing them now would be mostly outward contract churn rather
  than the strongest remaining internal canonicalization gain.

**What it would remove**

- outward string encoding of truth/requirement `gap_entries`

**Why it loses**

- it is now more about outward product contract shape than about the internal
  mathematical object;
- from this boundary, it is weaker than removing a still-live duplicated
  internal derivation seam inside `_truth_claims_gap_entries(...)`;
- spending the next slice there would risk product-facing churn without a
  comparable whole-kernel gain.

## 5. Selected Slice

Selected winner:

- `Slice C-B-11 — remove truth-claims report-error invalid-shape fallback`

Exact primitives expected to disappear:

- the `report["errors"]` invalid-shape fallback branch in
  `_truth_claims_gap_entries(...)`
- internal use of outward truth-claims error strings as a secondary invalid
  shape deficit carrier into `D_t`

Required invariants:

- outward `truth_claims.report["gap_entries"]` compatibility preserved
- outward `truth_claims.report["errors"]` compatibility preserved
- truth-claims invalid-shape taxonomy preserved
- truth-claims diagnostics and warnings wording preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live internal truth-claims path still depends on empty typed
  `gap_entries` plus `report["errors"]` to represent invalid shape truth;
- stop if preserving outward truth-claims behavior requires keeping
  `report["errors"]` as an internal deficit source;
- stop if the slice weakens truth-claims taxonomy or outward explanatory
  surfaces.

## 6. Why This Is The Best Next Move

This is the best next move because it removes a live duplicated internal
truth-claims invalid-shape derivation from `D_t` without spending the slice on
weaker outward contract churn.

`TruthClaimsEvaluation.gap_entries` already carries the canonical typed
invalid-shape entry. The outward report and error text still matter to product
behavior, but they no longer need to be a secondary internal truth-claims
deficit source. Removing that fallback would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `D_t` by relying on canonical
  typed truth-claims entries instead of a recomputed fallback from report
  strings;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward truth-claims explanation while shrinking internal
  representation noise.

The nearby outward compatibility candidate loses because it is now mainly
product-facing contract churn rather than the strongest remaining internal
deficit seam.
