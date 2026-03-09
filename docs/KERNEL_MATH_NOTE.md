# Kernel Math Note

Date: 2026-03-09

Status note:

- This note captures the first-principles reconstruction and candidate survey
  that drove Candidate A.
- Candidate A has since landed on `main` and replaced the old binary
  objective-gap change seam with a richer live relation in
  `cortex/stop_signals.py:110-192`.
- Use `docs/KERNEL_MATH_HARDENING_LEDGER.md` for current slice/campaign status,
  not this note.
- Use this note as the formal baseline and candidate-comparison artifact, not as
  a line-accurate post-Candidate-A description of every current kernel seam.

## 1. Why This Note Exists

Phase C exists because the active cycle is not only a release cycle. It is also
the point where Cortex is supposed to make the kernel math "coherent and
reviewable" before external critique, without inflating it into prestige
machinery or a hidden rewrite
(`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:3-10`,
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:147-153`,
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:417-423`).

Release execution is paused behind this work intentionally, not because the
release gate is confused. Phase B already narrowed the remaining publish blocker
to version/tag/changelog reconciliation; Phase C exists to make the kernel
formalism criticizable before code changes, and it only blocks release if it
discovers a real public-truth contradiction or materially misleading kernel
claim (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:172-180`,
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:537-557`).

This note is trying to answer one question:

- What is the smallest, strongest mathematical structure that can carry
  Cortex's humane completion-boundary mission without losing truth?

This note is not trying to:

- rewrite the kernel;
- replace the current control law now;
- collapse all complexity immediately;
- invent scalar completion scores, reward logic, or prestige math;
- reopen runtime or release work, including the parked release blocker.

Reading discipline:

- `Clarification of current mathematics`: what the kernel already is in code.
- `Candidate stronger mathematics`: what could honestly be better later.
- `Implementation-worthiness`: what would justify code changes later.

If those three layers blur together, the note stops being useful.

## 2. First-Principles Problem Statement

Any humane completion-boundary controller has to judge one claim:

- "The work is complete enough that the session may stop truthfully."

From first principles, that claim is acceptable only if:

- the completion claim is machine-readable enough to audit;
- the remaining required obligations are either actually satisfied or truthfully
  declared unresolved;
- the evidence offered for satisfaction is sufficient and checkable enough for
  the boundary to trust it;
- any remaining failure is surfaced as real gap, not hidden by fluent summary.

In current Cortex, those principles are not just philosophy. They are already
implemented as structured stop evidence plus challenge, requirement, truth, and
invariant gates in `cortex/stop_contract.py:37-99`,
`cortex/stop_policy.py:16-88`, and `cortex/stop_runtime.py:141-346`.

From first principles, a completion claim is rejectable if:

- there is no machine-readable stop evidence;
- required obligations remain unresolved;
- evidence is missing, unverified, or contradicted by repo or session witness;
- invariants fail;
- the system can tell that local activity is not reducing the real unresolved
  gap.

Those rejection modes appear concretely in
`cortex/stop_contract.py:67-99`, `cortex/challenges.py:85-136`,
`cortex/requirements.py:28-82`, `cortex/requirements.py:85-213`,
`cortex/invariants.py:71-120`, and `cortex/stop_signals.py:117-154`.

From first principles, humane support means:

- making the finish line legible before failure;
- making acceptable evidence shape legible before failure;
- giving bounded repair or reorientation after failure;
- allowing truthful stuck as a respected terminal outcome.

Current code already reflects that intent in the session-start completion preview
and evidence expectation in `cortex/core.py:193-201` and
`cortex/core.py:469-565`, plus the truthful-stuck branch in
`cortex/stop_policy.py:60-68`.

From first principles, control becomes supervisory or fake when it:

- rewards more activity rather than more truth;
- adds checklist ritual detached from actual unresolved obligations;
- turns support into planner control;
- softens hard truth constraints in exchange for smoother-looking progress.

