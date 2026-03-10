# Kernel Math Remaining-Area Comparison C-F-31

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-B-9`.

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

- `observed`: after `C-B-9`, no-report challenge deficits now reach
  `objective_gap_signature` through direct typed `challenge_gap_entries`, with
  the runtime sourcing them in `cortex/stop_runtime.py:125-175` and
  `build_objective_gap_signature(...)` consuming them directly in
  `cortex/stop_signals.py:218-239`.
- `observed`: the internal stop object is still broad in
  `cortex/stop_runtime.py:49-61`.
- `observed`: many outward stop/control and metadata fields are already derived
  explicitly at the boundary in `cortex/stop_runtime.py:372-452` and
  `cortex/stop_runtime.py:467-543`.
- `observed`: the strongest remaining evidence-family seams are now:
  - outward truth/requirement compatibility still string-encodes `gap_entries`
    in `cortex/requirements.py:217-250`;
  - challenge, requirement, and truth deficits are still only partially unified
    across `cortex/challenges.py:139-163`,
    `cortex/stop_signals.py:218-267`, and
    `cortex/requirements.py:217-250`;
  - the runtime still assembles `objective_gap_signature` from several evidence
    objects in `cortex/stop_runtime.py:125-255`.
- `observed`: the strongest remaining state/object seams are now:
  - `StopPathOutcome` still mixes rich evidence transport and narrower kernel
    state in `cortex/stop_runtime.py:49-61`;
  - `challenge_diagnostics` now survives only as the no-report humane fallback
    path in `cortex/stop_runtime.py:127-175` and
    `cortex/stop_runtime.py:630-636`;
  - `warnings` remains a mixed outward messaging surface assembled across
    `cortex/stop_runtime.py:106-175` and `cortex/stop_runtime.py:330-340`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and the fixed loop threshold in
  `cortex/stop_runtime.py:693-702`.
- `observed`: the host-sensitive latency/workflow lesson remains active
  authority, so subprocess startup, SQLite connection churn, and similar
  runtime-envelope costs still do not by themselves count as kernel-math
  pressure (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` still transports evidence surfaces and narrower state in
  `cortex/stop_runtime.py:49-61`;
- many outward stop/control and metadata fields are already explicitly derived
  at the boundary in `cortex/stop_runtime.py:372-452` and
  `cortex/stop_runtime.py:467-543`;
- `challenge_diagnostics` now survives only as a no-report humane fallback in
  `cortex/stop_runtime.py:127-175` and
  `cortex/stop_runtime.py:630-636`;
- `warnings` still mixes message transport with derived kernel facts in
  `cortex/stop_runtime.py:106-175` and `cortex/stop_runtime.py:330-340`.

Why it matters now:

- after `C-B-9`, the strongest nearby internal challenge-deficit seam is gone,
  so the clearest whole-kernel pressure shifts back to the still-broad
  stop-time object;
- this family remains the strongest route to shrinking broad mixed outcome
  transport toward explicit `B_t`, `D_t`, and `M_t`;
- it keeps Cortex's humane-executive / hard-enforcement product mission central
  because a smaller, more explicit stop-time object improves the real
  completion-boundary controller rather than only polishing one remaining
  compatibility seam.

Why it wins now:

- the evidence family just landed another real bounded gain in `C-B-9`, so its
  nearest remaining candidates are either weaker outward compatibility edges or
  broader representation redesigns;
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
- challenge, requirement, and truth deficits remain only partially unified
  across `cortex/challenges.py:139-163`,
  `cortex/stop_signals.py:218-267`, and
  `cortex/requirements.py:217-250`;
- the runtime still assembles `objective_gap_signature` from several evidence
  objects in `cortex/stop_runtime.py:125-255`.

Why it still matters:

- this family remains genuinely open;
- it still contains the clearest path toward making `D_t` read more canonically
  if the next bounded seam is real.

Why it does not win now:

- `C-B-9` removed the strongest small no-report challenge-deficit seam from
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
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:693-702`.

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

- after `C-B-9`, the clearest remaining whole-kernel pressure is again the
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

- `cortex/stop_runtime.py:49-61`
- `cortex/stop_runtime.py:372-543`
- `cortex/stop_runtime.py:630-715`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the `state / object-model
structure` family, because that family now best answers all three controlling
questions from the clean `C-B-9` boundary:

- strongest yes on whole-kernel elegance
- strongest yes on movement toward the intended mathematical object
- yes on keeping Cortex's humane-executive / hard-enforcement product mission
  central
