# Kernel Math Campaign Rebaseline

Date: 2026-03-10

## 1. Purpose

This document is the campaign-level rebaseline for the active Phase C manual
branch.

It exists to answer one question:

- Do the completed kernel-math slices on this branch add up to the best small
  solution so far for one Cortex product, or are they starting to drift into
  local cleanup momentum?

This is not:

- a substitute for slice-local audit records;
- a substitute for the active cycle plan;
- a license to keep implementing by momentum;
- a claim that Phase C is complete.

Historical status note (2026-03-11):

- this rebaseline captured the branch before the late `C-S-42` through `C-S-44`
  embodiment work and before the landed closure audit in
  `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md`;
- the open-Phase-C judgments below are historical to that pre-closure boundary;
- `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` remains the honest immediate
  post-closure disposition under the old threshold;
- current governing kernel-program status now lives in
  `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`.

## 2. Repo / Workflow State

- `observed`: review branch is `codex/kernel-math-method-hardening`.
- `observed`: the tree was clean when this rebaseline was started.
- `observed`: this is an explicit non-session manual branch, not canonical
  `main`; that workflow is allowed by `AGENTS.md:73-88`.
- `observed`: `HEAD` at review start was `addb06ed455406e5d6da256dd28c01b763a894ad`.
- `observed`: local `main` and `origin/main` still diverge:
  - local `main`: `4d0efb0ea143031a042dee9e90aadf38c3d0132d`
  - `origin/main`: `ce040685e9aee75951d833332e443153e892130b`
- `observed`: branch diff against canonical `origin/main` is now a substantial
  Phase C stack, not a one-slice patchset:
  `36 files changed, 3660 insertions(+), 215 deletions(-)`.

## 3. Authority Surfaces Used

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

No required authority surface was missing for this review.

## 4. Campaign Thesis