The active cycle law already rejects those directions explicitly in
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:89-109`,
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:147-153`, and
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:559-568`.

Hard constraints that must stay hard:

- machine-readable stop evidence;
- truthful obligation accounting;
- evidence-backed pass claims;
- truthful stuck when real gaps remain;
- bounded control outputs rather than open-ended optimization.

## 3. Irreducible Requirements Of The Kernel

The irreducible requirements of a Cortex-like kernel are:

1. Decide whether a completion claim is valid.
   Grounding: `compute_stop_outcome(...)` produces the terminal session verdict
   from hard gate inputs in `cortex/stop_policy.py:16-88`.

2. Represent whether evidence is sufficient for each obligation surface.
   Grounding: challenge, requirement, truth, and invariant surfaces each produce
   explicit reports and diagnostics in `cortex/challenges.py:25-50`,
   `cortex/requirements.py:12-25`, and `cortex/invariants.py:35-52`.

3. Track unresolved obligations across attempts.
   Grounding: the stop path builds and persists an objective-gap signature plus
   unchanged-attempt count in `cortex/stop_runtime.py:269-330` and
   `cortex/stop_runtime.py:419-466`.

4. Produce bounded correction or escalation.
   Grounding: the controller resolves to `repair`, `reorient`, `halt`, or `None`
   in `cortex/stop_policy.py:115-127`.

5. Preserve truthful stuck as a terminal outcome.
   Grounding: `stuck_declared` converts a non-complete failure verdict into
   `session_status="stuck"` in `cortex/stop_policy.py:60-68`.

6. Persist enough state to recognize repeated failed closure attempts.
   Grounding: prior `stop_attempt_signature` and `objective_gap_signature` are
   reloaded from session metadata in `cortex/stop_runtime.py:263-267` and
   `cortex/stop_runtime.py:310-321`.

These are irreducible because without them the system stops being a
completion-boundary controller.

The following are not clearly irreducible. They are current implementation
choices:

- remaining string-encoded gap-entry compatibility at outward requirement/truth
  report boundaries, such as `REQ-1:missing` or
  `modified_files:src/app.py:unverified`, in `cortex/requirements.py:235-245`
  and `cortex/stop_signals.py:274-291`;
- exact signature equality as the only change relation in
  `cortex/stop_signals.py:110-114`;
- the omnibus `StopPathOutcome` object in `cortex/stop_runtime.py:47-77`;
- the exact loop threshold `0.85` in `cortex/stop_runtime.py:264-268`;
- fixed graveyard weights in `cortex/graveyard.py:121-133`;
- reason-specific retry budgets in `cortex/retry.py:15-21`.

## 4. Current Kernel Formal Reconstruction

### State

The current kernel state is not one explicit object. It is a distributed state
bundle made from:

- stop contract fields in `StopContract` (`cortex/stop_contract.py:20-34`);
- report/evaluation objects for challenge, requirement, truth, and invariants
  (`cortex/challenges.py:25-50`, `cortex/requirements.py:12-25`,
  `cortex/invariants.py:35-52`);
- prior session metadata such as baseline git snapshot, prior stop signature,
  prior objective-gap signature, and unchanged-attempt count
  (`cortex/stop_runtime.py:121-127`, `cortex/stop_runtime.py:310-321`);
- control outputs and warnings in `StopPathOutcome`
  (`cortex/stop_runtime.py:47-77`).

### Inputs / Observables

Observed inputs at stop time are:

- machine-readable stop payload and fallback provenance
  (`cortex/stop_contract.py:37-99`);
- session witness data, when needed
  (`cortex/stop_runtime.py:145-158`);
- baseline and current git snapshots for modified-file truth claims
  (`cortex/stop_runtime.py:123-127`, `cortex/stop_runtime.py:208-214`);
- invariant subprocess results, when enabled
  (`cortex/invariants.py:71-120`).

### Derived Quantities

Derived quantities include:

- challenge, requirement, truth, and invariant reports
  (`cortex/stop_runtime.py:159-240`);
- `requirements_gate_gap`
  (`cortex/stop_runtime.py:253-255`);
- local stop-attempt signature
  (`cortex/stop_runtime.py:256-268`);
- objective-gap signature
  (`cortex/stop_runtime.py:269-282`);
- first-pass stop verdict
  (`cortex/stop_runtime.py:283-298`);
- second-pass stop verdict after escalation flags
  (`cortex/stop_runtime.py:331-346`);
- repair targets
  (`cortex/stop_runtime.py:357-368`, `cortex/stop_runtime.py:528-588`).

### Persisted Quantities

Persisted quantities include:

- session-start required requirement ids and git baseline
  (`cortex/core.py:124-131`, `cortex/core.py:159-164`);
- stop metadata such as `stop_attempt_signature`,
  `objective_gap_signature`, `objective_gap_unchanged_attempts`,
  `stop_stage`, and `repair_targets`
  (`cortex/stop_runtime.py:419-470`, `cortex/core.py:399-408`).

### Inferred Quantities

Inferred quantities include:

- `loop_similarity` and outward derived `loop_detected`
  (`cortex/stop_signals.py:157-166`, `cortex/stop_runtime.py:264-268`,
  `cortex/stop_runtime.py:531-539`);
- `objective_gap_state` as `observed`, `reduced`, `expanded`, `substituted`,
  `stagnant`, or `terminal_identical_gap`
  (`cortex/stop_signals.py:132-188`);
- `reconsider_required` and derived outward `terminate_session`
  (`cortex/stop_runtime.py:327-328`, `cortex/stop_runtime.py:539-540`);
- `stop_stage`
  (`cortex/stop_policy.py:115-127`).

### Outputs

The controller emits:

- a session verdict: `completed`, `stuck`, or failure class
  (`cortex/stop_policy.py:48-68`);
- control posture: `repair`, `reorient`, `halt`, or `None`
  (`cortex/stop_policy.py:115-127`);
- internal control outputs including `recommend_revert` and `stop_stage`, plus
  response-level compatibility fields such as derived
  `feedback_mode`, `terminate_session`, `enforcement_pass`, and `proceed`
  (`cortex/stop_policy.py:68-84`, `cortex/stop_runtime.py:445-540`).

### Transitions

The stop transition currently is:

1. normalize stop evidence;
2. evaluate per-surface reports;
3. build signatures;
4. compute first verdict;
5. inject `unknown_stop_failure` if failure produced no explicit gap;
6. compare current objective gap to prior objective gap;
7. derive escalation flags;
8. recompute verdict;
9. emit repair targets and persist resulting stop-state.

That exact transition is implemented in `cortex/stop_runtime.py:120-399`.

### Terminal Conditions

The current kernel has two terminal layers:

- session terminal status in `session_status`;
- control terminal posture in `stop_stage`.

That split is why a stop can be "failed_stop_contract" and still have
`stop_stage="repair"` or outward `proceed=True` in advisory mode
(`cortex/stop_policy.py:80-86`, `cortex/stop_runtime.py:517-521`,
`tests/test_stop_policy.py:36-53`).

## 5. What Mathematical Object The Kernel Currently Is

The strongest current description is:

- `a deterministic bounded controller over structured stop evidence, with
  persistent canonicalized failure signatures and heuristic escalation`

Why this is the strongest description:

- the core verdict function is deterministic and small
  (`cortex/stop_policy.py:16-88`);
- the controller has a finite action set: `repair`, `reorient`, `halt`, or no
  further control action (`cortex/stop_policy.py:115-127`);
- the transition reuses persisted stop-state and therefore is not memoryless
  (`cortex/stop_runtime.py:310-330`);
- some key transitions depend on thresholds and counters rather than on exact
  logic alone (`cortex/stop_signals.py:133-154`,
  `cortex/stop_runtime.py:264-268`).

Useful but partial analogies:

- `finite-state control system`: partly right because the control outputs are
  finite. It breaks because the state carried by reports, signatures, and
  diagnostics is not truly finite in the strict formal sense
  (`cortex/stop_runtime.py:47-77`).
- `state machine with persistence`: partly right because the controller uses
  prior signatures and counters. It breaks because the state is not compactly
  encoded as one explicit state variable.
- `canonicalized deficit-signature system`: partly right because unresolved
  deficits are normalized into comparable signatures
  (`cortex/stop_signals.py:53-114`). It breaks because the code still lacks a
  richer relation than equality versus inequality.
- `heuristic classifier with escalation`: partly right because loop detection,
  unchanged-gap escalation, graveyard matching, retry classification, and
  executive decay all depend on thresholds or weights
  (`cortex/stop_runtime.py:264-268`, `cortex/graveyard.py:121-133`,
  `cortex/retry.py:45-137`, `cortex/executive.py:67-74`). It breaks because the
  kernel is not only classifying; it is enforcing a boundary and emitting
  control outputs.

## 6. Primitive Structure Inventory

The goal here is not fake exactness. It is to count the current primitive moving
parts honestly enough to compare later candidates.

| Primitive family | Current primitives | Rough footprint | Why it matters mathematically |
| --- | --- | --- | --- |
| Stop contract fields | `challenge_coverage`, `requirement_audit`, `truth_claims`, `required_requirement_ids`, `failed_approach`, `stuck_declaration`, plus source/fallback flags (`cortex/stop_contract.py:10-17`, `cortex/stop_contract.py:20-34`) | about 6 payload surfaces plus provenance flags | This is the raw claim surface the kernel judges. |
| Report/evaluation objects | `ChallengeReport`, `RequirementAuditEvaluation`, `TruthClaimsEvaluation`, `InvariantReport` (`cortex/challenges.py:25-50`, `cortex/requirements.py:12-25`, `cortex/invariants.py:35-52`) | 4 major evidence objects | This is where evidence sufficiency is represented today. |
| Gate booleans | `challenge_ok`, `invariant_ok`, `missing_challenge_coverage`, `requirements_gate_gap`, `requirement_audit_missing`, `structured_stop_violation`, `reconsider_required`, `terminate_session`, `stuck_declared` (`cortex/stop_runtime.py:250-255`, `cortex/stop_runtime.py:327-328`, `cortex/stop_policy.py:17-30`) | about 9 control booleans | These are the primitive inputs to the small deterministic verdict law. |
| Canonical signatures | `stop_attempt_signature`, `objective_gap_signature`, plus unchanged-attempt count (`cortex/stop_runtime.py:256-268`, `cortex/stop_runtime.py:310-322`) | 2 signatures plus 1 counter | This is the memory-bearing part of the stop controller. |
| Control outputs | internal: `session_status`, `recommend_revert`, `stop_stage`; outward compatibility includes derived `feedback_mode`, `terminate_session`, `enforcement_pass`, and `proceed` (`cortex/stop_policy.py:79-84`, `cortex/stop_runtime.py:445-540`) | 3 internal policy fields plus 4 derived response fields | This is the controller's action surface plus compatibility projections that remain for runtime/hook consumers. |
| Heuristic surfaces | loop threshold `0.85`, unchanged-attempt thresholds `2/3`, graveyard weights `0.45/0.25/0.30`, retry reason limits, executive recency decay (`cortex/stop_runtime.py:264-268`, `cortex/stop_signals.py:138-154`, `cortex/graveyard.py:121-133`, `cortex/retry.py:15-21`, `cortex/executive.py:67-74`) | 5 major heuristic families | These are the hand-set seams most likely to deserve later formal pressure. |
| Special-case branches | strict message-fallback rejection, `unknown_stop_failure`, required-id source reconciliation, invariant host-policy block, delta-sensitive retry suppression when repeated failures show no objective file delta (`cortex/stop_runtime.py:128-139`, `cortex/stop_runtime.py:299-309`, `cortex/stop_contract.py:178-194`, `cortex/invariants.py:74-98`, `cortex/retry.py:96-112`) | about 5 notable local branches | These are the main accretion-risk seams. |

The current primitive distinction count is not absurd, but it is clearly larger
than a tiny formal kernel. The question for Phase C is which of these
distinctions are irreducible and which are artifacts of the current object
encoding.

## 7. Where The Current Kernel Is Strong

- `Hard truth constraints stay hard.` The controller still refuses completion on
  unresolved contract, challenge, requirement, truth, or invariant failure
  surfaces (`cortex/stop_policy.py:48-58`).
- `The deterministic policy seam is real.` The final verdict law is a small
  explicit function, not prompt theater (`cortex/stop_policy.py:16-88`).
- `Canonicalization is already doing useful work.` Objective-gap entries discard
  irrelevant prose variation (`cortex/stop_signals.py:94-107`,
  `tests/test_stop_signals.py:56-154`).
- `Truthful stuck is humane and load-bearing.` The system preserves a truthful
  terminal outcome instead of forcing endless repair (`cortex/stop_policy.py:60-68`,
  `cortex/stop_signals.py:128-131`).
- `Repair output is structured enough to audit.` The controller maps concrete gap
  taxonomy to targeted repair guidance (`cortex/stop_runtime.py:528-588`,
  `tests/test_stop_runtime.py:184-296`).
- `The kernel already distinguishes support from enforcement.` Completion preview
  and evidence expectation are session-start support surfaces, while stop gating
  remains hard (`cortex/core.py:193-201`, `cortex/core.py:469-565`,
  `cortex/core.py:358-418`).

## 8. Where The Current Kernel Is Coarse, Heuristic, Or Overclaimed

### `moved` vs `changed`

What is actually happening:

- change is exact normalized signature inequality
  (`cortex/stop_signals.py:110-114`);
- the first such case is labeled `moved`
  (`cortex/stop_signals.py:133-154`).

Why it is weak:

- the controller cannot distinguish `reduced`, `expanded`, and `substituted`;
- the label invites an improvement reading that the code does not support.

Weakness type:

- `mixed`: naming plus formalism.

### `misaligned` as inference

What is actually happening:

- after 3 unchanged failed gaps, the state becomes `misaligned`
  (`cortex/stop_signals.py:138-143`).

Why it is weak:

- the code only observes repeated unchanged unresolved deficit signatures;
- it does not directly observe goal misalignment, only failed local reduction.

Weakness type:

- `mixed`: naming plus policy inference.

### Evidence algebra inconsistency

What is actually happening:

- diagnostics share a common vocabulary, but reports and gap-entry conventions
  still differ substantially across challenge, requirement, truth, and
  invariants (`cortex/challenges.py:25-50`,
  `cortex/requirements.py:12-25`, `cortex/invariants.py:35-52`,
  `cortex/stop_contract.py:212-217`).

Why it is weak:

- some evidence distinctions are real, but the current algebra is not unified
  enough to make the controller's object model feel minimal or inevitable.

Weakness type:

- `mixed`: object-model plus formalism.

### Terminal-state awkwardness

What is actually happening:

- terminal or control meaning is split across `session_status`,
  `recommend_revert`, and `stop_stage`, with outward derived
  compatibility fields such as `feedback_mode`, `terminate_session`, and
  `proceed`
  (`cortex/stop_policy.py:79-84`, `cortex/stop_runtime.py:382-393`,
  `cortex/stop_runtime.py:445-540`).

Why it is weak:

- the same terminal situation is encoded by several overlapping fields;
- some fields are verdict-like, some are control-like, and some are UI-like.

Weakness type:

- `mixed`: object-model plus policy.

### Omnibus outcome breadth

What is actually happening:

- `StopPathOutcome` transports reports, gate flags, signatures, warnings, repair
  targets, and provenance in one object (`cortex/stop_runtime.py:47-77`).

Why it is weak:

- assessment, decision, persistence, and repair guidance are all bundled
  together;
- that makes later simplification hard to audit.

Weakness type:

- `object-model`.

### Threshold / weight heuristics

What is actually happening:

- loop detection, unchanged-attempt escalation, graveyard similarity, retry
  budgets, and executive decay all use hand-set thresholds or weights
  (`cortex/stop_runtime.py:264-268`, `cortex/stop_signals.py:138-154`,
  `cortex/graveyard.py:121-133`, `cortex/retry.py:15-21`,
  `cortex/executive.py:67-74`).

Why it is weak:

- these seams are transparent, which is good;
- but they are still heuristic and should not be overread as derived law.

Weakness type:

- `policy`.

### Edge-case accretion pressure

What is actually happening:

- several real problems are handled by adding local seams:
  strict fallback rejection, `unknown_stop_failure`, required-id source
  reconciliation, trust-profile invariant block, and no-delta retry suppression
  (`cortex/stop_runtime.py:128-139`, `cortex/stop_runtime.py:299-309`,
  `cortex/stop_contract.py:178-194`, `cortex/invariants.py:74-98`,
  `cortex/retry.py:96-112`).

Why it is weak:

- some of these branches may be irreducible;
- some may be symptom accumulation that would disappear under better kernel
  objects.

Weakness type:

- `mixed`: object-model plus policy plus local implementation choices.

## 9. Worked Examples

### Example A: unresolved deficit genuinely shrinks

Representative test seam:

- unverified modified-file truth claim:
  `tests/test_requirements.py:170-186`
- later verified modified-file truth claim:
  `tests/test_requirements.py:188-202`

What the kernel observes:

- first stop: claimed modified file is absent from observed repo delta
  (`cortex/requirements.py:149-160`);
- later stop: the same file is present in observed repo delta
  (`cortex/requirements.py:149-153`).

Current state/signatures produced:

- first stop carries `modified_files:...:unverified` in the truth-claims gap
  entries (`cortex/requirements.py:155-160`);
- later stop removes that entry; if no other gap remains, the objective-gap
  signature can become empty (`cortex/stop_signals.py:254-268`,
  `cortex/stop_signals.py:130-131`).

What the current controller does:

- it treats the gap as changed, and then possibly as cleared if nothing else
  remains (`cortex/stop_signals.py:110-114`, `cortex/stop_policy.py:48-58`).

What is mathematically adequate:

- it does recognize resolution.

What is too coarse:

- it has no explicit representation for `reduced`; it only knows
  `different` or `empty`.

### Example B: same deficit repeats

Representative test seam:

- `tests/test_stop_signals.py:164-203`

What the kernel observes:

- unchanged normalized gap signature across repeated failed stops.

Current state/signatures produced:

- identical requirement gap signature on each stop.

What the current controller does:

- `moved` on first observation;
- `stagnant` on second unchanged failed stop;
- `misaligned` on third unchanged failed stop
  (`cortex/stop_signals.py:133-154`).

What is mathematically adequate:

- there is real bounded hysteresis instead of endless retry.

What is too coarse:

- the escalation depends only on unchanged signature repetition, not on a richer
  relation between local activity and unresolved deficit.

### Example C: deficit changes but does not obviously improve

Representative test seam:

- `tests/test_stop_signals.py:157-161`

What the kernel observes:

- requirement gap changes from `TEST:missing` to `TEST:unverified`.

Current state/signatures produced:

- two different normalized gap signatures.

What the current controller does:

- resets the unchanged-attempt counter and labels the new situation `moved`
  (`cortex/stop_signals.py:133-154`).

What is mathematically adequate:

- it notices that the problem is not literally identical.

What is too coarse:

- it cannot tell whether this is real progress, substitution, or worsening.

### Example D: truthful stuck

Representative test seam:

- `tests/test_stop_policy.py:140-160`

What the kernel observes:

- a real remaining gap plus a valid `stuck_declaration`
  (`cortex/stop_contract.py:151-175`).

Current state/signatures produced:

- unresolved gap may still exist in signature space;
- objective-gap escalation state is suppressed for stuck
  (`cortex/stop_signals.py:128-131`).

What the current controller does:

- emits `session_status="stuck"`, `feedback_mode="stuck"`, and `stop_stage=None`
  (`cortex/stop_policy.py:60-68`).

What is mathematically adequate:

- it protects truthful inability from being treated as bluffing.

What is too coarse:

- the controller currently conflates "gap still exists" and
  "escalation should continue" only negatively, by clearing escalation state once
  stuck is declared.

## 10. Candidate Stronger Formalisms

These are candidate stronger directions, not implementation commitments.

### Candidate 1: Canonical deficit algebra

Current weakness addressed:

- coarse string-based objective-gap encoding and the `changed != improved`
  problem (`cortex/stop_signals.py:53-114`).

Primitive distinctions it could remove or compress:

- some remaining stringly gap-entry manipulation across
  `_truth_claims_gap_entries`, diagnostic fallback handling, and outward
  requirement/truth report serialization
  (`cortex/stop_signals.py:274-317`, `cortex/requirements.py:235-245`);
- some downstream parsing of gap-entry strings in repair-target generation
  (`cortex/stop_runtime.py:553-588`, `cortex/stop_runtime.py:591-640`).

What it might make derivable or unnecessary:

- some current gap-entry string conventions;
- some remaining outward reason prose as a compatibility projection rather than
  an internal logic carrier;
- potentially the local `moved` label if change relation becomes explicit.

Risk:

- could flatten real surface-specific nuance;
- could become a new wrapper over the same primitives if no actual reductions
  occur.

New complexity introduced:

- typed deficit representation plus projection rules from challenge,
  requirement, truth, and invariant reports.

Current judgment:

- `high-value`

### Candidate 2: Unified evidence algebra

Current weakness addressed:

- inconsistent report algebra across challenge, requirement, truth, and
  invariants.

Primitive distinctions it could remove or compress:

- repeated local notions of verified, unverified, uncheckable, missing, and
  diagnostic evidence shape across multiple report types.

What it might make derivable or unnecessary:

- some duplicated evidence-checking distinctions in
  `cortex/challenges.py:175-213`,
  `cortex/requirements.py:245-258`, and
  `cortex/invariants.py:253-258`.

Risk:

- different evidence predicates may be real and not safely collapsible;
- a forced unification could make the system less honest.

New complexity introduced:

- one shared evidence vocabulary plus adapters from existing report surfaces.

Current judgment:

- `plausible but uncertain`

### Candidate 3: Smaller kernel object model

Current weakness addressed:

- breadth of `StopPathOutcome` and terminal/control field sprawl
  (`cortex/stop_runtime.py:47-77`, `cortex/stop_policy.py:81-88`).

Primitive distinctions it could remove or compress:

- mixed transport of assessment, control, persisted state, and repair guidance
  in one object.

What it might make derivable or unnecessary:

- some duplicated response/metadata packing around assessment vs decision fields
  (`cortex/stop_runtime.py:402-518`).

Risk:

- if attempted too early, this becomes "same complexity in prettier clothes."

New complexity introduced:

- new object boundaries such as `StopAssessment`, `ControlDecision`,
  `RepairBrief`, and persisted stop-state.

Current judgment:

- `plausible but uncertain`

### Candidate 4: Richer change relation

Current weakness addressed:

- exact identity/non-identity is too weak a change model
  (`cortex/stop_signals.py:110-154`).

Primitive distinctions it could remove or compress:

- some overloaded reliance on `moved` as the only non-repeat classification.

What it might make derivable or unnecessary:

- some current escalation prose and maybe some manual reasoning about "local
  activity is not reducing the real gap" that is only weakly supported now.

Risk:

- it could add taxonomy without reducing primitives if it is not paired with a
  stronger deficit object.

New complexity introduced:

- a relation such as `identical`, `reduced`, `expanded`, `substituted`.

Current judgment:

- `high-value`

### Candidate 5: Policy/profile compression

Current weakness addressed:

- per-symptom booleans and local branches.

Primitive distinctions it could remove or compress:

- some local branch count, if stronger deficit and evidence abstractions exist
  first.

What it might make derivable or unnecessary:

- perhaps some policy flags or repeated branch logic later.

Risk:

- if attempted now, it likely adds another layer without reducing the real
  primitives underneath.

New complexity introduced:

- new policy or profile layer, plus migration of current branches.

Current judgment:

- `premature`

## 11. Anti-Candidates / Bad Directions

### One scalar completion score

Why it is tempting:

- it promises one clean measure of progress.

Why it is wrong for Cortex:

- the current kernel is built around hard typed gates, not a trade-off surface
  (`cortex/stop_policy.py:48-58`).

Invariant violated:

- hard truth constraints remain hard.

### Reward optimization logic

Why it is tempting:

- it promises smoother adaptive behavior.

Why it is wrong for Cortex:

- it would reward activity rather than truth and would make more intervention
  look like progress, which the cycle law rejects
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:89-109`).

