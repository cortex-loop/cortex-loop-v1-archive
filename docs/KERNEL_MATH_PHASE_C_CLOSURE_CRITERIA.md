# Kernel Math Phase C Closure Criteria

Date: 2026-03-10

## 1. Purpose

This note defines when Phase C should stop implementation slicing and begin
closure audit.

It exists to prevent two different failure modes:

- premature closure because the branch feels calmer than it was;
- endless looping because "elegance" is treated as an infinite taste target
  rather than a bounded audit judgment.

This note is not a scorecard, not a release note, and not permission to
declare the kernel perfect.

## 2. Governing Standard

This closure gate inherits the active current-cycle rules:

- Phase C success is qualitative and repo-legible, not numeric
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:539-564`);
- later slices only win if they preserve the hard boundary law, preserve the
  bounded action set, remove a live primitive, and move code toward explicit
  `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:372-388`);
- the current campaign remains strong but not yet elegant enough, and closure
  must not be claimed early
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:198-234`,
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:311-324`);
- host-envelope evidence must stay visible but cannot by itself decide kernel
  closure
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-358`).
- shipped adapter surfaces still must preserve kernel-owned truthful stop
  behavior, so closure cannot ignore adapter-preservation evidence
  (`docs/ADAPTER_VALIDATION.md:8-24`,
  `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:514-516`).
- the final-core target and its formal-spec outline now define the paper-ready
  object/map bar for late closure judgment
  (`docs/KERNEL_MATH_FINAL_CORE_PLAN.md`,
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`).

## 3. What Closure Means

Phase C closure does **not** mean:

- the kernel has become a perfect formal theory;
- every heuristic is calibrated;
- every later-cycle compression idea has been implemented;
- no future mathematical improvement is possible.

Phase C closure **does** mean:

- the current cycle has reached a decently small formal core;
- the remaining defects are honestly bounded or explicitly deferred;
- no clearly stronger bounded next slice still beats closure from the current
  clean boundary.

## 4. Blocking Closure Gates

These gates must all pass before the repo can switch from slicing to closure
audit.

### 4.1 Mission Gate

The repo must still read as one Cortex product:

- one humane executive-layer product with a hard completion-boundary
  enforcement kernel
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:514-515`);
- no drift into planner, supervisor, or reward-optimizer behavior;
- humane support remains subordinate to truth rather than replacing it.

If this gate fails, do not close.

### 4.2 Hard-Boundary Gate

The hard kernel law must still be explicit and intact:

- hard truth boundary remains auditable in live code;
- bounded action set remains intact;
- truthful stuck remains a clean bounded exit, not failure theater.

If this gate fails, do not close.

### 4.3 Formal-Object Gate

A mathematically serious reader must be able to answer, from repo surfaces:

- what object the kernel evaluates at stop time;
- what counts as state, evidence, and transition;
- what the named abstraction, verdict, memory-dynamics, control, and runtime
  projection maps are supposed to be;
- what the current objective-gap relation means;
- what counts as hard constraint versus heuristic.

This is the existing Phase C success requirement
(`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:541-552`), restated here as a
closure blocker.

If this gate fails, do not close.

### 4.4 Residual-Seam Gate

No clearly stronger bounded next slice may remain.

For this gate to pass:

- a fresh clean-boundary comparison must have been run;
- no candidate may remain that clearly removes a live primitive and improves
  the kernel as a whole more than closure would;
- remaining concerns must either be:
  - later-cycle structural candidates,
  - broader redesign pressure,
  - or weaker local cleanup that no longer honestly beats closure.

Once `docs/KERNEL_MATH_FINAL_CORE_PLAN.md` is active authority, a candidate
should beat closure only if it still produces a clear top-level kernel-object
shape reduction or collapses a full projection path. Residue-only nested-leaf
cleanup should lose by default from that point.

If this gate fails, do not close.

### 4.5 Adapter-Preservation Gate

Shipped adapters must still preserve the kernel's product truth at closure time.

For this gate to pass:

- the current shipped adapter contract must still hold, as defined in
  `docs/ADAPTER_VALIDATION.md`;
- the repo must have either:
  - fresh live adapter validation evidence,
  - or an explicit cited defer decision explaining why live validation is still
    stale while shipped status remains unchanged;
- `docs/ADAPTERS.md`, `docs/ADAPTER_VALIDATION.md`, and
  `docs/CORTEX_REALIZATION_MODEL.md` must not materially disagree about current
  runtime status or blocker shape;
- recent kernel compression must not have silently removed or weakened adapter
  functionality that the kernel still claims to support.

If this gate fails, do not close.

## 5. Judgment Gates

These are not numeric blockers, but the closure audit must answer them
explicitly and convincingly.

### 5.1 Elegance / Minimality Judgment

The closure audit should be able to say, with citations:

- the stop-time object is materially smaller and less mixed than at campaign
  rebaseline;
- the late-phase final-core target is explicit enough that humane and
  adapter-facing explanation increasingly reads as projection from canonical
  kernel state and evidence rather than a second hidden state layer;
- surviving transports are not obviously redundant in the current cycle;
- remaining inelegance is real, but no longer dominated by one obvious current
  primitive that should simply disappear next.

### 5.2 Mathematical Honesty Judgment

The closure audit should be able to say:

- the formal object is explicit enough to explain in one pass;
- heuristics and thresholds are still hand-set where they remain, but they are
  honestly labeled;
- the repo does not overclaim beauty, calibration, or theoretical richness.

### 5.3 Product Judgment

The closure audit should be able to say:

- the kernel still serves Cortex's product mission directly;
- recent compression has not weakened humane support or truthful enforcement;
- the branch still reads as one product rather than split philosophies;
- humane outward guidance and adapter-facing stop explanation are increasingly
  boundary projections from kernel state and evidence, not a second hidden
  kernel philosophy carried by parallel transports.

## 6. Anti-Loop Rule

This rule exists so "elegance" does not create infinite Phase C work.

At a clean boundary:

- do **not** ask whether the kernel is perfectly elegant;
- ask whether a clearly stronger bounded next slice still exists;
- if yes, continue with that slice;
- if no, begin closure audit rather than inventing another micro-slice.

The burden of proof flips at this point:

- before closure, a new slice must prove it clearly beats closure from the
  current boundary;
- otherwise closure audit wins by default.

If closure audit fails, it must fail for a concrete cited reason such as:

- one live primitive still obviously should disappear;
- one major formal ambiguity still prevents a serious reader from explaining the
  kernel;
- one mission-level drift still remains unresolved.

That failure should reopen one exact bounded slice, not restart open-ended
search.

## 7. Closure Procedure

When Phase C appears close to done:

1. start from a clean slice boundary;
2. run one fresh remaining-areas comparison;
3. run this closure gate;
4. write one explicit closure-audit artifact answering:
   - which blocking gates pass;
   - which judgment gates pass;
   - what adapter-preservation evidence or defer rationale backs closure;
   - what remains open but is now later-cycle work;
   - why no stronger bounded next slice still beats closure;
5. only then declare the campaign ready to transition from hardening to closure
   audit.

## 8. Current Status Note

This note does **not** itself declare Phase C closed.

At the time this note was added:

- the branch still had one live exact implementation artifact,
  `C-S-27`, selected from the clean `C-F-43` boundary;
- the closure gate therefore exists now as active authority, but not as a claim
  that the current branch has already satisfied it.
