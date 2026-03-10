# Kernel Math Remaining-Area Comparison C-F-15

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-B-6`.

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
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).

The comparison therefore uses these three questions:

1. Does this move make the kernel more elegant as a whole?
2. Does it move Cortex toward the intended mathematical object rather than
   merely exhaust local candidates?
3. Does it keep Cortex's humane-executive / enforcement product mission
   central?

## 3. Current Boundary Reality

- `observed`: after `C-B-6`, requirement deficits now flow from one canonical
  typed source in `cortex/stop_signals.py:249-258`, and the stop runtime no
  longer passes a parallel required-id fallback into objective-gap construction
  in `cortex/stop_runtime.py:256-266`.
- `observed`: the internal stop object is still broad in
  `cortex/stop_runtime.py:49-64`.
- `observed`: many outward terminal/control and metadata fields are already
  explicit compatibility projections in `cortex/stop_runtime.py:372-505`.
- `observed`: outward requirement/truth compatibility still string-encodes
  `gap_entries` in `cortex/requirements.py:217-250`.
- `observed`: challenge, requirement, truth, and invariant deficit extraction
  still remains partially split across helpers in
  `cortex/stop_signals.py:223-291`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and `cortex/stop_runtime.py:250-255`.

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` is still broader than minimal stop-time state in
  `cortex/stop_runtime.py:49-64`;
- outward projections remain explicit and derived in
  `cortex/stop_runtime.py:372-505`;
- the surviving control field `recommend_revert` still sits beside the broader
  stop object even though it is policy-sensitive in `cortex/stop_policy.py:64-78`.

Why it matters now:

- after `C-B-6`, this is again the clearest remaining whole-kernel structural
  pressure rather than a local compatibility seam;
- it remains the family most directly tied to the broad mixed outcome transport
  deletion pressure in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-347`;
- it stays close to Cortex's product mission because a smaller, more explicit
  stop-time state improves truthful bounded enforcement rather than decorative
  formalism.

Why it wins now:

- the evidence family is now materially cleaner, and its nearest remaining
  seams are either outward compatibility residue or broader evidence-algebra
  work;
- this family again offers the strongest path to whole-kernel elegance because
  the stop-time object is still visibly broader than `B_t`, `D_t`, and `M_t`;
- it keeps the humane-executive / hard-enforcement product shape central by
  tightening the controller object rather than tuning downstream heuristics or
  chipping at payload residue.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 Evidence / deficit representation

Live pressure:

- outward requirement/truth compatibility still string-encodes `gap_entries` in
  `cortex/requirements.py:217-250`;
- challenge, requirement, truth, and invariant deficit extraction still remains
  only partially unified in `cortex/stop_signals.py:223-291`.

Why it still matters:

- this family remains genuinely open;
- it still contains the clearest path toward a more canonical shared deficit
  object if the next bounded seam is real.

Why it does not win now:

- `C-B-6` removed the strongest remaining duplicated derivation path inside this
  family;
- the small end of the family now leans toward outward compatibility cleanup,
  while the broad end leans toward larger evidence-algebra redesign;
- from this clean boundary, neither end is the strongest bounded whole-kernel
  gain compared with the still-broad stop object.

Comparison verdict:

- `question 1`: yes, but weaker than state / object-model structure
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:250-255`.

Why it still matters:

- these are real mathematical seams, not just wording issues;
- they remain where symptom-specific policy accretion could reappear.

Why it does not win now:

- the kernel still benefits more from clarifying the stop-time object than from
  tuning downstream heuristics;
- a next move here would still need calibration evidence or a stronger bounded
  deletion than the current repo offers from this boundary;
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

- after `C-B-6`, the clearest remaining whole-kernel pressure is again the
  broad stop-time object rather than the next evidence compatibility seam;
- this family now most directly advances Cortex toward explicit `B_t`, `D_t`,
  and `M_t`;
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

- `cortex/stop_runtime.py:49-64`
- `cortex/stop_runtime.py:372-505`
- `cortex/stop_policy.py:64-78`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the `state / object-model
structure` family, because that family now best answers all three controlling
questions:

- it is the strongest move toward a more elegant kernel as a whole;
- it now most directly advances Cortex toward the intended mathematical object;
- it keeps the humane-executive / hard-enforcement product mission at the
  center.