Invariant violated:

- humane support, boundedness, and no planner drift.

### Black-box learned truthfulness policy

Why it is tempting:

- it promises better pattern recognition on complex stop failures.

Why it is wrong for Cortex:

- Cortex's value is auditable truth conditions grounded in explicit evidence and
  gates (`cortex/stop_contract.py:37-99`, `cortex/challenges.py:58-136`,
  `cortex/requirements.py:28-213`, `cortex/invariants.py:71-120`).

Invariant violated:

- auditability and hard truth constraints.

### Over-metricized progress models

Why it is tempting:

- they appear mathematically serious.

Why it is wrong for Cortex:

- they add numbers without necessarily reducing primitive complexity or making
  truth more honest.

Invariant violated:

- no fake scalar reward logic; no math theater.

### Abstraction layers that do not reduce primitives underneath

Why it is tempting:

- they make the code look cleaner from far away.

Why it is wrong for Cortex:

- if the same booleans, signatures, and branches still exist underneath, the
  abstraction is only another layer of narration.

Invariant violated:

- primitive reduction and anti-bloat discipline.

## 12. Comparative Reduction Table

| Candidate | Seam fixed | Primitive complexity reduced? | Truth preserved? | Humane boundedness preserved? | New complexity added? | Implementation blast radius | Auditability | Current judgment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Canonical deficit algebra | Stringly unresolved-gap representation; no explicit deficit object | `yes, if` gap-entry parsing and some local branch logic disappear | likely | yes | moderate | medium | high if typed clearly | `high-value` |
| Unified evidence algebra | Split report algebra around evidence sufficiency | `maybe` | maybe | yes | moderate to high | medium | medium if overdone, high if minimal | `plausible but uncertain` |
| Smaller kernel object model | Omnibus outcome breadth and control/result mixing | `maybe` | yes if semantics unchanged | yes | moderate | medium | medium | `plausible but uncertain` |
| Richer change relation | `changed` vs `improved` confusion | `yes, if` it replaces overloaded `moved` reasoning | likely | yes | moderate | low to medium | high | `high-value` |
| Policy/profile compression | Flag and branch sprawl | `not yet` | unclear | at risk if premature | high | high | low if it only repackages | `premature` |

