# Kernel Math Note

Date: 2026-03-09

## Purpose

This note exists to make the current Cortex kernel mathematically legible before outside critique and before any code changes.

Phase C is trying to answer one bounded question:

- What mathematical object is the kernel now, where is it already strong, and which stronger formalisms are worth serious consideration later?

This note is not trying to:

- redesign the kernel;
- justify a rewrite during `a2`;
- invent scalar scores or prestige math;
- settle the parked release blocker around version/tag/changelog reconciliation.

## Reading Discipline

This note separates three things on purpose:

- `Clarification of current mathematics`: what the kernel already is in code.
- `Candidate stronger mathematics`: what could be better later.
- `Implementation-worthiness`: what would have to be true before any candidate deserves code changes.

If those three layers blur together, the note stops being useful.

## Current Formal Reconstruction

### Observed Inputs

The stop path consumes machine-readable Stop evidence plus session-scoped witness and baseline state:

- stop payload fields are resolved by `resolve_stop_contract(...)` into `challenge_coverage`, `requirement_audit`, `truth_claims`, `required_requirement_ids`, `failed_approach`, and `stuck_declaration` in `cortex/stop_contract.py:37-99`;
- session-scoped baseline state is loaded from prior session metadata in `cortex/stop_runtime.py:121-127`;
- session witness is loaded only when challenge, requirement, or truth verification needs it in `cortex/stop_runtime.py:145-158`;
- current repo delta is observed only when `truth_claims.modified_files` is present in `cortex/stop_runtime.py:200-214`;
- invariants are observed only if configured and allowed at Stop in `cortex/stop_runtime.py:233-240`.

### Derived Quantities

From those inputs, the kernel derives structured reports:

- `ChallengeReport` with `missing_categories`, `unverified_categories`, `uncheckable_categories`, `diagnostics`, and canonical `gap_entries` in `cortex/challenges.py:25-50` and `cortex/challenges.py:58-136`;
- `RequirementAuditEvaluation` with `report`, `details`, `gap`, `missing`, and diagnostics in `cortex/requirements.py:12-19` and `cortex/requirements.py:28-82`;
- `TruthClaimsEvaluation` with `report`, `gap`, diagnostics, and warnings in `cortex/requirements.py:21-25` and `cortex/requirements.py:85-213`;
- `InvariantReport` with per-test results plus diagnostics in `cortex/invariants.py:25-43` and `cortex/invariants.py:55-101`.

The kernel also derives two canonicalized signatures:

- a local stop-attempt signature over `challenge_shape`, `witnessed_commands`, and `file_signal` in `cortex/stop_signals.py:11-50`;
- an objective-gap signature over `contract`, `challenges`, `requirements`, `truth_claims`, and `invariants` in `cortex/stop_signals.py:53-91`.

### Persisted State

The kernel persists stop-relevant memory in session metadata rather than in a separate formal state object:

- session start stores `required_requirement_ids` and a git baseline snapshot in `cortex/core.py:124-131` and `cortex/core.py:159-164`;
- stop close stores `stop_attempt_signature`, `objective_gap_signature`, `objective_gap_unchanged_attempts`, `stop_stage`, `repair_targets`, and related fields in `cortex/stop_runtime.py:419-470`;
- the next stop rehydrates prior `stop_attempt_signature` and prior `objective_gap_signature` from session metadata in `cortex/stop_runtime.py:263-267` and `cortex/stop_runtime.py:310-321`.

So the kernel is persistent, but the persisted state is an emergent metadata bundle rather than one explicit state type.

### Inferred State

Some important stop-path quantities are not directly observed:

- `loop_similarity` is the mean Jaccard overlap of three signals in `cortex/stop_signals.py:157-166`;
- `loop_detected` is inferred from `loop_similarity >= 0.85` in `cortex/stop_runtime.py:264-268`;
- `objective_gap_state` is inferred by comparing the current normalized objective-gap signature to the previous one and counting unchanged attempts in `cortex/stop_signals.py:117-154`;
- `stop_stage` is inferred from `base_status`, `reconsider_required`, and `terminate_session` in `cortex/stop_policy.py:115-127`.

### Outputs

The stop path outputs a broad cross-layer result:

