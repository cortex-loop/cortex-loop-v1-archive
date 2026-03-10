# Kernel Math Remaining-Area Comparison C-F-11

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after the governance sync work.

It answers one campaign-level question before any new implementation slice is
allowed:

- which remaining hardening area now wins honestly against Cortex's product
  mission and the ideal kernel formalism?

This is a family-level comparison, not an implementation slice.

## 2. Governing Standard

The comparison is constrained by the active current-cycle and campaign rules:

- Phase C must reopen candidate comparison at each clean slice boundary rather
  than continue by momentum
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`);
- the next move should come from fresh campaign-level selection, not from the
  next available local cleanup
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`);
- a future slice wins only if it preserves the hard boundary law, preserves the
  bounded action set, makes one live primitive disappear, and moves the code
  toward explicit `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:365-379`).

The comparison therefore uses these three questions:

1. Does this move make the kernel more elegant as a whole?
2. Does it move Cortex toward the intended mathematical object rather than
   merely exhaust local candidates?
3. Does it keep Cortex's humane-executive / enforcement product mission central?

## 3. Remaining Candidate Families

### 3.1 Evidence / deficit representation

Live pressure:

- typed internal gap-entry transport now exists across challenge, requirement,
  and truth surfaces, but outward requirement/truth compatibility still uses
  encoded strings in `cortex/requirements.py:228-243`;
- challenge, requirement, and truth evidence still remain only partially unified
  in `cortex/stop_signals.py:225-282`.

Why it still matters:

- this is the clearest remaining representation seam;
- a future cycle may still need a more canonical deficit/evidence object.

Why it does not win now:

- the strongest live pressure inside this area is now split between
  compatibility residue and broader algebra unification;
- the small end of the family risks devolving into another compatibility cleanup
  rather than a whole-kernel elegance gain;
- the broad end of the family risks pulling Phase C into wider evidence-algebra
  redesign before the object-model pressure is resolved.

Comparison verdict:

- `question 1`: partial yes, but not the strongest yes
- `question 2`: partial yes, but the next honest move in this family is not yet
  the clearest bounded deletion
- `question 3`: yes, but less directly than state/object compression

### 3.2 State / object-model structure

Live pressure:

- the internal stop object is still broad in `cortex/stop_runtime.py:49-65`;
- many outward terminal/control fields are already explicit derived
  compatibility projections in `cortex/stop_runtime.py:412-503`;
- the ideal formalism's strongest current deletion pressure is still broad mixed
  outcome transport not part of `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`).

Why it still matters:

- this is now the main structural elegance gap named by the campaign
  rebaseline (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:285-292`);
- this is the remaining family most directly tied to the intended mathematical
  object `X_t = (B_t, D_t, M_t)`;
- this family stays close to Cortex's product mission because a smaller, more
  explicit stop-time state improves truthful bounded enforcement rather than
  decorative formalism.

Why it wins now:

- it is the family most likely to make the kernel more elegant as a whole, not
  merely cleaner locally;
- it directly pressures the live kernel toward explicit state rather than toward
  another outward compatibility cleanup;
- it offers a bounded next step: choose one exact primitive inside broad stop
  transport or overlapping terminal/control summary that can disappear without
  widening runtime behavior.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 3.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop threshold remains hand-set in `cortex/stop_runtime.py:262-266`.

Why it still matters:

- these are real mathematical seams, not just wording issues;
- they remain the main place where symptom-specific accretion could recur.

Why it does not win now:

- the heuristics still sit downstream of the more primary state/object question;
- a next move here would need either calibration evidence or a stronger
  abstraction claim, and neither is yet the clearest bounded deletion from the
  current clean boundary;
- on the current repo state, improving heuristic rationality is less central to
  the kernel's whole-form elegance than making the stop-time state smaller and
  more explicit.

Comparison verdict:

- `question 1`: partial yes, but weaker than state/object structure
- `question 2`: partial yes
- `question 3`: yes, but not as directly

## 4. Family-Level Decision

The winning remaining area is:

- `state / object-model structure`

Reason:

- it is the family most clearly aligned with the current campaign's main
  unresolved elegance gap;
- it most directly advances the kernel toward explicit `B_t`, `D_t`, and `M_t`;
- it improves the controller as one product rather than just consuming another
  local cleanup candidate.

The losing families are not rejected permanently.

- `evidence / deficit representation` remains open and likely follows soon after
  the structural pressure is clarified further;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

## 5. What This Decision Does And Does Not Decide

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

## 6. Required Next Artifact

The next artifact should be a bounded state/object-model decision note that:

- compares at least two exact candidates inside the surviving family;
- names one exact primitive or overlapping projection that should disappear if
  the slice is real;
- preserves the hard boundary law and bounded action set;
- keeps outward compatibility only where it is still product-necessary.

The strongest initial target surfaces for that note are:

- `cortex/stop_runtime.py:49-65`
- `cortex/stop_runtime.py:412-503`
- `cortex/stop_policy.py:79-85`

## 7. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the `state / object-model
structure` family, because that family now best answers all three controlling
questions:

- it is the strongest move toward a more elegant kernel as a whole;
- it most directly advances Cortex toward the intended mathematical object;
- it keeps the humane-executive / hard-enforcement product mission at the
  center.
