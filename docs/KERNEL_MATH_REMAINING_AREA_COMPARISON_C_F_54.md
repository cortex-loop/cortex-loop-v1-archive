# Kernel Math Remaining-Area Comparison C-F-54

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-S-31`.

It answers one campaign-level question before any new implementation slice is
allowed:

- which remaining hardening area now wins honestly against Cortex's product
  mission, the ideal kernel formalism, and the explicit Phase C closure gate?

This is a family-level comparison, not an implementation slice.

## 2. Governing Standard

The comparison is constrained by the active current-cycle and campaign rules:

- Phase C must reopen candidate comparison at each clean slice boundary rather
  than continue by momentum
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`);
- the current branch must distinguish kernel truth from host-envelope truth, so
  environment-sensitive runtime envelope evidence does not by itself decide a
  kernel-math winner (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`);
- closure now competes explicitly against further slicing, and a new slice must
  clearly beat closure from the current clean boundary
  (`docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:45-80`,
  `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:115-137`);
- the next move should come from fresh campaign-level selection, not from the
  next available local cleanup
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:238-245`,
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`);
- a future slice wins only if it preserves the hard boundary law, preserves the
  bounded action set, makes one live primitive disappear, and moves the code
  toward explicit `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

The comparison therefore uses these questions:

1. Does this move make the kernel more elegant as a whole?
2. Does it move Cortex toward the intended mathematical object rather than
   merely exhaust local candidates?
3. Does it keep Cortex's humane-executive / enforcement product mission
   central?
4. Does it beat closure from this clean boundary?

## 3. Current Boundary Reality

- `observed`: after `C-S-31`, the branch returned to a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: post-run `RequirementAuditEvaluation.gap` no longer rides on the
  returned stop object; post-run requirement-gap surfaces now derive from the
  report in `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:412-413`,
  `cortex/stop_runtime.py:516-518`, and
  `cortex/core.py:394-398`.
- `observed`: `StopPathOutcome` is still a mixed bundle in
  `cortex/stop_runtime.py:55-63`, transporting `challenge_report`,
  `invariant_report`, `requirement_audit`, and `truth_claims` together with
  narrower stop-time state.
- `observed`: many outward stop/control and metadata fields are already derived
  at the boundary in `cortex/stop_runtime.py:349-451` and
  `cortex/stop_runtime.py:453-539`.
- `observed`: the strongest surviving evidence-family seams are now:
  - outward truth/requirement compatibility still string-encoding
    `gap_entries` in `cortex/requirements.py:246-255`;
  - `_requirement_gap_entries(...)` still depending on typed requirement
    details before outcome return in `cortex/stop_signals.py:230-239`;
  - some evaluation objects still retaining creation-time warnings/details even
    after the post-run stop-object cuts.
- `observed`: the main heuristics remain hand-set in
  `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and
  the fixed loop threshold in `cortex/stop_runtime.py:841-842`.
- `inferred`: closure does not yet win from this boundary because the
  residual-seam gate still fails; the returned stop object remains broad enough
  that one clearer bounded next slice still beats closure
  (`docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:96-110`,
  `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:117-125`).

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` still transports evidence surfaces and narrower kernel
  state together in `cortex/stop_runtime.py:55-63`;
- many outward stop/control and metadata surfaces are already derived at the
  boundary in `cortex/stop_runtime.py:349-451` and
  `cortex/stop_runtime.py:453-539`;
- the returned requirement object still transports post-run `missing` and
  `warnings` in `cortex/stop_runtime.py:299-305`.

Why it matters now:

- this family still most directly pressures explicit stop-time state toward
  `X_t = (B_t, D_t, M_t)`;
- after `C-S-31`, the strongest remaining whole-kernel compression target is
  again the still-broad returned stop object itself;
- this is the stronger bounded route to making the kernel-owned object smaller
  without drifting into heuristic tuning or outward contract redesign.

Why it wins now:

- `C-S-31` removed the cleanest surviving requirement-gap boolean transport;
- the nearest surviving evidence seams are now either outward compatibility
  residue or broader canonicalization pressure rather than the strongest
  whole-kernel gain from this boundary;
- from this boundary, another state/object slice still clearly beats closure,
  because the returned stop object remains broader than the intended stop-time
  kernel state.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes
- `question 4`: yes

### 4.2 Evidence / deficit representation

Live pressure:

- outward truth/requirement compatibility still string-encodes `gap_entries`
  in `cortex/requirements.py:246-255`;
- `_requirement_gap_entries(...)` still depends on typed requirement details
  before outcome return in `cortex/stop_signals.py:230-239`;
- some evaluation objects still retain creation-time warnings/details even
  after the post-run stop-object cuts.

Why it still matters:

- this family still pressures explicit `D_t`;
- remaining representation seams are still real and should return later if they
  again become the strongest bounded gain.

Why it does not win now:

- after `C-S-31`, the nearest surviving evidence seams are now either outward
  compatibility residue or broader representation pressure rather than the best
  whole-kernel gain from this boundary;
- from this boundary, another evidence slice would read more like local residue
  cleanup than the strongest honest move toward a decently small formal core;
- closure still does not win, but state/object compression beats this family
  more clearly from the current boundary.

Comparison verdict:

- `question 1`: yes, but weaker than state / object-model structure
- `question 2`: partial yes
- `question 3`: yes
- `question 4`: no

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in
  `cortex/stop_runtime.py:841-842`.

Why it still matters:

- these remain real mathematics seams, not wording issues;
- this family still matters if the kernel object becomes small enough that
  policy becomes the clearest remaining source of inelegance.

Why it does not win now:

- the kernel still benefits more from shrinking the mixed stop object than
  from tuning or justifying downstream heuristics;
- from this boundary, a move here would still need stronger calibration
  evidence or a clearer bounded deletion candidate than the repo currently
  offers;
- closure still loses to a stronger bounded state/object slice before it loses
  to policy work.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly
- `question 4`: no

## 5. Family-Level Decision

The winning remaining area is:

- `state / object-model structure`

Reason:

- after `C-S-31`, the clearest remaining whole-kernel pressure is again the
  still-broad returned stop object rather than the next evidence residue;
- this family now most directly advances Cortex toward explicit `B_t`, `D_t`,
  and `M_t` under the explicit kernel-truth vs host-envelope-truth rule;
- closure does not yet win because one stronger bounded next slice still
  remains inside this family.

The losing families are not rejected permanently.

- `evidence / deficit representation` remains open and may return once the next
  bounded stop-object seam is removed;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary;
- `closure` remains the default challenger, but the residual-seam gate still
  fails because one stronger bounded next slice remains.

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