- `StopPathOutcome` contains reports, gate flags, control outputs, signatures, warnings, and repair targets in `cortex/stop_runtime.py:47-77`;
- the public Stop response includes `session_status`, gap booleans, signatures, `feedback_mode`, `terminate_session`, `stop_stage`, `repair_targets`, `recommend_revert`, and `proceed` in `cortex/stop_runtime.py:472-518`.

### Terminal Conditions

The kernel has two terminal notions:

- `session_status` can be `completed`, `stuck`, or a failure class such as `failed_stop_contract`, `failed_requirements`, `failed_challenges`, or `failed_invariants` in `cortex/stop_policy.py:48-58`;
- control posture is separately encoded by `stop_stage` as `None`, `repair`, `reorient`, or `halt` in `cortex/stop_policy.py:115-127`.

This is mathematically workable, but awkward: terminality is split across `session_status`, `proceed`, `terminate_session`, `feedback_mode`, and `stop_stage` in `cortex/stop_policy.py:60-88` and `cortex/stop_runtime.py:386-399`.

### Transition Sketch

The current stop transition is:

1. Parse and normalize Stop evidence into `StopContract` in `cortex/stop_contract.py:37-99`.
2. Build challenge, requirement, truth, and invariant reports in `cortex/stop_runtime.py:141-240`.
3. Build stop-attempt and objective-gap signatures in `cortex/stop_runtime.py:255-282`.
4. Compute a first deterministic verdict from gate booleans in `cortex/stop_runtime.py:283-298` and `cortex/stop_policy.py:16-88`.
5. If the verdict fails but the objective-gap signature is empty, inject `unknown_stop_failure` into the contract gap in `cortex/stop_runtime.py:299-309`.
6. Classify objective-gap state from prior persisted signature and unchanged-attempt count in `cortex/stop_runtime.py:310-330` and `cortex/stop_signals.py:117-154`.
7. Recompute the verdict with `reconsider_required` and `terminate_session` in `cortex/stop_runtime.py:331-346`.
8. Emit warnings and repair targets in `cortex/stop_runtime.py:347-399` and `cortex/stop_runtime.py:528-588`.
9. Persist the resulting stop-state into session metadata in `cortex/core.py:399-418` and `cortex/stop_runtime.py:419-470`.

## What Mathematical Object The Kernel Currently Is

The strongest description is:

- `a deterministic bounded controller over structured stop evidence, with persistent failure signatures and heuristic escalation thresholds`

Why this is the strongest description:

- the final verdict function is deterministic and pure given its boolean inputs in `cortex/stop_policy.py:16-88`;
- the stop path has bounded control outputs: `repair`, `reorient`, `halt`, or `None` in `cortex/stop_policy.py:115-127`;
- the transition depends on persisted prior signatures and counters in `cortex/stop_runtime.py:310-330`;
- escalation is bounded by discrete thresholds rather than open-ended search in `cortex/stop_signals.py:133-154`.

Useful but partial analogies:

- `finite-state control system`: partly true because the control outputs and escalation stages are finite. It breaks because the kernel state is not finite in the strict sense; it carries high-dimensional reports, signatures, and diagnostics in `cortex/stop_runtime.py:47-77`.
- `state machine with persistence`: partly true because prior stop signatures are persisted and reused in `cortex/stop_runtime.py:310-321`. It breaks because the transition function depends on structured evidence objects, not only a compact enumerated state.
- `partially ordered failure-signature system`: partly true because objective gaps are canonicalized into comparable signatures in `cortex/stop_signals.py:53-114`. It breaks because the code does not define an order stronger than equality versus inequality.
- `heuristic classifier with bounded escalation`: partly true because loop detection, unchanged-gap escalation, graveyard similarity, and retry budgets all use thresholds or weights in `cortex/stop_runtime.py:264-268`, `cortex/stop_signals.py:138-154`, `cortex/graveyard.py:121-133`, and `cortex/retry.py:15-21`. It breaks because the kernel is not only classifying; it is also producing control decisions and persisted state.

## Where The Current Math Is Strong

