# Kernel Math Remaining-Area Comparison C-F-25

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-S-21`.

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

- `observed`: after `C-S-21`, the internal stop object is leaner in
  `cortex/stop_runtime.py:49-61`; the last overlapping control projection,
  `recommend_revert`, is now boundary-derived rather than stored.
- `observed`: many outward stop/control and metadata fields are already derived
  explicitly at the boundary in `cortex/stop_runtime.py:390-446` and
  `cortex/stop_runtime.py:449-536`.
- `observed`: the strongest remaining evidence-family seams are now:
  - outward truth/requirement compatibility still string-encodes `gap_entries`
    in `cortex/requirements.py:217-250`;
  - no-report challenge deficits still depend on diagnostic string reparsing in
    `cortex/stop_signals.py:219-225` and `cortex/stop_signals.py:284-291`;
  - the runtime still assembles `objective_gap_signature` from multiple
    evidence objects in `cortex/stop_runtime.py:125-263`.
- `observed`: the strongest remaining state/object seams are now weaker:
  - `challenge_diagnostics` still carries humane explanatory evidence to
    outward responses in `cortex/stop_runtime.py:393` and
    `cortex/stop_runtime.py:493`;
  - challenge repair guidance still depends on that richer evidence in
    `cortex/stop_runtime.py:743-810`;
  - the surviving state carriers `stop_attempt_signature`,
    `objective_gap_state`, `objective_gap_unchanged_attempts`, and
    `objective_gap_signature` are already much closer to explicit `B_t`, `D_t`,
    and `M_t`.
- `observed`: the main heuristic seams remain hand-set in
  `cortex/retry.py:15-21`, `cortex/graveyard.py:121-133`, and the fixed loop
  threshold in `cortex/stop_runtime.py:248-252` and
  `cortex/stop_runtime.py:674-675`.
- `observed`: the host-sensitive latency/workflow lesson remains active
  authority, so subprocess startup, SQLite connection churn, and similar
  runtime-envelope costs still do not by themselves count as kernel-math
  pressure (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).

## 4. Remaining Candidate Families

### 4.1 Evidence / deficit representation

Live pressure:

- outward truth/requirement compatibility still string-encodes `gap_entries` in
  `cortex/requirements.py:217-250`;
- no-report challenge deficits still rely on diagnostic string reparsing in
  `cortex/stop_signals.py:219-225` and `cortex/stop_signals.py:284-291`;
- the runtime still assembles `objective_gap_signature` from multiple evidence
  objects in `cortex/stop_runtime.py:125-263`.

Why it matters now:

- after `C-S-21`, the object side is leaner, so the clearest whole-kernel
  pressure shifts back to making `D_t` itself read more canonically;
- this family now contains the strongest remaining path to make explicit deficit
  state more primary and less reconstructed;
- it keeps Cortex's humane-executive / hard-enforcement product mission central
  because better deficit representation directly improves truthful unmet-
  obligation tracking rather than only polishing compatibility or commentary.

Why it wins now:

- the state/object family just removed its strongest overlapping control
  projection, so its nearest surviving candidates are either richer humane
  evidence transports or canonical memory-bearing primitives;
- this family now more directly answers the formalism's deletion pressure on
  remaining encoded outward compatibility and reparsing/duplicated deficit
  derivation paths (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`);
- from this boundary, it offers the strongest bounded path to whole-kernel
  elegance without confusing host-envelope issues for kernel truth.

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 State / object-model structure

Live pressure:

- `StopPathOutcome` still transports rich evidence and state together in
  `cortex/stop_runtime.py:49-61`;
- `challenge_diagnostics`, `challenge_report`, `requirement_audit`,
  `truth_claims`, and `invariant_report` still sit beside the narrower state
  carriers `stop_attempt_signature`, `objective_gap_state`,
  `objective_gap_unchanged_attempts`, and `objective_gap_signature`;
- many outward projections are already derived at the boundary in
  `cortex/stop_runtime.py:390-446` and `cortex/stop_runtime.py:449-536`.

Why it still matters:

- this family remains genuinely open;
- it still contains the broadest structural elegance question in the stop-time
  object.

Why it does not win now:

- `C-S-21` removed the strongest nearby overlapping control projection from
  this boundary;
- the nearest surviving small candidates now lean toward rich humane evidence
  transport, especially `challenge_diagnostics`, rather than obviously
  redundant state;
- from this clean boundary, that makes the family less clearly bounded than the
  remaining `D_t` representation seams.

Comparison verdict:

- `question 1`: yes, but weaker than evidence / deficit representation
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:248-252`
  and `cortex/stop_runtime.py:674-675`.

Why it still matters:

- these are real mathematical seams, not wording issues;
- they remain where policy accretion could quietly re-enter.

Why it does not win now:

- the kernel still benefits more from clarifying deficit representation than
  from tuning downstream heuristics;
- from this boundary, a move here would still need calibration evidence or a
  stronger bounded deletion candidate than the repo currently offers;
- on the current repo state, heuristic rationalization remains less central to
  whole-kernel elegance than making `D_t` read more canonically.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `evidence / deficit representation`

Reason:

- after `C-S-21`, the clearest remaining whole-kernel pressure shifts from the
  stop object back to the explicit deficit object;
- this family now most directly advances Cortex toward explicit `D_t` under the
  explicit kernel-truth vs host-envelope-truth rule;
- it keeps the humane-executive / hard-enforcement product mission central by
  sharpening truthful unmet-obligation representation rather than consuming a
  weaker stop-object cleanup.

The losing families are not rejected permanently.

- `state / object-model structure` remains open and may return once the next
  bounded evidence seam is clarified further;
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
- names one exact primitive or duplicated derivation that should disappear if
  the slice is real;
- preserves the hard boundary law and bounded action set;
- keeps outward compatibility only where it is still product-necessary.

The strongest initial target surfaces for that note are:

- `cortex/requirements.py:217-250`
- `cortex/stop_signals.py:219-291`
- `cortex/stop_runtime.py:125-263`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the
`evidence / deficit representation` family, because that family now best
answers all three controlling questions from the clean `C-S-21` boundary:

- strongest yes on whole-kernel elegance
- strongest yes on movement toward the intended mathematical object
- yes on keeping Cortex's humane-executive / hard-enforcement product mission
  central
