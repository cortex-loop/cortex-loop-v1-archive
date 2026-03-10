# Kernel Math Remaining-Area Comparison C-F-39

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-B-11`.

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

- `observed`: after `C-B-11`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the truth-claims invalid-shape fallback no longer lives in
  `_truth_claims_gap_entries(...)`; the helper now reads only canonical typed
  entries in `cortex/stop_signals.py:242-249`.
- `observed`: `StopPathOutcome` is still a mixed bundle in
  `cortex/stop_runtime.py:55-65`.
- `observed`: many outward control and metadata surfaces are already derived at
  the boundary in `cortex/stop_runtime.py:334-440` and
  `cortex/stop_runtime.py:443-539`.
- `observed`: the strongest surviving evidence-family seams are now:
  - outward truth/requirement compatibility still string-encoding
    `gap_entries` in `cortex/requirements.py:217-250`;
  - `objective_gap_signature` still being assembled from several evidence
    objects in `cortex/stop_runtime.py:224-233`;
  - broader heterogeneous report ownership across challenge, requirement,
    truth, and invariant surfaces rather than one clean deficit object.
- `observed`: the strongest surviving state/object seams are now:
  - `StopPathOutcome` still transports `challenge_report`,
    `invariant_report`, `requirement_audit`, and `truth_claims` together with
    narrower kernel state in `cortex/stop_runtime.py:55-65`;
  - many outward stop/control and metadata fields are already consequences
    projected at the boundary in `cortex/stop_runtime.py:352-440` and
    `cortex/stop_runtime.py:459-539`;
  - the nearest surviving exact candidates now lie inside that still-broad
    stop-time object rather than in a live duplicated deficit fallback branch.
- `observed`: the main heuristics remain hand-set in
  `cortex/retry.py:15-21`, `cortex/graveyard.py:121-133`, and the fixed loop
  threshold in `cortex/stop_runtime.py:549-555`.

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` is still a mixed bundle in `cortex/stop_runtime.py:55-65`;
- many outward fields are already derived from surviving state at the boundary
  in `cortex/stop_runtime.py:334-440` and `cortex/stop_runtime.py:443-539`.

Why it matters now:

- this family now most directly pressures explicit stop-time state;
- after `C-B-11`, the strongest nearby duplicated internal deficit seam is
  gone, while the broad mixed stop object remains visibly larger than the
  intended `X_t = (B_t, D_t, M_t)`;
- the remaining structure pressure is now clearer than the remaining bounded
  evidence seams.

Why it wins now:

- the nearest surviving evidence seams are now either outward compatibility
  churn or broader representation redesign, not a comparably sharp duplicated
  internal derivation seam;
- from this boundary, shrinking the mixed stop object is the stronger route to
  making the kernel more elegant as a whole without confusing host-envelope
  concerns with kernel truth;
- it keeps the humane-executive / hard-enforcement product mission central by
  separating real kernel state from outward explanatory transport.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 Evidence / deficit representation

Live pressure:

- outward truth/requirement string `gap_entries` remain in
  `cortex/requirements.py:217-250`;
- `objective_gap_signature` still assembles deficits from several evidence
  objects in `cortex/stop_runtime.py:224-233`.

Why it still matters:

- this family still pressures explicit `D_t`;
- it remains the right family to revisit once another bounded structural slice
  clarifies whether a smaller truly redundant state transport still survives.

Why it does not win now:

- after `C-B-11`, the nearest surviving evidence seams now lean more toward
  outward contract compatibility or broader representation redesign than toward
  one sharp duplicated internal derivation;
- from this boundary, another evidence slice risks either weaker gain or wider
  redesign sooner than the state/object family does.

Comparison verdict:

- `question 1`: yes, but weaker than state / object-model structure
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in
  `cortex/stop_runtime.py:549-555`.

Why it still matters:

- these remain real mathematics seams, not wording issues;
- this family still matters once state and deficit representation become small
  enough that policy knobs are the clearest remaining source of inelegance.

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

- after `C-B-11`, the clearest remaining whole-kernel pressure is again the
  still-broad stop-time object rather than the next weaker evidence seam;
- this family now most directly advances Cortex toward explicit stop-time state
  without broadening into outward contract redesign;
- it keeps the humane-executive / hard-enforcement product mission central by
  shrinking internal kernel transport rather than spending the next slice on
  weaker outward compatibility churn.

The losing families are not rejected permanently.

- `evidence / deficit representation` remains open and may return once another
  bounded structural slice clarifies the next strongest `D_t` seam;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

## 6. What This Decision Does And Does Not Decide

This note decides:

- the next Phase C implementation decision should come from the
  `state / object-model structure` family.

This note does not yet decide:

- the exact next implementation seam;
- the exact primitive that will disappear;
- whether the winning bounded move is a report transport removal, another
  derived consequence removal, or a smaller stop-object compression seam inside
  that family.

Those questions require one more exact decision artifact scoped only inside the
winning family.