- `Hard truth constraints stay hard.` Structured stop evidence, requirement gaps, challenge gaps, truth-claim mismatches, and invariant failures remain actual gates in `cortex/stop_policy.py:48-58`, not advisory flavor text.
- `The final policy seam is small.` `compute_stop_outcome(...)` is a narrow deterministic map from gate booleans and escalation flags to verdict and stop stage in `cortex/stop_policy.py:16-88`.
- `Canonicalization reduces prose sensitivity.` Objective-gap entries are normalized into canonical string sets in `cortex/stop_signals.py:94-107`, and tests confirm that different prose can yield the same canonical gap signature in `tests/test_stop_signals.py:56-154`.
- `Truthful stuck is a real terminal outcome, not a failure euphemism.` If a gap remains real and the agent declares stuck truthfully, the verdict becomes `stuck` with `stop_stage=None` in `cortex/stop_policy.py:60-68`; the objective-gap state is also cleared in `cortex/stop_signals.py:126-131`.
- `Repair targets are structured by gap taxonomy.` The current controller turns unresolved gap entries into targeted repair guidance rather than only status codes in `cortex/stop_runtime.py:528-588` and `tests/test_stop_runtime.py:184-296`.

## Where The Current Math Is Weak, Heuristic, Or Overclaimed

### `moved` currently means `changed`, not `improved`

`objective_gap_materially_changed(...)` is exact normalized-signature inequality in `cortex/stop_signals.py:110-114`. `classify_objective_gap_state(...)` then labels the first such event `moved` in `cortex/stop_signals.py:133-154`.

Mathematically, that is too coarse. A gap can change because it shrank, because it widened, or because it was substituted with a different unresolved deficit. The kernel currently treats all of those as the same kind of movement.

### `misaligned` is an inference layered onto unchanged signatures

`misaligned` is produced after `attempts >= 3` on an unchanged objective-gap signature in `cortex/stop_signals.py:138-143`. That is a useful control heuristic, but it is not directly observed. The name sounds stronger than the evidence actually is.

### Evidence algebra is only partly unified

There is a common diagnostic shape with `evidence_found`, `evidence_expected`, `gap_description`, `gap_characterization`, and `distance_signal` in `cortex/requirements.py:229-242`, `cortex/challenges.py:138-160`, `cortex/invariants.py:241-247`, and `cortex/stop_contract.py:212-217`.

But the surrounding report algebra is inconsistent:

- challenge evidence is category coverage with `gap_entries` and verification status in `cortex/challenges.py:25-50` and `cortex/challenges.py:85-136`;
- requirement evidence is an item audit with `pass` and `fail` rows in `cortex/requirements.py:261-383`;
- truth evidence is claim-specific verification over file deltas and witnessed commands in `cortex/requirements.py:85-213`;
- invariant evidence is per-test execution status in `cortex/invariants.py:25-43` and `cortex/invariants.py:241-247`.

So there is a partial diagnostic algebra, but not one coherent evidence algebra.

### Terminal-state encoding is awkward

The kernel uses multiple overlapping fields to describe terminal/control posture:

- `session_status`
- `proceed`
- `recommend_revert`
- `feedback_mode`
- `terminate_session`
- `stop_stage`

Those are all emitted together in `cortex/stop_policy.py:81-88` and `cortex/stop_runtime.py:482-518`. The awkwardness is real in advisory mode: a structured-stop violation can yield `session_status="failed_stop_contract"` but also `proceed=True` and `stop_stage="repair"` in `tests/test_stop_policy.py:28-47`.

### `StopPathOutcome` is broad

`StopPathOutcome` in `cortex/stop_runtime.py:47-77` carries report objects, policy outputs, signatures, warnings, repair targets, and provenance fields. It works, but it mixes at least four conceptual objects:

- assessed evidence state;
- control decision;
- persisted stop-state;
- user-facing repair guidance.

### Thresholds and weights are heuristic

- loop detection uses a hard `0.85` threshold in `cortex/stop_runtime.py:264-268`;
- graveyard similarity uses `0.45`, `0.25`, and `0.30` weights in `cortex/graveyard.py:121-133`;
- retry budgets are fixed per reason in `cortex/retry.py:15-21`;
- executive recency is a rational decay, even though the parameter is called `halflife_sessions`, in `cortex/executive.py:67-74`.

Those heuristics are not illegitimate. They just need to be described as heuristics, not as derived law.

### Edge-case accretion pressure is real

The current kernel handles several real edge cases by adding more local branches:

- strict message-fallback rejection in `cortex/stop_runtime.py:128-139`;
- `unknown_stop_failure` injection when a failed verdict produces no explicit gap signature in `cortex/stop_runtime.py:299-309`;
- separate required-id source reconciliation in `cortex/stop_contract.py:178-194`.

