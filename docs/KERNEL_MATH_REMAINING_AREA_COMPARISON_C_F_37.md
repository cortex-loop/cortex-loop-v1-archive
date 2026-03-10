# Kernel Math Remaining-Area Comparison C-F-37

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-S-24`.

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

- `observed`: after `C-S-24`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the no-report challenge fallback no longer lives on
  `StopPathOutcome`; outward diagnostics now derive at the boundary in
  `cortex/stop_runtime.py:334-386`, `cortex/stop_runtime.py:443-496`, and
  `cortex/stop_runtime.py:724-736`.
- `observed`: `StopPathOutcome` is leaner again, but it still carries a mixed
  bundle in `cortex/stop_runtime.py:55-65`.
- `observed`: the strongest surviving evidence-family seams are now:
  - the truth-claims invalid-shape fallback in
    `cortex/stop_signals.py:242-252`;
  - outward truth/requirement compatibility still string-encoding
    `gap_entries` in `cortex/requirements.py:217-250`;
  - `objective_gap_signature` still being assembled from several evidence
    objects in `cortex/stop_runtime.py:217-231`.
- `observed`: the strongest surviving state/object seams are now:
  - `StopPathOutcome` still transports `challenge_report`,
    `invariant_report`, `requirement_audit`, and `truth_claims` together with
    narrower kernel state in `cortex/stop_runtime.py:55-65`;
  - many outward stop/control and metadata fields are already derived at the
    boundary in `cortex/stop_runtime.py:334-438` and
    `cortex/stop_runtime.py:443-537`;
  - the nearest surviving exact state/object candidate is now
    `challenge_report`, which still owns report-present humane evidence and
    response/executive inputs.
- `observed`: the main heuristics remain hand-set in
  `cortex/retry.py:15-21`, `cortex/graveyard.py:121-133`, and the fixed loop
  threshold in `cortex/stop_runtime.py:794-803`.

## 4. Remaining Candidate Families

### 4.1 Evidence / deficit representation

Live pressure:

- the truth-claims invalid-shape fallback still survives in
  `cortex/stop_signals.py:242-252`;
- outward truth/requirement compatibility still string-encodes `gap_entries`
  in `cortex/requirements.py:217-250`;
- `objective_gap_signature` still assembles deficits from several evidence
  objects in `cortex/stop_runtime.py:217-231`.

Why it matters now:

- this family still most directly pressures explicit `D_t`;
- after `C-S-24`, the next strongest remaining whole-kernel pressure is no
  longer the no-report stop-object transport, but the still-partially
  heterogeneous deficit representation;
- the nearest surviving evidence seams still remove duplicated or fallback
  deficit meaning more directly than the remaining state/object candidates do.

Why it wins now:

- `C-S-24` removed the strongest nearby stop-object humane-transport seam from
  the current boundary;
- the nearest surviving state/object candidates now lean more toward
  report-present humane evidence ownership than clean redundant kernel state;
- from this boundary, a bounded evidence slice is again the stronger route to
  making `D_t` more canonical without broad redesign.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 State / object-model structure

Live pressure:

- `StopPathOutcome` is still a mixed bundle in `cortex/stop_runtime.py:55-65`;
- `challenge_report` remains a broad report-present evidence object with live
  response/executive consumers.

Why it still matters:

- this family still pressures explicit stop-time state;
- it remains the right family to revisit once another bounded evidence slice
  clarifies whether a smaller truly redundant transport still survives.

Why it does not win now:

- the nearest exact candidate is no longer a clearly redundant consequence like
  `warnings` or no-report `challenge_diagnostics`;
- the strongest remaining state/object candidate, `challenge_report`, still
  owns report-present humane evidence and multiple live consumers, so it is
  less clearly the best bounded next move from this boundary;
- another state/object slice now risks drifting into broader redesign sooner
  than the evidence family does.

Comparison verdict:

- `question 1`: yes, but weaker than evidence / deficit representation
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in
  `cortex/stop_runtime.py:794-803`.

Why it still matters:

- these remain real mathematics seams, not wording issues;
- this family still matters once state and deficit representation become small
  enough that policy knobs are the clearest remaining source of inelegance.

Why it does not win now:

- the kernel still benefits more from canonicalizing `D_t` than from tuning or
  justifying downstream heuristics;
- from this boundary, a move here would still need stronger calibration
  evidence or a clearer bounded deletion candidate than the repo currently
  offers.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `evidence / deficit representation`

Reason:

- after `C-S-24`, the clearest remaining whole-kernel pressure is again the
  still-partially heterogeneous deficit object rather than the next broader
  stop-object transport;
- this family now most directly advances Cortex toward explicit `D_t` without
  broadening into challenge-report redesign;
- it keeps the humane-executive / hard-enforcement product mission central by
  sharpening truthful unmet-obligation representation rather than spending the
  next slice on a weaker state/object candidate.

The losing families are not rejected permanently.

- `state / object-model structure` remains open and may return once the next
  bounded evidence seam is removed;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

## 6. What This Decision Does And Does Not Decide

This note decides:

- the next Phase C implementation decision should come from the
  `evidence / deficit representation` family.

This note does not yet decide:

- the exact next implementation seam;
- the exact primitive that will disappear;
- whether the winning bounded move is a truth-claims fallback removal, outward
  string-compatibility boundary, or another exact deficit-derivation cleanup
  inside that family.

Those questions require one more exact decision artifact scoped only inside the
winning family.