## 13. Dominance / Elimination Analysis

No single candidate fully dominates all others yet.

Current elimination and dependence picture:

- `policy/profile compression` is the clearest premature candidate. It does not
  dominate anything because it depends on stronger underlying objects first.
- `smaller kernel object model` does not currently dominate `deficit algebra` or
  `richer change relation`. It looks downstream of them.
- `unified evidence algebra` does not dominate `deficit algebra`; it solves a
  different problem and may be too broad if forced.
- `richer change relation` is the smallest local candidate with high value. It
  may be partly dominated later by a good typed deficit algebra, but it also
  looks viable as a standalone conceptual improvement.
- `canonical deficit algebra` currently offers the best ratio of:
  truth preservation,
  mathematical honesty,
  primitive reduction,
  and bounded implementation risk.

Current best reading:

- the strongest pair is `canonical deficit algebra` plus `richer change
  relation`;
- `smaller kernel object model` becomes attractive only if that pair proves
  real;
- `unified evidence algebra` may help, but should be pressured as a minimal
  partial unification rather than a grand universal scheme.

## 14. Invariants That Future Implementation Must Preserve

Any later implementation must preserve:

- one-product philosophy (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:68-87`);
- truthful stop boundary (`cortex/stop_policy.py:48-58`);
- humane support, not supervision
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:97-109`,
  `cortex/core.py:469-565`);