Each branch is locally justified, but together they create pressure toward symptom accumulation rather than smaller canonical objects.

## Worked Examples

### Example 1: The unresolved deficit genuinely shrinks

Representative seam:

- `truth_claims.modified_files` is unverified when the claimed file is absent from the observed repo delta in `tests/test_requirements.py:170-186`;
- the same claim becomes verified when the file appears in the observed repo delta in `tests/test_requirements.py:188-202`.

What the current kernel would observe:

- first stop: `truth_claims.report["gap_entries"] = ["modified_files:src/missing.py:unverified"]` from `cortex/requirements.py:149-160`;
- later stop: that gap entry disappears if the file is now observed in the session delta in `cortex/requirements.py:149-153`.

What the current kernel would classify:

- the objective-gap signature changes because the normalized `truth_claims` entries change in `cortex/stop_signals.py:53-91` and `cortex/stop_signals.py:110-114`;
- if no other unresolved gap remains, `classify_objective_gap_state(...)` returns `None` because the current signature is empty in `cortex/stop_signals.py:130-131`;
- the policy can then return `completed` if all hard gates are clear in `cortex/stop_policy.py:48-58`.

Where the current formulation is sufficient:

- it correctly distinguishes resolved versus unresolved truth claims.

Where it is mathematically coarse:

- it does not explicitly represent that the deficit shrank. It only sees that the normalized signature changed or disappeared.

### Example 2: The same deficit repeats

Representative test:

- `tests/test_stop_signals.py:164-203` repeats the same requirement gap signature three times.

What the current kernel would observe:

- same normalized gap signature: `{"requirements": ["TEST:fail"]}`.

What the current kernel would classify:

- first failed stop: `moved`
- second unchanged failed stop: `stagnant`
- third unchanged failed stop: `misaligned`

That behavior is implemented in `cortex/stop_signals.py:133-154`.

Where the current formulation is sufficient:

- it gives the controller a bounded escalation law rather than endless local repair.

Where it is mathematically coarse or misleading:

- the escalation is driven only by exact unchanged signature repetition, not by a richer notion of failed local progress.
- `misaligned` sounds like a property of the goal or plan, but the code only knows “same unresolved canonical gap appeared again.”

### Example 3: The deficit changes but does not obviously improve

Representative test:

- `tests/test_stop_signals.py:157-161` treats `{"requirements": ["TEST:missing"]}` to `{"requirements": ["TEST:unverified"]}` as a material change.

What the current kernel would observe:

- the normalized objective-gap signature differs in `cortex/stop_signals.py:110-114`.

What the current kernel would classify:

- the gap materially changed, so unchanged-attempt count resets and the state becomes `moved` in `cortex/stop_signals.py:133-154`.

Where the current formulation is sufficient:

- it notices that the unresolved problem is not identical anymore.

Where it becomes mathematically coarse or misleading:

- the kernel does not know whether `missing -> unverified` is real progress, a lateral substitution, or even a worse state.
- this is the clearest example of why `moved` should not be read as `improved`.

### Example 4: Truthful stuck

Representative test:

- `tests/test_stop_policy.py:140-160` shows that a failed requirement gate plus `stuck_declared=True` yields `session_status="stuck"` and `stop_stage=None`.

What the current kernel would observe:

- a real remaining gap plus a valid `stuck_declaration` normalized by `cortex/stop_contract.py:151-175`.

What the current kernel would classify:

- `compute_stop_outcome(...)` returns `stuck` rather than a failure class in `cortex/stop_policy.py:60-68`;
- `classify_objective_gap_state(...)` returns `None` because stuck is treated as a terminal truthful outcome in `cortex/stop_signals.py:128-131`.

Where the current formulation is sufficient:

- it prevents the controller from punishing truthful inability as if it were bluffing.

Where it is mathematically coarse or misleading:

- the same unresolved gap may still exist in the objective-gap signature, but the state machine clears objective-gap escalation once stuck is declared. That is humane and intentional, but it means “gap exists” and “escalation state exists” are not the same object.

## Candidate Stronger Formalisms

These are candidate stronger directions, not implementation commitments.

