# Kernel Math Remaining-Area Comparison C-F-33

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-S-23`.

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

- `observed`: after `C-S-23`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the internal stop object is leaner again, but `StopPathOutcome`
  still carries a mixed bundle in `cortex/stop_runtime.py:49-60`.
- `observed`: many outward stop/control and metadata fields are already derived
  explicitly at the boundary in `cortex/stop_runtime.py:372-432` and
  `cortex/stop_runtime.py:447-525`.
- `observed`: the strongest surviving evidence-family seams are now:
  - outward truth/requirement compatibility still string-encodes `gap_entries`
    in `cortex/requirements.py:217-250`;
  - challenge, requirement, and truth deficits are still only partially
    canonical across `cortex/challenges.py:139-169`,
    `cortex/stop_signals.py:218-264`, and
    `cortex/requirements.py:217-250`;
  - the runtime still assembles `objective_gap_signature` from several
    evidence objects in `cortex/stop_runtime.py:120-255`.
- `observed`: the strongest surviving state/object seams are now:
  - `StopPathOutcome` still mixes evidence transport and narrower kernel state
    in `cortex/stop_runtime.py:49-60`;
  - `challenge_diagnostics` now survives only as a no-report humane fallback in
    `cortex/stop_runtime.py:125-175` and
    `cortex/stop_runtime.py:711-717`;
  - most outward warning/control consequence transport is already derived at
    the boundary after `C-S-23`, especially in
    `cortex/stop_runtime.py:177-205` and
    `cortex/stop_runtime.py:610-681`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and the fixed loop threshold in
  `cortex/stop_runtime.py:774-775`.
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
- challenge, requirement, and truth deficits remain only partially canonical
  across `cortex/challenges.py:139-169`,
  `cortex/stop_signals.py:218-264`, and
  `cortex/requirements.py:217-250`;
- the runtime still assembles `objective_gap_signature` from several evidence
  objects in `cortex/stop_runtime.py:120-255`.

Why it matters now:

- this family most directly pressures explicit `D_t`;
- after `C-B-9`, the no-report challenge side is cleaner, but the deficit
  object is still reconstructed from heterogeneous report/evaluation surfaces
  rather than reading as one clearly canonical internal object;
- this is the remaining family most likely to remove duplicated derivation or
  encoded compatibility that still obscures the unmet-obligation object.

Why it wins now:

- after `C-S-23`, the strongest nearby state/object cleanup just landed, and
  the nearest surviving state candidates now lean toward humane fallback
  evidence or seemingly irreducible state rather than a clearly redundant
  stored projection;
- this family now offers the strongest bounded path toward making `D_t` more
  explicit without confusing host-envelope noise for kernel pressure;
- from this boundary, it best answers the formalism's pressure to remove
  reparsing, duplicated derivation, and encoded compatibility that exist only
  because the explicit deficit state is not yet the kernel's primary object
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 State / object-model structure

Live pressure:

- `StopPathOutcome` still transports evidence surfaces and narrower state in
  `cortex/stop_runtime.py:49-60`;
- many outward stop/control and metadata fields are already derived at the
  boundary in `cortex/stop_runtime.py:372-432` and
  `cortex/stop_runtime.py:447-525`;
- `challenge_diagnostics` now survives only as the no-report humane fallback in
  `cortex/stop_runtime.py:125-175` and
  `cortex/stop_runtime.py:711-717`.

Why it still matters:

- the stop-time object is not yet as compressed as the ideal formalism wants;
- this family remains the clearest route to a smaller kernel-owned object once
  the next bounded candidate is honest.

Why it does not win now:

- `C-S-23` removed the strongest nearby stored outward-consequence seam from
  this boundary;
- the nearest surviving candidates now lean toward humane fallback evidence or
  mixed-but-still-real report transport rather than a plainly redundant control
  projection;
- from this clean boundary, the family still matters, but it does not offer as
  strong an immediate bounded whole-kernel gain as clarifying `D_t`.

Comparison verdict:

- `question 1`: yes, but weaker than evidence / deficit representation
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:774-775`.

Why it still matters:

- these are real mathematical seams, not wording issues;
- they remain where policy accretion could quietly re-enter.

Why it does not win now:

- the kernel still benefits more from clarifying the unmet-obligation object
  than from tuning downstream heuristics;
- from this boundary, a move here would still need calibration evidence or a
  stronger bounded deletion candidate than the repo currently offers;
- on current code, heuristic rationalization remains less central to
  whole-kernel elegance than sharpening explicit deficit representation.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `evidence / deficit representation`

Reason:

- after `C-S-23`, the clearest remaining whole-kernel pressure is again the
  unmet-obligation object rather than the next stop-object deletion;
- this family now most directly advances Cortex toward explicit `D_t` under the
  explicit kernel-truth vs host-envelope-truth rule;
- it keeps the humane-executive / hard-enforcement product mission central by
  tightening the kernel's truthful deficit object rather than spending the next
  slice on a weaker local cleanup.

The losing families are not rejected permanently.

- `state / object-model structure` remains open and may return once the next
  bounded deficit seam is clarified further;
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

- `cortex/stop_runtime.py:120-255`
- `cortex/stop_signals.py:218-264`
- `cortex/challenges.py:139-169`
- `cortex/requirements.py:217-250`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the
`evidence / deficit representation` family, because that family now best
answers all three controlling questions from the clean `C-S-23` boundary:

- strongest yes on whole-kernel elegance
- strongest yes on movement toward the intended mathematical object
- yes on keeping Cortex's humane-executive / hard-enforcement product mission
  central