- truthful stuck (`cortex/stop_policy.py:60-68`);
- boundedness (`cortex/stop_policy.py:115-127`);
- no planner drift (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:97-109`);
- no fake scalar reward logic (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:147-153`);
- no bridge/runtime philosophy split (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:68-87`);
- hard truth constraints remain hard (`cortex/stop_policy.py:48-58`).

## 15. Decision Criteria For Later Implementation

A candidate may become code only if:

- it reduces primitive distinctions rather than merely renaming them;
- it preserves or sharpens truth;
- it preserves humane boundedness;
- it reduces conceptual surface area;
- it does not require compensating machinery elsewhere;
- it is more mathematically honest than the current seam;
- it can be tested clearly;
- it survives external critique;
- it is not merely more elegant-looking.

That is stricter than "the abstraction looks nice." It is the minimum standard
for a real gain.

## 16. Audit Criteria For Later Implementation

If a future implementation candidate is real, the audit should show all of the
following.

### What current primitives should disappear

If the candidate is a real simplification, some current primitives should go
away rather than get wrapped:

- some remaining string-encoded gap-entry manipulation in
  `cortex/requirements.py:235-245` and `cortex/stop_signals.py:274-317`;
- some gap-entry parsing in repair-target generation
  (`cortex/stop_runtime.py:553-588`, `cortex/stop_runtime.py:591-640`);
- some overloaded reliance on `moved` for all non-identical changes
  (`cortex/stop_signals.py:133-154`);
- some assessment/decision/repair bundling in `StopPathOutcome`
  (`cortex/stop_runtime.py:47-77`), if a smaller object model is the chosen
  path.

### What invariants must still hold

- the same hard failure cases must still fail;
- truthful stuck must still be terminal and non-punitive;
- bounded control outputs must remain bounded;
- session-start humane support must remain support, not supervision.

### What tests must be added

- tests for any new deficit object or relation;
- tests proving unchanged hard-gate behavior;
- tests for truthful stuck preservation;
- tests for repeated-gap escalation under the new formalism;
- tests proving removed primitives are actually gone, not mirrored elsewhere.

### What behaviors must remain unchanged

- strict structured-stop rejection behavior;
- requirement/truth/invariant gate truth;
- ability to explain repair targets from unresolved deficits;
- persistence across repeated failed stops.

### What would count as a false simplification

- adding new wrapper objects while preserving the same booleans, strings, and
  branches underneath;
- adding a progress taxonomy without removing any old progress surrogate;
- introducing a shared evidence type while every old report structure remains
  semantically necessary and untouched.

### What would count as "same complexity in prettier clothes"

- `StopPathOutcome` renamed but not actually decomposed;
- string gap entries wrapped in classes but still parsed the same way
  downstream;
- a "deficit score" added while all current gap surfaces still drive decisions;
- a policy layer added above the existing branch set without shrinking it.

### What would count as a real gain

- fewer primitive distinctions at equal truthfulness;
- or stronger, more honest semantics at equal primitive complexity;
- plus cleaner tests that map directly onto the chosen new object.

## 17. What Remains Intentionally Open

This note does not settle:

- whether deficit algebra should be implemented before any other candidate;
- what the final typed deficit object should look like;
- whether a minimal evidence algebra is worth implementation;
- whether smaller kernel objects should follow rather than lead;
- which exact richer change relation is best;
- whether future external critique will reject the current ranking;
- any release-prep work, including the parked version/tag/changelog blocker.

## 18. External-Review Question Set

These are the sharpest current questions for an applied math reviewer:

1. Is `deterministic bounded controller over structured stop evidence with
   persistent canonicalized failure signatures and heuristic escalation` the
   strongest honest object-type description of the current kernel, or is there a
   better one that still fits `cortex/stop_policy.py:16-88` and
   `cortex/stop_runtime.py:120-399`?
2. Is the current change relation in `cortex/stop_signals.py:110-154` too weak
   to justify the label `moved`, and what is the smallest stronger relation
   worth introducing?
3. Is `misaligned` in `cortex/stop_signals.py:138-143` a defensible control
   inference, or does it overstate what unchanged signatures actually show?
4. Does the current partial diagnostic commonality across contract/challenge/
   requirement/truth/invariant surfaces justify a minimal evidence algebra, or
   are those surfaces too genuinely different?
5. Is the current split across `session_status`, `recommend_revert`,
   `stop_stage`, with outward derived compatibility fields
   such as `terminate_session` and `proceed`, mathematically acceptable, or is
   that one of the best compression seams?
6. Which current distinctions look irreducible, and which look like patch
   accumulation:
   - contract vs challenge vs requirement vs truth vs invariant deficit surfaces;
   - `moved` / `stagnant` / `misaligned`;
   - separate report objects and one omnibus stop outcome?
7. Does canonical deficit algebra actually reduce primitives here, or does it
   merely rename current gap-entry conventions?
8. Is richer change relation the smallest worthwhile next move, or is it too
   dependent on a prior deficit object to stand on its own?
9. Which candidate currently offers the best ratio of truth preservation,
   mathematical honesty, primitive reduction, and bounded implementation risk?
10. Which anti-candidate is most tempting here, and what is the cleanest
    argument that it should still be rejected?

## Bottom Line

Current clarification:

- the kernel is already a real bounded controller with persistent stop-state;
- its main mathematical weakness is not lack of formalism, but coarse change
  semantics, split evidence algebra, and overly broad objects.

Candidate theory:

- the strongest current candidates are `canonical deficit algebra` and
  `richer change relation`;
- `unified evidence algebra` and `smaller kernel object model` are plausible
  but still conditional;
- `policy/profile compression` is not ready.

Implementation-worthiness:

- no code change is justified yet from this note alone;
- the next correct move remains external critique plus later implementation
  audit, not immediate kernel redesign.
