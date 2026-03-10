# Kernel Math Remaining-Area Comparison C-F-43

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-S-26`.

It answers one campaign-level question before any new implementation slice is
allowed:

- which remaining hardening area now wins honestly against Cortex's product
  mission, the ideal kernel formalism, and the explicit kernel-truth vs
  host-envelope-truth distinction?

This is a family-level comparison, not an implementation slice.

## 2. Governing Standard

The comparison is constrained by the active current-cycle and campaign rules:

- Phase C must reopen candidate comparison at each clean slice boundary rather
  than continue by momentum
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`);
- Phase C must distinguish kernel truth from host-envelope truth, so
  environment-sensitive runtime envelope evidence does not by itself decide a
  kernel-math winner (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`);
- the next move should come from fresh campaign-level selection, not from the
  next available local cleanup
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:238-245`,
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`);
- a future slice wins only if it preserves the hard boundary law, preserves the
  bounded action set, makes one live primitive disappear, and moves the code
  toward explicit `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

The comparison therefore uses these three questions:

1. Does this move make the kernel more elegant as a whole?
2. Does it move Cortex toward the intended mathematical object rather than
   merely exhaust local candidates?
3. Does it keep Cortex's humane-executive / enforcement product mission
   central?

## 3. Current Boundary Reality

- `observed`: after `C-S-26`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: post-run `TruthClaimsEvaluation.diagnostics` no longer ride on
  the returned stop object; metadata, response, and repair-target wording now
  derive from `truth_claims.report["diagnostics"]` in
  `cortex/stop_runtime.py:307-324`,
  `cortex/stop_runtime.py:414-415`,
  `cortex/stop_runtime.py:512-513`, and
  `cortex/stop_runtime.py:1134-1138`.
- `observed`: `StopPathOutcome` is still a mixed bundle in
  `cortex/stop_runtime.py:55-65`.
- `observed`: many outward stop/control and metadata fields are already derived
  at the boundary in `cortex/stop_runtime.py:349-451` and
  `cortex/stop_runtime.py:453-539`.
- `observed`: the strongest surviving evidence-family seams are now:
  - outward truth/requirement compatibility still string-encoding
    `gap_entries` in `cortex/requirements.py:217-230`;
  - `_requirement_gap_entries(...)` still depending on internal requirement
    details before outcome return in `cortex/stop_signals.py:230-239`;
  - `TruthClaimsEvaluation` still retaining internal `diagnostics` transport at
    creation time in `cortex/requirements.py:237-242`, even though post-run
    stop-object transport has now been removed.
- `observed`: the strongest surviving state/object seams are now:
  - `StopPathOutcome` still transports `challenge_report`,
    `invariant_report`, `requirement_audit`, and `truth_claims` together with
    narrower kernel state in `cortex/stop_runtime.py:55-65`;
  - many outward stop/control and metadata surfaces are already boundary
    derivations in `cortex/stop_runtime.py:349-451` and
    `cortex/stop_runtime.py:453-539`;
  - the nearest surviving exact candidates again lie inside that still-broad
    stop-time object rather than in one equally sharp duplicated deficit
    fallback.
- `observed`: the main heuristics remain hand-set in
  `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and
  the fixed loop threshold in `cortex/stop_runtime.py:821-822`.

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` still transports evidence surfaces and narrower kernel
  state together in `cortex/stop_runtime.py:55-65`;
- many outward stop/control and metadata fields are already derived at the
  boundary in `cortex/stop_runtime.py:349-451` and
  `cortex/stop_runtime.py:453-539`.

Why it matters now:

- this family still most directly pressures explicit stop-time state toward
  `X_t = (B_t, D_t, M_t)`;
- after `C-S-26`, the next strongest nearby gain is again the still-broad stop
  object itself rather than a sharper duplicated deficit fallback;
- this is the stronger bounded route to making the kernel-owned object smaller
  without drifting into heuristic tuning or outward contract redesign.

Why it wins now:

- `C-S-26` removed the cleanest surviving post-run truth-claims transport seam;
- the remaining evidence seams are now either outward compatibility residue,
  broader canonicalization pressure, or internal evaluation-shape pressure
  rather than the strongest whole-kernel gain from this boundary;
- from this clean boundary, shrinking the mixed stop object again best answers
  the formalism's pressure to remove broad outcome transport that is not part
  of `B_t`, `D_t`, or `M_t`.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 Evidence / deficit representation

Live pressure:

- outward truth/requirement compatibility still string-encodes `gap_entries`
  in `cortex/requirements.py:217-230`;
- `_requirement_gap_entries(...)` still depends on typed requirement details
  before outcome return in `cortex/stop_signals.py:230-239`;
- `TruthClaimsEvaluation` still retains internal `diagnostics` transport at
  creation time in `cortex/requirements.py:237-242`.

Why it still matters:

- this family still pressures explicit `D_t`;
- remaining representation seams are still real and should return later if
  they again become the strongest bounded gain.

Why it does not win now:

- after `C-S-26`, the nearest surviving evidence seams are now either outward
  compatibility residue or broader representation pressure rather than the best
  whole-kernel gain from this boundary;
- from this boundary, another evidence slice would read more like incremental
  cleanup than the best bounded move toward a smaller formal core.

Comparison verdict:

- `question 1`: yes, but weaker than state / object-model structure
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in
  `cortex/stop_runtime.py:821-822`.

Why it still matters:

- these remain real mathematics seams, not wording issues;
- this family still matters if the kernel object becomes small enough that
  policy becomes the clearest remaining source of inelegance.

Why it does not win now:

- the kernel still benefits more from shrinking the mixed stop object than
  from tuning or justifying downstream heuristics;
- from this boundary, a move here would still need stronger calibration
  evidence or a clearer bounded deletion candidate than the repo currently
  offers.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `state / object-model structure`

Reason:

- after `C-S-26`, the clearest remaining whole-kernel pressure is again the
  still-broad stop-time object rather than the next evidence residue;
- this family now most directly advances Cortex toward explicit `B_t`, `D_t`,
  and `M_t` under the explicit kernel-truth vs host-envelope-truth rule;
- it keeps the humane-executive / hard-enforcement product mission central by
  tightening the kernel-owned object instead of spending the next slice on
  weaker local residue.

The losing families are not rejected permanently.

- `evidence / deficit representation` remains open and may return once the next
  bounded stop-object seam is removed;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

## 6. What This Decision Does And Does Not Decide

This note decides:

- the next Phase C implementation decision should come from the
  `state / object-model structure` family.

This note does not yet decide:

- the exact next implementation seam;
- the exact primitive that will disappear;
- whether the winning bounded move is another direct transport removal or one
  slightly broader but still tightly bounded stop-object compression slice
  inside that family.

Those questions require one more exact decision artifact scoped only inside the
winning family.
