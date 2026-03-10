# Kernel Math Remaining-Area Comparison C-F-13

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-S-17`.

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

- `observed`: after `C-S-17`, the internal stop object is leaner, but it still
  mixes evidence, bounded state, and a few surviving control/memory fields in
  `cortex/stop_runtime.py:49-64`.
- `observed`: the strongest overlapping stored control projection
  (`stop_stage`) is now gone, and outward control/terminal compatibility is
  already derived explicitly at the boundary in
  `cortex/stop_runtime.py:376-439` and `cortex/stop_runtime.py:458-505`.
- `observed`: the current deficit state is still assembled late from
  heterogeneous challenge, requirement, truth, and invariant surfaces in
  `cortex/stop_runtime.py:243-266` and `cortex/stop_signals.py:225-291`.
- `observed`: outward requirement/truth compatibility still carries encoded
  `gap_entries` even though the internal deficit entries are now typed in
  `cortex/requirements.py:217-250`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and `cortex/stop_runtime.py:250-255`.

## 4. Remaining Candidate Families

### 4.1 Evidence / deficit representation

Live pressure:

- the kernel still reconstructs `objective_gap_signature` from heterogeneous
  report/evidence objects at stop time in `cortex/stop_runtime.py:256-266`;
- gap extraction still remains split across challenge, requirement, truth, and
  invariant helpers in `cortex/stop_signals.py:225-291`;
- outward requirement/truth compatibility still string-encodes `gap_entries`
  even after the internal transport became typed in
  `cortex/requirements.py:217-250`.

Why it matters now:

- this family is now the clearest path toward making `D_t` more explicit as the
  kernel's primary mathematical object rather than a late assembled signature;
- it improves the controller as one product because the humane executive layer
  and the hard enforcement layer both depend on the same truthful account of
  what remains unmet;
- it pressures real duplication and compatibility residue rather than inventing
  a new theory layer.

Why it wins now:

- after `C-S-17`, the next strongest whole-kernel elegance gain is no longer
  another obvious stored control projection; it is making the deficit object
  itself read more canonically;
- this family now answers the intended-formalism question more directly because
  `D_t` remains the least explicit part of `X_t = (B_t, D_t, M_t)`;
- it keeps Cortex's product mission central because it improves how unmet
  obligations are represented, not how agents are cosmetically managed.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 State / object-model structure

Live pressure:

- `StopPathOutcome` is still broader than minimal stop-time state in
  `cortex/stop_runtime.py:49-64`;
- outward projections remain explicit and derived in
  `cortex/stop_runtime.py:376-439` and `cortex/stop_runtime.py:458-505`.

Why it still matters:

- this family remains materially open;
- it still carries the broad stop-object pressure highlighted by the campaign
  rebaseline.

Why it does not win now:

- the strongest recent stored-control redundancy has already been removed;
- the nearest surviving control bit, `recommend_revert`, is still policy
  sensitive in `cortex/stop_policy.py:64-78`, and tests show it cannot be read
  as a pure projection of the surviving stop object because the same
  `session_status` can change across strict/advisory policy contexts
  (`tests/test_stop_policy.py:22-66`);
- from this clean boundary, another structural move inside this family now looks
  more likely to become either a marginal micro-slice or a broader refactor
  before the deficit object is clarified further.

Comparison verdict:

- `question 1`: yes, but weaker than evidence / deficit representation
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:250-255`.

Why it still matters:

- these are genuine mathematics seams, not just wording cleanup;
- they remain where local policy accretion could quietly return.

Why it does not win now:

- the kernel still benefits more from clarifying the deficit object than from
  tuning downstream heuristics;
- a next move here would need calibration evidence or a clearer bounded deletion
  than the repo currently offers from this boundary;
- on the current repo state, heuristic rationalization is still less central to
  whole-kernel elegance than making the deficit state itself more canonical.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `evidence / deficit representation`

Reason:

- after `C-S-17`, the clearest remaining whole-kernel pressure is no longer a
  stored control projection; it is that the deficit object still exists mostly
  as a reconstruction across heterogeneous evidence/report surfaces;
- this family now most directly advances Cortex toward explicit `D_t`;
- it keeps the humane-executive / hard-enforcement product mission central by
  sharpening truthful unmet-obligation representation instead of drifting into
  cosmetic cleanup or score-making.

The losing families are not rejected permanently.

- `state / object-model structure` remains open and may return once the deficit
  object is more explicit;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

## 6. What This Decision Does And Does Not Decide

This note decides:

- the next Phase C implementation decision should come from the
  `evidence / deficit representation` family.

This note does not yet decide:

- the exact next implementation seam;
- the exact primitive that will disappear;
- whether the winning bounded move is one more compatibility-removal slice or a
  slightly broader representation-compression slice inside that family.

Those questions require one more exact decision artifact scoped only inside the
winning family.

## 7. Required Next Artifact

The next artifact should be a bounded evidence/deficit decision note that:

- compares at least two exact candidates inside the surviving family;
- names one exact transport, compatibility seam, or duplicated derivation path
  that should disappear if the slice is real;
- preserves the hard boundary law and bounded action set;
- keeps outward compatibility only where it is still product-necessary.

The strongest initial target surfaces for that note are:

- `cortex/requirements.py:217-250`
- `cortex/stop_runtime.py:256-266`
- `cortex/stop_signals.py:251-282`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the `evidence / deficit
representation` family, because that family now best answers all three
controlling questions:

- it is the strongest move toward a more elegant kernel as a whole;
- it now most directly advances Cortex toward the intended mathematical object;
- it keeps the humane-executive / hard-enforcement product mission at the
  center.
