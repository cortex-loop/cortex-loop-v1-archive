# Kernel Math Remaining-Area Comparison C-F-21

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-S-20`.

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

- `observed`: after `C-S-20`, the internal stop object is leaner in
  `cortex/stop_runtime.py:49-62`.
- `observed`: the remaining stop object fields now cluster closer to canonical
  boundary state and evidence:
  - `stop_attempt_signature`, `objective_gap_state`,
    `objective_gap_unchanged_attempts`, and `objective_gap_signature` are the
    clearest surviving memory/state primitives in
    `cortex/stop_runtime.py:59-62`;
  - `recommend_revert` is still policy-sensitive through
    `cortex/stop_policy.py:64-78`;
  - `challenge_diagnostics`, `challenge_report`, `requirement_audit`,
    `truth_claims`, and `invariant_report` still carry outward explanatory
    evidence used by the product.
- `observed`: the strongest remaining evidence-family seams are now:
  - outward requirement/truth compatibility still string-encodes `gap_entries`
    in `cortex/requirements.py:217-250`;
  - challenge, requirement, truth, and invariant deficit extraction still
    remains partially split across helpers in
    `cortex/stop_signals.py:221-287`;
  - the runtime still reconstructs `objective_gap_signature` from heterogeneous
    challenge, requirement, truth, and invariant surfaces in
    `cortex/stop_runtime.py:126-216` and `cortex/stop_runtime.py:254-265`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and the fixed loop threshold in
  `cortex/stop_runtime.py:253`.
- `observed`: the host-sensitive latency/workflow lesson is now carried as
  authority, so subprocess startup, store connection churn, and similar
  runtime-envelope costs do not by themselves count as kernel-math pressure
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).

## 4. Remaining Candidate Families

### 4.1 Evidence / deficit representation

Live pressure:

- `objective_gap_signature` is still assembled from heterogeneous evidence
  objects rather than from one cleaner explicit deficit object in
  `cortex/stop_runtime.py:254-265`;
- `_challenge_gap_entries(...)`, `_requirement_gap_entries(...)`,
  `_truth_claims_gap_entries(...)`, and `_invariant_gap_entries(...)` still
  extract deficits through different representational routes in
  `cortex/stop_signals.py:221-287`;
- outward requirement/truth compatibility still carries encoded `gap_entries`
  strings in `cortex/requirements.py:217-250`.

Why it matters now:

- after `C-S-20`, the next strongest whole-kernel pressure is making `D_t`
  more explicit, not shaving another obviously inferred stop-object scalar;
- this family now most directly answers the formalism's pressure for explicit
  deficit state rather than parallel representation paths
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`);
- it keeps Cortex's humane-executive / hard-enforcement product mission central
  because the humane prompts and hard verdicts both depend on the kernel
  carrying truthful unmet-obligation structure, not just neat outward
  projections.

Why it wins now:

- the state/object family is materially leaner after `C-S-19` and `C-S-20`,
  so its nearest remaining candidates are less obviously redundant;
- the evidence family now offers the strongest bounded path to making the
  kernel's real deficit object more explicit as a whole;
- this family best advances the code toward explicit `D_t` from the current
  boundary.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 State / object-model structure

Live pressure:

- the stop object is still broad in `cortex/stop_runtime.py:49-62`;
- outward projections remain explicit and derived in
  `cortex/stop_runtime.py:355-526`;
- some surviving fields still sit near the boundary object even though not all
  are obviously irreducible.

Why it still matters:

- this family remains genuinely open;
- it still contains the clearest route to a smaller stop-time object if the
  next bounded exact seam is real.

Why it does not win now:

- after `C-S-19` and `C-S-20`, the easiest overlapping stop transports are
  mostly gone;
- the nearest remaining candidates are weaker bounded wins:
  - `recommend_revert` leans toward policy replay because it remains sensitive
    to mode and strict-gate inputs in `cortex/stop_policy.py:64-78`;
  - `challenge_diagnostics` still carries rich humane explanatory evidence used
    by repair targets and assisted output, so deleting it now would risk
    product drift rather than elegance;
- from this boundary, the remaining whole-kernel gain is stronger in the
  deficit object than in one more stop-object shave.

Comparison verdict:

- `question 1`: yes, but weaker than evidence / deficit representation
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:253`.

Why it still matters:

- these are real mathematical seams, not cosmetic issues;
- they remain where policy accretion could quietly re-enter.

Why it does not win now:

- the kernel still benefits more from clarifying the explicit deficit object
  than from tuning downstream heuristics;
- from this boundary, a move here would still need calibration evidence or a
  stronger bounded deletion candidate than the repo currently offers;
- heuristic rationalization remains secondary while the representation of `D_t`
  is still less explicit than it should be.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `evidence / deficit representation`

Reason:

- after `C-S-20`, the clearest remaining whole-kernel pressure is making the
  deficit object itself more explicit, not consuming another less-convincing
  stop-object candidate by momentum;
- this family now most directly advances Cortex toward explicit `D_t` under the
  current formalism;
- it keeps the humane-executive / hard-enforcement product mission central by
  tightening the truthful unmet-obligation object shared by both humane
  guidance and hard completion-boundary enforcement.

The losing families are not rejected permanently.

- `state / object-model structure` remains open and may return once the next
  bounded deficit-representation pressure is clarified further;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

## 6. What This Decision Does And Does Not Decide

This note decides:

- the next Phase C implementation decision should come from the
  `evidence / deficit representation` family.

This note does not yet decide:

- the exact next implementation seam;
- the exact primitive that will disappear;
- whether the winning bounded move is one more micro-slice or one slightly
  broader but still tightly bounded representation slice inside that family.

Those questions require one more exact decision artifact scoped only inside the
winning family.

## 7. Required Next Artifact

The next artifact should be a bounded evidence/deficit decision note that:

- compares at least two exact candidates inside the surviving family;
- names one exact primitive or parallel representation path that should
  disappear if the slice is real;
- preserves the hard boundary law and bounded action set;
- keeps outward compatibility only where it is still product-necessary.

The strongest initial target surfaces for that note are:

- `cortex/stop_runtime.py:126-216`
- `cortex/stop_runtime.py:254-265`
- `cortex/stop_signals.py:221-287`
- `cortex/requirements.py:217-250`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the `evidence / deficit
representation` family, because that family now best answers all three
controlling questions from the clean `C-S-20` boundary:

- strongest yes on whole-kernel elegance
- strongest yes on movement toward explicit `D_t`
- yes on keeping Cortex's humane-executive / hard-enforcement product mission
  central