The active plan says `a2` is not ready merely because release posture is clean.
Release remains parked until the kernel reaches a solid-foundation threshold:
the main mathematical and structural weaknesses must be fixed, bounded, or
explicitly rejected with evidence (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:151-159`,
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:191-194`,
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:669-684`).

The method also says the process fails if the campaign hand-waves away the
remaining hardening inventory because one good slice landed
(`docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md:567-581`).

So the right campaign-level question is not:

- "Did we land several nice slices?"

It is:

- "Did those slices make the kernel more coherent as one humane product, and
  what remains too structurally heavy or mathematically weak to claim an
  elegant hardened core?"

## 5. What The Current Kernel Is Now

### 5.1 Hard boundary core

- `observed`: the hard verdict law still lives in
  `cortex/stop_policy.py:15-87`.
- `observed`: the bounded action set still lives in
  `cortex/stop_policy.py:114-126`.
- `observed`: Candidate A is still the main controller-honesty seam:
  `cortex/stop_signals.py:111-192` now classifies unresolved-gap change as
  `identical`, `reduced`, `expanded`, `substituted`, `stagnant`, or
  `terminal_identical_gap`, and `cortex/stop_runtime.py:320-347` consumes that
  relation directly.

### 5.2 Unresolved-obligation transport

- `observed`: unresolved obligations now travel through one canonical codec in
  `cortex/objective_gap_entries.py:6-64`.
- `observed`: producer seams now use that codec in
  `cortex/challenges.py:110-159`,
  `cortex/requirements.py:38-45`, and
  `cortex/stop_signals.py:223-284`.
- `observed`: repair-target parsing now uses the same codec in
  `cortex/stop_runtime.py:543-780`.

### 5.3 Humane-support heuristics

- `observed`: executive recency decay is now mathematically honest to its own
  config name in `cortex/executive.py:68-76`.
- `observed`: graveyard token overlap is now named honestly in
  `cortex/graveyard.py:40-63` and `cortex/graveyard.py:206-225`.
- `observed`: retry no-file-delta suppression is now named honestly in
  `cortex/retry.py:96-118`.

### 5.4 Internal stop-object transport

- `observed`: `StopPathOutcome` is now leaner than the pre-Phase C version.
  Redundant internal `proceed`, `enforcement_pass`, `loop_detected`, and
  `terminate_session` are no longer stored fields in
  `cortex/stop_runtime.py:48-75`; they are now derived outward compatibility
  fields in `cortex/stop_runtime.py:413-540`.
- `observed`: retry state is also leaner than before. `FailureVerdict` now only
  carries `reason` and `hard_stop` in `cortex/retry.py:28-31`.

## 6. What The Completed Slices Actually Achieved Together

The current branch has not just accumulated random cleanups. It has done three
coherent kinds of work.

### 6.1 It removed literal dishonesty from live mathematical names

Examples:

- `halflife_sessions` now means actual half-life decay in
  `cortex/executive.py:68-76`.
- graveyard token overlap is no longer called semantic similarity in
  `cortex/graveyard.py:40-63`.
- the retry branch no longer says generic `no_delta` when it only knows absence
  of objective file delta in `cortex/retry.py:96-118`.
- the terminal unchanged-gap label no longer overclaims goal misalignment in
  `cortex/stop_signals.py:157-165`.

`inferred`: this is high-value because Cortex’s math quality is as much about
honest control language as about formulas. Overclaiming primitives are bad
math, even when they are locally convenient.

### 6.2 It reduced duplicated internal state transport

Examples:

- internal `StopVerdict.proceed` is gone;
- internal `StopPathOutcome.proceed` is gone;
- internal `StopPathOutcome.enforcement_pass` is gone;
- internal `StopPathOutcome.loop_detected` is gone;
- internal `FailureVerdict.retryable` is gone.

Those removals are reflected in:

- `cortex/stop_runtime.py:48-75`
- `cortex/retry.py:28-31`

`inferred`: this is the strongest structural signal on the branch. The campaign
is not only renaming things; it is actually deleting redundant primitives.

### 6.3 It made the stop-path seam more canonical

Examples:

- Candidate A made unresolved-gap change classification honest and live in
  `cortex/stop_signals.py:111-192`.
- the objective-gap codec made obligation transport and repair-target parsing a
  single kernel seam in `cortex/objective_gap_entries.py:6-64`.

`inferred`: these two changes work together. Candidate A made the controller’s
comparison seam more honest; the codec made the transported evidence feeding
that seam more canonical.

## 7. Where The Pieces Interconnect As One Product

The big-picture product now looks like this:

1. Challenge, requirement, truth, and invariant surfaces produce unresolved
   obligations and diagnostics.
2. Those unresolved obligations now move through a single canonical entry codec.
3. The stop controller compares unresolved-gap signatures through a richer,
   still-bounded relation.
4. The runtime produces one internal outcome bundle and then derives outward
   compatibility fields only where external contracts still need them.
5. Humane support layers such as retry, graveyard, and executive memory are
   being made mathematically honest without being allowed to rewrite the stop
   boundary.

That interconnection is visible across:

- `cortex/challenges.py:110-159`
- `cortex/requirements.py:38-45`
- `cortex/objective_gap_entries.py:6-64`
- `cortex/stop_signals.py:111-284`
- `cortex/stop_runtime.py:320-516`
- `cortex/retry.py:46-143`
- `cortex/graveyard.py:90-149`
- `cortex/executive.py:68-159`

`inferred`: this still reads as one Cortex product. The runtime/support layers
have not become separate philosophies. The hard stop path remains canonical, and
the recent slices mostly serve that core rather than competing with it.

## 8. Campaign-Level Judgment: Strong, But Not Yet Elegant Enough

### 8.1 What is now strong

- `observed`: the campaign has removed multiple real dishonest or redundant live
  primitives.
- `observed`: the slices are auditable and connected through one active method
  and one ledger rather than chat memory.
- `observed`: the hard stop boundary, bounded action set, and truthful-stuck
  behavior are still intact.
- `inferred`: a mathematically serious reviewer should now see a disciplined
  hardening campaign rather than ad hoc cleanup.

### 8.2 What is still not elegant

- `observed`: `StopPathOutcome` is still a broad mixed bundle in
  `cortex/stop_runtime.py:48-75`, even after internal primitive removal.
- `observed`: outward compatibility derivation is now cleaner, but also more
  concentrated in one place in `cortex/stop_runtime.py:413-516`.
- `observed`: unresolved obligations are no longer uniformly string-encoded.
  Internal truth-claim deficit transport is now typed in
  `cortex/requirements.py:28-33`, `cortex/requirements.py:98-243`, and
  `cortex/stop_signals.py:272-282`, but outward requirement/truth report
  compatibility still uses encoded entries via
  `cortex/objective_gap_entries.py:6-64` and `cortex/requirements.py:234-243`.
- `observed`: graveyard weights, retry ceilings, and loop threshold remain
  transparent but hand-set in
  `cortex/graveyard.py:121-133`,
  `cortex/retry.py:15-21`,
  and `cortex/stop_runtime.py:266`.
- `observed`: the kernel note still correctly describes the current core as a
  deterministic bounded controller with heuristic escalation rather than a
  compressed elegant formal core (`docs/KERNEL_MATH_NOTE.md:286-321`).

`inferred`: a math professor should be more impressed than before by the
honesty and audit discipline, but not yet by the elegance of the core object
model. The branch is moving toward elegance; it is not there yet.

## 9. Are The Recent Slices Still The Best Small Solutions?

Campaign-level answer: **mostly yes, with a caution**.

### 9.1 Why yes

- Each recent slice removed a real primitive or a real overclaiming live term.
- The slices stayed inside one seam and preserved the hard stop boundary.
- The slices interlock rather than contradict one another.

### 9.2 The caution

The campaign is now close to the line where another round of tiny local
primitive removals could become "next available cleanup" rather than "best
small solution."

Why:

- evidence transport is now canonicalized enough that the next move may need to
  revisit the representation itself rather than continue renaming local entry
  families;
- internal stop/runtime transport is leaner enough that the next meaningful
  gain may require a bounded object-model decision rather than another single
  derived compatibility field removal;
- heuristic naming honesty has been improved enough that the next heuristic move
  may need to justify itself against broader policy rationalization, not just
  another local term.

`inferred`: this is the main campaign-level conclusion. The branch has not
drifted. But it is now approaching a point where quality requires another
comparative re-elimination before the next implementation slice.

## 10. Remaining Open Areas After This Rebaseline

The plan and note still leave three major hardening areas open, and this
rebaseline agrees with that inventory.

### 10.1 Evidence / deficit representation

- `observed`: objective-gap entries are now canonicalized, and challenge,
  requirement, and truth surfaces carry typed internal entries, but outward
  requirement/truth compatibility still uses encoded strings in
  `cortex/objective_gap_entries.py:6-64` and `cortex/requirements.py:234-243`.
- `observed`: challenge, requirement, and truth surfaces still remain only
  partially unified in `cortex/challenges.py:110-159`,
  `cortex/requirements.py:35-94`,
  and `cortex/stop_signals.py:225-291`.
- `inferred`: this area is improved, but still genuinely open.

### 10.2 State / object-model structure

- `observed`: internal redundancies have been removed from `StopPathOutcome`,
  but the object is still broad in `cortex/stop_runtime.py:48-75`.
- `observed`: derived outward compatibility fields are now explicit in
  `cortex/stop_runtime.py:413-516`.
- `inferred`: this area is materially better, but still the main structural
  elegance gap.

### 10.3 Heuristic / policy rationalization

- `observed`: heuristic names are more honest, but the main heuristics are still
  hand-set:
  - graveyard weights in `cortex/graveyard.py:121-133`
  - retry ceilings in `cortex/retry.py:15-21`
  - loop threshold in `cortex/stop_runtime.py:266`
- `inferred`: this area is still open as genuine mathematics work, not merely
  naming cleanup.

## 11. Current Big-Picture Verdict

`observed`: the branch work so far is coherent as one product.

`inferred`: the campaign has produced real mathematical honesty gains and real
primitive reductions. It is not generic cleanup.

`inferred`: however, the branch is **not yet** at the point where the kernel can
honestly be described as elegant in the strong mathematical sense. The main
reason is not lingering label dishonesty anymore. It is that the remaining
state/object and evidence/representation seams are still broader than the core
deserves.

So the truthful verdict is:

- the current work is strong;
- the current work is still inside Cortex;
- the current work is improving one product;
- the campaign is not yet finished;
- the next move should come from a fresh campaign-level candidate selection, not
  from implementation momentum.

## 12. Next-Move Guidance

The next move should **not** be "keep implementing whatever small primitive is
left."

The next move should be:

1. take this rebaseline as the campaign-level state;
2. reopen candidate comparison at the remaining-area level;
3. decide whether the next justified move is:
   - one more truly small slice, or
   - a broader but still bounded structural candidate that now wins honestly.

The strongest open question after this rebaseline is:

- Has the branch now removed enough local redundancy that the next best move is
  a bounded state/object-model compression slice rather than another micro-slice?

That should be answered in writing before the next implementation prompt turns
into code.

## 13. Closure Condition For This Rebaseline

This rebaseline is complete when later reviewers can answer, from repo docs
alone:

- what the branch has actually accomplished;
- why the slices still compose into one Cortex product;
- what remains genuinely open;
- and why the next move must be re-decided instead of assumed.
