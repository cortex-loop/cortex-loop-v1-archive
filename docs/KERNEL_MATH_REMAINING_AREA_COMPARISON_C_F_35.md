# Kernel Math Remaining-Area Comparison C-F-35

Date: 2026-03-10

## 1. Purpose

This note reopens Phase C candidate comparison from the clean slice boundary
after `C-B-10`.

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
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:238-245`,
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`);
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

- `observed`: after `C-B-10`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the challenge side of `D_t` is cleaner again, because
  `_challenge_gap_entries(...)` now reads the report-present path only from
  canonical typed `challenge_report.gap_entries` in
  `cortex/stop_signals.py:218-227`.
- `observed`: the internal stop object still carries a broad mixed bundle in
  `cortex/stop_runtime.py:49-60`.
- `observed`: many outward stop/control and metadata fields are already derived
  explicitly at the boundary in `cortex/stop_runtime.py:365-430` and
  `cortex/stop_runtime.py:447-526`.
- `observed`: the strongest surviving evidence-family seams are now:
  - the truth-claims invalid-shape fallback in
    `cortex/stop_signals.py:242-252`;
  - outward truth/requirement compatibility still string-encoding
    `gap_entries` in `cortex/requirements.py:217-250`;
  - `objective_gap_signature` still being assembled from several evidence
    objects in `cortex/stop_runtime.py:120-232`.
- `observed`: the strongest surviving state/object seams are now:
  - `StopPathOutcome` still mixing report/evaluation transport with narrower
    kernel state in `cortex/stop_runtime.py:49-60`;
  - boundary response payloads still reading many outward compatibility fields
    from that mixed bundle in `cortex/stop_runtime.py:365-430` and
    `cortex/stop_runtime.py:447-526`;
  - `challenge_diagnostics` now surviving primarily as the no-report humane
    fallback in `cortex/stop_runtime.py:366-369` and
    `cortex/stop_runtime.py:471-474`.
- `observed`: the main heuristics remain hand-set in
  `cortex/retry.py:15-21`, `cortex/graveyard.py:121-133`, and the fixed loop
  threshold in `cortex/stop_runtime.py:774-775`.

## 4. Remaining Candidate Families

### 4.1 State / object-model structure

Live pressure:

- `StopPathOutcome` still transports evidence surfaces and narrower kernel
  state together in `cortex/stop_runtime.py:49-60`;
- many outward stop/control and metadata fields are already derived at the
  boundary in `cortex/stop_runtime.py:365-430` and
  `cortex/stop_runtime.py:447-526`;
- the remaining broadness is now more central than any one surviving
  report-present deficit micro-fallback.

Why it matters now:

- this family still most directly pressures explicit stop-time state toward
  `X_t = (B_t, D_t, M_t)`;
- after the latest challenge-deficit cleanup, whole-kernel elegance is more
  constrained by the mixed stop object than by the next evidence edge case;
- this is now the strongest bounded route to making the kernel-owned object
  smaller without drifting into heuristic tuning.

Why it wins now:

- `C-B-10` removed the strongest nearby duplicated report-present evidence seam
  from the challenge side of `D_t`;
- the nearest surviving evidence seams are now either narrower defensive
  fallbacks or outward compatibility residue, not as strong a bounded
  whole-kernel gain from this boundary;
- from this clean boundary, this family best answers the formalism's pressure
  to remove broad mixed outcome transport that is not part of `B_t`, `D_t`, or
  `M_t` (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Comparison verdict:

- `question 1`: strongest yes
- `question 2`: strongest yes
- `question 3`: yes

### 4.2 Evidence / deficit representation

Live pressure:

- the truth-claims invalid-shape fallback still survives in
  `cortex/stop_signals.py:242-252`;
- outward truth/requirement compatibility still string-encodes `gap_entries`
  in `cortex/requirements.py:217-250`;
- `objective_gap_signature` still assembles deficits from several evidence
  objects in `cortex/stop_runtime.py:120-232`.

Why it still matters:

- this family still pressures explicit `D_t`;
- remaining representation seams are still real and should return later if
  they again become the strongest bounded gain.

Why it does not win now:

- the strongest nearby evidence seam just landed in `C-B-10`;
- the surviving exact seams are now either narrower fallback logic or outward
  compatibility residue rather than the clearest next whole-kernel gain;
- from this boundary, another evidence micro-slice would read more like the
  next available cleanup than the best bounded move toward a smaller formal
  core.

Comparison verdict:

- `question 1`: yes, but weaker than state / object-model structure
- `question 2`: partial yes
- `question 3`: yes

### 4.3 Heuristic / policy rationalization

Live pressure:

- graveyard weighting remains hand-set in `cortex/graveyard.py:121-133`;
- retry ceilings remain hand-set in `cortex/retry.py:15-21`;
- loop detection still uses a fixed threshold in `cortex/stop_runtime.py:774-775`.

Why it still matters:

- these remain real mathematics seams, not wording issues;
- this family still matters if the kernel object becomes small enough that
  policy becomes the clearest remaining source of inelegance.

Why it does not win now:

- the kernel still benefits more from shrinking the mixed stop object than
  from tuning or justifying downstream heuristics;
- from this boundary, a move here would still need stronger calibration
  evidence or a clearer bounded deletion candidate than the repo currently
  offers.

Comparison verdict:

- `question 1`: partial yes
- `question 2`: partial yes
- `question 3`: yes, but less directly

## 5. Family-Level Decision

The winning remaining area is:

- `state / object-model structure`

Reason:

- after `C-B-10`, the clearest remaining whole-kernel pressure is the still
  broad stop-time object rather than the next evidence micro-fallback;
- this family now most directly advances Cortex toward explicit `B_t`, `D_t`,
  and `M_t` under the explicit kernel-truth vs host-envelope-truth rule;
- it keeps the humane-executive / hard-enforcement product mission central by
  tightening the kernel-owned object instead of spending the next slice on
  weaker local residue.

The losing families are not rejected permanently.

- `evidence / deficit representation` remains open and may return once the
  next bounded stop-object seam is clarified further;
- `heuristic / policy rationalization` remains open but is not the best next
  move from this clean boundary.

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

## 7. Required Next Artifact

The next artifact should be a bounded state/object decision note that:

- compares at least two exact candidates inside the surviving family;
- names one exact primitive or overlapping projection that should disappear if
  the slice is real;
- preserves the hard boundary law and bounded action set;
- keeps humane explanatory output where it still carries real product meaning.

The strongest initial target surfaces for that note are:

- `cortex/stop_runtime.py:49-60`
- `cortex/stop_runtime.py:365-430`
- `cortex/stop_runtime.py:447-526`
- `cortex/core.py:425-457`

## 8. Bottom Line

The next honest Phase C move is not immediate implementation.

It is one more bounded decision artifact inside the
`state / object-model structure` family, because that family now best answers
all three controlling questions from the clean `C-B-10` boundary:

- strongest yes on whole-kernel elegance
- strongest yes on movement toward the intended mathematical object
- yes on keeping Cortex's humane-executive / hard-enforcement product mission
  central