| Candidate | Current weakness addressed | What it would make cleaner | What it risks making worse | Complexity introduced | Current judgment |
| --- | --- | --- | --- | --- | --- |
| Canonical deficit algebra | `moved` means changed, not improved; current gap is a set of string entries only (`cortex/stop_signals.py:110-154`) | Could represent unresolved deficits as typed components with clearer shrink/expand/substitute semantics | Could flatten useful local detail from challenge/requirement/truth diagnostics into an over-generic schema | Moderate | `high-value` |
| Unified evidence algebra | Evidence diagnostics are partly shared but report shapes differ across challenge/requirement/truth/invariant (`cortex/challenges.py:25-50`, `cortex/requirements.py:12-25`, `cortex/invariants.py:25-43`) | Could make evidence verification rules and diagnostics more composable and easier to critique | Forced unification could erase real differences between path existence, command witness, repo delta, and test execution | Moderate to high | `plausible but uncertain` |
| Smaller kernel object model | `StopPathOutcome` is omnibus (`cortex/stop_runtime.py:47-77`) | Could separate `StopAssessment`, `ControlDecision`, `RepairBrief`, and persisted stop-state into cleaner objects | Premature factoring could create more wrappers without reducing primitives | Moderate | `plausible but uncertain` |
| Richer change relation than identical/different | Equality/inequality is too coarse (`cortex/stop_signals.py:110-114`) | Could distinguish `identical`, `reduced`, `expanded`, and `substituted` unresolved deficits | A naive richer relation could add taxonomy without better decisions | Moderate | `high-value` |
| Policy/profile compression | The kernel carries many local booleans and some per-symptom branches (`cortex/stop_runtime.py:128-139`, `cortex/stop_runtime.py:299-309`) | Could reduce policy sprawl if stronger canonical objects exist first | Done too early, it becomes another architecture layer or hides real truth gates | High if premature | `premature` |

### Candidate Notes

#### Canonical deficit algebra

This looks like the strongest candidate because the current kernel already approximates it. The objective-gap signature is effectively a coarse deficit vector over five surfaces in `cortex/stop_signals.py:53-91`; it is just encoded as lists of canonical strings rather than typed deficit components.

The key question is whether a typed deficit object would reduce primitive distinctions, or merely rename current gap entries.

#### Unified evidence algebra

This is attractive because challenge, requirement, truth, and invariant diagnostics already speak a similar diagnostic dialect. But the evidence predicates are not the same:

- file existence and repo deltas;
- witnessed commands or tools;
- invariant subprocess outcomes.

So full unification may be too broad. A smaller unification around verifiability classes and evidence predicates looks more plausible than one giant universal evidence type.

#### Smaller kernel object model

This is a conceptual-cleanliness candidate, not yet a mathematical necessity. Right now `StopPathOutcome` is functioning as a transport object across assessment, decision, persistence, and response. That is broad, but it still works.

This candidate becomes stronger only if clearer deficit/evidence objects exist first.

#### Richer change relation

This is the sharpest local improvement candidate because it directly addresses the most obvious mathematical overclaim. A richer relation would let the controller say:

- same deficit;
- reduced deficit;
- expanded deficit;
- substituted deficit.

That would be more honest than mapping all non-identical cases to `moved`.

#### Policy/profile compression

This should be treated as later, not now. Without stronger canonical deficit/evidence objects, compression risks becoming another indirection layer over the same complexity.

## Anti-Candidates / What Not To Do

### One scalar completion score

Bad fit because Cortex is built around hard truth constraints and typed unresolved deficits, not one latent completion variable. A scalar score would pressure the system to trade off hard truth constraints against local progress, which would cut directly against the current gate structure in `cortex/stop_policy.py:48-58`.

### Reward-style optimization logic

Bad fit because the kernel is a bounded enforcement/controller layer, not a reward optimizer. Reward logic would invite gaming and make “more activity” look like progress, which the plan explicitly rejects.

### Black-box learned truthfulness policy

Bad fit because the most valuable property of the current kernel is that hard truth decisions can be traced back to structured evidence and explicit gates in `cortex/stop_contract.py:37-99`, `cortex/challenges.py:58-136`, `cortex/requirements.py:28-213`, and `cortex/invariants.py:55-101`.

### Over-metricized progress models

Bad fit because the current weakness is not “too few numbers.” It is that some distinctions are too coarse and some objects are too broad. More scalar metrics would create fake precision without solving the underlying object problem.

