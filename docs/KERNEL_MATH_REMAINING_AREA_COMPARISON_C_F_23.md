# Kernel Math Remaining-Area Comparison C-F-23

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-B-7`.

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
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`);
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

- `observed`: after `C-B-7`, no-report challenge deficits now reach
  `objective_gap_signature` through one canonical structured diagnostic path in
  `cortex/stop_signals.py:220-240`, with the runtime no longer passing the
  extra `missing_challenge_coverage` boolean into objective-gap assembly in
  `cortex/stop_runtime.py:254-264`.
- `observed`: the internal stop object is still broad in
  `cortex/stop_runtime.py:49-62`.
- `observed`: many outward stop/control and metadata fields are already derived
  explicitly at the boundary in `cortex/stop_runtime.py:372-520`.
- `observed`: the strongest remaining evidence-family seams are now:
  - outward truth/requirement compatibility still string-encodes `gap_entries`
    in `cortex/requirements.py:217-250`;
  - no-report challenge deficits still depend on diagnostic string reparsing in
    `cortex/stop_signals.py:220-225` and `cortex/stop_signals.py:284-291`;
  - the runtime still reconstructs `objective_gap_signature` from multiple
    evidence objects in `cortex/stop_runtime.py:126-216` and
    `cortex/stop_runtime.py:254-264`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and the fixed loop threshold in
  `cortex/stop_runtime.py:249-253`.
- `observed`: the host-sensitive latency/workflow lesson remains active
  authority, so subprocess startup, SQLite connection churn, and similar
  runtime-envelope costs still do not by themselves count as kernel-math
  pressure (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` still mixes evidence transport, bounded state, and control
  summaries in `cortex/stop_runtime.py:49-62`;
- outward projections remain explicit and derived in
  `cortex/stop_runtime.py:372-520`;
- `recommend_revert` still sits on the stop object even though it remains
  policy-sensitive in `cortex/stop_policy.py:64-78`;
- `challenge_diagnostics`, `challenge_report`, `requirement_audit`,
  `truth_claims`, and `invariant_report` still sit beside the narrower state
  carriers `stop_attempt_signature`, `objective_gap_state`,
  `objective_gap_unchanged_attempts`, and `objective_gap_signature`.

Why it matters now:

- after `C-B-7`, the challenge side of `D_t` is cleaner, so the clearest whole-
  kernel pressure returns to the still-broad stop-time object;
- this family remains the strongest route to shrinking broad mixed outcome
  transport toward explicit `B_t`, `D_t`, and `M_t`;
- it keeps Cortex's humane-executive / hard-enforcement product mission central
  because a smaller, more explicit stop-time object improves the real
  completion-boundary controller rather than only polishing one remaining
  compatibility seam.

Why it wins now:

- the evidence family just landed another real bounded gain in `C-B-7`, so its
  nearest remaining candidates are either weaker compatibility edges or broader
  representation redesigns;
- this family now most directly answers the formalism's deletion pressure on
  broad mixed transport and overlapping boundary projections
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`);
- from this boundary, it offers the strongest bounded path to whole-kernel
  elegance while keeping kernel truth distinct from host-envelope truth.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 Evidence / deficit representation

Live pressure:

- outward truth/requirement compatibility still string-encodes `gap_entries` in
  `cortex/requirements.py:217-250`;
- no-report challenge deficits still rely on diagnostic string reparsing in
  `cortex/stop_signals.py:220-225` and `cortex/stop_signals.py:284-291`;
- the runtime still assembles `objective_gap_signature` from multiple evidence
  objects in `cortex/stop_runtime.py:126-216` and `cortex/stop_runtime.py:254-264`.

Why it still matters:

- this family remains genuinely open;
- it still contains the clearest path toward making `D_t` read more canonically
  if the next bounded seam is real.

Why it does not win now:

- `C-B-7` removed the strongest small duplicated challenge deficit path from
  this boundary;
- the small end of the family now leans toward outward compatibility cleanup,
  while the larger end leans toward broader representation redesign;
- from this clean boundary, neither end is as strong a bounded whole-kernel
  elegance gain as the still-broad stop object.

Comparison verdict:

- `question 1`: yes, but weaker than state / object-model structure
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:249-253`.

Why it still matters:

- these are real mathematical seams, not just wording issues;
- they remain where policy accretion could quietly re-enter.

Why it does not win now:

- the kernel still benefits more from clarifying the stop-time object than from
  tuning downstream heuristics;
- from this boundary, a move here would still need calibration evidence or a
  stronger bounded deletion candidate than the repo currently offers;
- on the current repo state, heuristic rationalization remains less central to
  whole-kernel elegance than compressing the live stop object.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `state / object-model structure`

Reason:

- after `C-B-7`, the clearest remaining whole-kernel pressure is again the
  broad stop-time object rather than the next evidence compatibility seam;
- this family now most directly advances Cortex toward explicit `B_t`, `D_t`,
  and `M_t` under the explicit kernel-truth vs host-envelope-truth rule;
- it keeps the humane-executive / hard-enforcement product mission central by
  tightening the controller as one product rather than consuming another
  compatibility-only cleanup.

The losing families are not rejected permanently.

- `evidence / deficit representation` remains open and may return once the next
  bounded stop-object pressure is clarified further;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

## 6. What This Decision Does And Does Not Decide

This note decides:

- the next Phase C implementation decision should come from the
  `state / object-model structure` family.

This note does not yet decide:

- the exact next implementation seam;
- the exact primitive that will disappear;
- whether the winning bounded move is one more micro-slice or one slightly
  broader but still tightly bounded structural slice inside that family.

Those questions require one more exact decision artifact scoped only inside the
winning family.

## 7. Required Next Artifact

The next artifact should be a bounded state/object-model decision note that:

- compares at least two exact candidates inside the surviving family;
- names one exact primitive or overlapping projection that should disappear if
  the slice is real;
- preserves the hard boundary law and bounded action set;
- keeps outward compatibility only where it is still product-necessary.

The strongest initial target surfaces for that note are:

- `cortex/stop_runtime.py:49-62`
- `cortex/stop_runtime.py:372-520`
- `cortex/stop_policy.py:64-78`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the `state / object-model
structure` family, because that family now best answers all three controlling
questions from the clean `C-B-7` boundary:

- strongest yes on whole-kernel elegance
- strongest yes on movement toward the intended mathematical object
- yes on keeping Cortex's humane-executive / hard-enforcement product mission
  central
