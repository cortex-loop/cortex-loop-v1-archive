# Kernel Math Remaining-Area Comparison C-F-27

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-B-8`.

It answers one campaign-level question before any new implementation slice is
allowed:

- which remaining hardening area now wins honestly against Cortex's product
  mission, the ideal kernel formalism, and the explicit kernel-truth versus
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

- `observed`: after `C-B-8`, internal challenge deficit transport is cleaner:
  `ChallengeReport.gap_entries`, requirement/truth evaluations, and challenge
  diagnostics now all carry typed internal gap entries in
  `cortex/challenges.py:27-50`,
  `cortex/challenges.py:139-267`,
  `cortex/requirements.py:28-33`,
  `cortex/requirements.py:98-243`, and
  `cortex/stop_signals.py:218-287`.
- `observed`: the stop object is still broad in `cortex/stop_runtime.py:49-61`.
- `observed`: many outward stop/control and metadata fields are already derived
  explicitly at the boundary in `cortex/stop_runtime.py:389-446` and
  `cortex/stop_runtime.py:490-520`.
- `observed`: the strongest remaining evidence-family seams are now weaker or
  broader:
  - outward requirement/truth compatibility still string-encodes `gap_entries`
    in `cortex/requirements.py:217-250`;
  - objective-gap assembly still composes from multiple evidence surfaces in
    `cortex/stop_runtime.py:253-263` and `cortex/stop_signals.py:69-89`;
  - challenge, requirement, and truth representations are improved but still
    only partially unified across producers/consumers.
- `observed`: the main heuristic seams remain hand-set in
  `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and the fixed loop threshold in
  `cortex/stop_runtime.py:248-252`.
- `observed`: the host-sensitive latency/workflow lesson remains active
  authority, so subprocess startup, SQLite connection churn, and similar
  runtime-envelope costs still do not by themselves count as kernel-math
  pressure (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` still transports rich evidence and narrower state together
  in `cortex/stop_runtime.py:49-61`;
- many outward projections are already derived at the boundary in
  `cortex/stop_runtime.py:389-446` and `cortex/stop_runtime.py:490-520`;
- the ideal formalism still places direct deletion pressure on broad mixed
  outcome transport and overlapping control summaries in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`.

Why it matters now:

- after `C-B-8`, the challenge-side representation seam is cleaner enough that
  the broad stop-time object again becomes the strongest whole-kernel elegance
  pressure;
- this family now most directly addresses the main remaining mismatch between
  current code and the ideal kernel state `X_t = (B_t, D_t, M_t)`;
- it keeps Cortex's humane-executive / hard-enforcement product mission central
  because the next gain would come from making the kernel's own stop-time state
  smaller and more explicit, not from reducing humane outward evidence.

Why it wins now:

- this family now answers the campaign's still-open structural question more
  directly than another evidence micro-slice
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:285-292`);
- from this clean boundary, it offers the strongest bounded path to
  whole-kernel elegance rather than only further representation cleanup;
- it is the family most directly aligned with making more of the live stop
  object derivable from `B_t`, `D_t`, and `M_t`.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 Evidence / deficit representation

Live pressure:

- outward requirement/truth compatibility still string-encodes `gap_entries` in
  `cortex/requirements.py:217-250`;
- objective-gap assembly still composes from several evidence objects in
  `cortex/stop_runtime.py:253-263` and `cortex/stop_signals.py:69-89`;
- challenge, requirement, and truth deficit surfaces remain only partially
  unified across the kernel.

Why it still matters:

- this family remains genuinely open;
- it still contains live representation pressure on `D_t`.

Why it does not win now:

- `C-B-8` removed the strongest nearby internal string/reparsing seam in this
  family from the current boundary;
- the nearest surviving candidates now lean either toward outward compatibility
  churn or toward broader representation redesign rather than one clearly
  strongest bounded seam;
- from this boundary, that makes the family less compelling than the still
  broad stop-time object.

Comparison verdict:

- `question 1`: yes, but weaker than state / object-model structure
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:248-252`.

Why it still matters:

- these are real mathematical seams, not wording issues;
- they remain where policy accretion could quietly re-enter.

Why it does not win now:

- the kernel still benefits more from clarifying state/object structure than
  from tuning or rationalizing downstream heuristics;
- from this boundary, a move here would still need calibration evidence or a
  stronger bounded deletion candidate than the repo currently offers;
- on current code, heuristic rationalization remains less central to whole-
  kernel elegance than making the stop-time object smaller and more explicit.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `state / object-model structure`

Reason:

- after `C-B-8`, the clearest remaining whole-kernel pressure shifts back from
  another evidence micro-seam to the still-broad stop-time object;
- this family now most directly advances Cortex toward explicit `B_t`, `D_t`,
  and `M_t` under the explicit kernel-truth vs host-envelope-truth rule;
- it keeps the humane-executive / hard-enforcement product mission central by
  tightening the kernel's own state rather than spending the next slice on
  weaker outward compatibility churn.

The losing families are not rejected permanently.

- `evidence / deficit representation` remains open and may return once the next
  bounded structural seam is clarified further;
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

The next artifact should be a bounded state/object decision note that:

- compares at least two exact candidates inside the surviving family;
- names one exact primitive or overlapping projection that should disappear if
  the slice is real;
- preserves the hard boundary law and bounded action set;
- keeps humane outward evidence transport only where it is still product-
  necessary.

The strongest initial target surfaces for that note are:

- `cortex/stop_runtime.py:49-61`
- `cortex/stop_runtime.py:389-446`
- `cortex/stop_runtime.py:490-520`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the
`state / object-model structure` family, because that family now best answers
all three controlling questions from the clean `C-B-8` boundary:

- strongest yes on whole-kernel elegance
- strongest yes on movement toward the intended mathematical object
- yes on keeping Cortex's humane-executive / hard-enforcement product mission
  central