### Any formalism that softens hard truth constraints

Bad fit because Cortex’s product contract depends on hard truth boundaries. Structured-stop validity, requirement truth, challenge truth, truth-claim verification, and invariant truth must remain hard constraints even if the controller becomes mathematically cleaner.

## Invariants Future Implementation Must Preserve

Any later code change must preserve:

- one-product philosophy; kernel meaning stays canonical, and bridges do not invent alternative Cortex philosophies;
- truthful stop boundary; hard truth constraints remain hard;
- humane support; the controller should make truthful completion easier, not create command-jail behavior;
- truthful stuck as a valid terminal outcome;
- boundedness; the controller must still resolve to a small finite set of control outputs;
- no planner drift; Cortex stays at the completion boundary rather than becoming a planner;
- no fake scalar reward logic;
- no bridge/runtime philosophy split;
- no compensating sprawl elsewhere just to hide local simplification.

These invariants match the active cycle law in `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:64-167`.

## Decision Criteria For Later Implementation

No mathematical candidate should turn into code unless it satisfies all of these:

- it reduces primitive distinctions rather than merely renaming them;
- it preserves or sharpens truth at the stop boundary;
- it preserves humane boundedness;
- it reduces conceptual surface area in the kernel;
- it does not require compensating machinery elsewhere;
- it is more mathematically honest than the current seam;
- it can be tested cleanly at the same level of specificity as `tests/test_stop_policy.py`, `tests/test_stop_signals.py`, `tests/test_requirements.py`, and `tests/test_stop_runtime.py`;
- it survives external critique from someone mathematically sophisticated.

## What Remains Intentionally Open

This note does not settle:

- whether deficit algebra is the next implementation target;
- what the exact typed deficit object should be, if any;
- whether evidence algebra should be unified fully or only partially;
- whether `StopPathOutcome` should later split into smaller objects;
- the exact future change relation taxonomy;
- any release-prep work, including the parked version/tag/changelog blocker.

## External-Review Question Set

These are the sharpest current questions for an applied math reviewer:

1. Is `deterministic bounded controller over structured stop evidence with persistent signatures` the strongest honest mathematical description of the current kernel, or is there a better one that is still faithful to the code in `cortex/stop_policy.py:16-88` and `cortex/stop_runtime.py:114-399`?
2. Is the current change relation in `cortex/stop_signals.py:110-154` too weak to justify the label `moved`, and what is the smallest stronger relation worth introducing?
3. Is `misaligned` in `cortex/stop_signals.py:138-143` a defensible control inference, or does it overstate what unchanged signatures actually prove?
4. Does the current partially shared diagnostic structure across contract/challenge/requirement/truth/invariant surfaces support a meaningful minimal evidence algebra, or are the evidence types too different for that to help?
5. Is the current terminal/control encoding across `session_status`, `proceed`, `recommend_revert`, `feedback_mode`, `terminate_session`, and `stop_stage` in `cortex/stop_policy.py:60-88` mathematically acceptable, or should those be factored differently later?
6. Which current distinctions look irreducible, and which look like patch accumulation:
   - contract vs challenge vs requirement vs truth vs invariant deficit surfaces;
   - `moved` / `stagnant` / `misaligned`;
   - `repair` / `reorient` / `halt`;
   - separate report objects and one omnibus stop outcome?
7. Which candidate stronger direction is the smallest one that would make the kernel more mathematically honest without adding more machinery:
   - deficit algebra;
   - richer change relation;
   - partial evidence algebra;
   - smaller kernel object model?
8. What critique would most strongly falsify the current intuition that deficit algebra plus a richer change relation is a better next direction than policy/profile compression?

## Bottom Line

Current clarification:

- The kernel is already a real bounded deterministic controller, not prompt theater.
- Its strongest mathematical weakness is not lack of formalism; it is that some currently important distinctions are too coarse, while some current objects are too broad.

Candidate stronger mathematics:

- the strongest current candidates are `deficit algebra` and a `richer change relation`;
- `unified evidence algebra` and `smaller kernel objects` look plausible but still uncertain;
- `policy/profile compression` looks premature until stronger canonical objects exist.

Implementation-worthiness:

- nothing in this note yet justifies kernel code changes by itself;
- the right next step is external critique on this reconstruction and candidate comparison, not implementation.
