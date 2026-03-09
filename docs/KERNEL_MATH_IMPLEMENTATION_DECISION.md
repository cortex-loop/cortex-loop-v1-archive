# Kernel Math Implementation Decision

Date: 2026-03-09

Status note:

- This note records why Candidate A was chosen as the first implementation
  slice.
- Candidate A has since been implemented, hardened, and closed on `main`.
- Use `docs/KERNEL_MATH_HARDENING_LEDGER.md` for current slice/campaign status,
  not this note.
- Use this note as the decision artifact for why Candidate A came first, not as
  evidence that broader Phase C hardening is complete.

## 1. Why This Note Exists

`docs/KERNEL_MATH_NOTE.md` was the right Phase C research artifact, but it was not
yet a decision artifact. It reconstructed the current kernel, named the strongest
candidate formalisms, and set audit criteria. It did not decide what should be
implemented first, in what order, or what would have to disappear for that work
to count as a real simplification rather than better-looking complexity
(`docs/KERNEL_MATH_NOTE.md:607-760`).

This note exists because Cortex needs a bridge between research and code:

- shallow patching would reward the easiest local fix;
- overbuilt redesign would reward the most ambitious story;
- the correct next move is the smallest implementation target that improves the
  kernel's mathematical honesty without widening the product or the control law.

This step is required by the active cycle law. Phase C is allowed to identify the
smallest promising kernel simplification, but it is not allowed to turn that into
rewrite-by-inertia (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:417-423`,
`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:537-557`).

This note is not:

- a kernel rewrite;
- a release-prep note;
- a runtime product note;
- a license to unify every evidence surface now;
- a permission slip for architecture cleanup justified only by elegance.

## 2. First-Principles Restatement Of The Actual Implementation Problem

From first principles, the smallest useful kernel improvement is not "add more
math." It is:

- make the kernel more honest about how unresolved obligations change across
  failed closure attempts;
- do that without weakening hard truth constraints;
- do that without adding supervisory control or a new product philosophy;
- do that in a way that later auditing can distinguish real simplification from
  prettier packaging.

The current kernel already has the hard parts it must not lose:

- explicit stop evidence and per-surface gates
  (`cortex/stop_contract.py:37-99`, `cortex/stop_runtime.py:141-240`);
- a small deterministic verdict law
  (`cortex/stop_policy.py:16-88`);
- bounded control outputs `repair`, `reorient`, `halt`, or no further control
  (`cortex/stop_policy.py:115-127`);
- truthful stuck as a terminal outcome
  (`cortex/stop_policy.py:60-68`);
- persisted memory about repeated failed stops
  (`cortex/stop_runtime.py:310-330`, `cortex/stop_runtime.py:419-466`).

The main mathematical coarseness is narrower:

- the kernel currently treats change in unresolved obligations as exact signature
  inequality (`cortex/stop_signals.py:110-114`);
- it then labels the first changed-or-new failed gap `moved`
  (`cortex/stop_signals.py:133-154`);
- that means the controller can tell `identical` from `non-identical`, but it
  cannot honestly distinguish `reduced`, `expanded`, or `substituted`
  (`docs/KERNEL_MATH_NOTE.md:351-367`, `docs/KERNEL_MATH_NOTE.md:548-574`).

So the real implementation problem is:

- what is the smallest change that makes unresolved-obligation transition logic
  more honest and more auditable, while preserving the existing hard boundary and
  bounded control posture?

## 3. Decision Space Reduction

The earlier note left five serious candidates alive as hypotheses. This section
reduces them to actual implementation options.

### Candidate A: Richer Change Relation On Top Of Current Signatures Only

What exact current seam it improves:

- the objective-gap comparison and escalation seam in
  `cortex/stop_signals.py:110-154`;
- the warnings and escalation inputs assembled from that seam in
  `cortex/stop_runtime.py:322-355`.

What current primitives it leaves untouched:

- existing challenge, requirement, truth, and invariant report objects
  (`cortex/challenges.py:25-50`, `cortex/requirements.py:12-25`,
  `cortex/invariants.py:35-52`);
- existing signature construction and string-encoded gap entries
  (`cortex/stop_signals.py:53-91`, `cortex/stop_signals.py:200-284`);
- the deterministic verdict law and action set
  (`cortex/stop_policy.py:16-88`, `cortex/stop_policy.py:115-127`);
- repair-target generation over current gap-entry taxonomy
  (`cortex/stop_runtime.py:528-720`).

What current primitives it might replace:

- the boolean-only helper `objective_gap_materially_changed(...)`
  (`cortex/stop_signals.py:110-114`);
- the overloaded catch-all state label `moved`
  (`cortex/stop_signals.py:150-154`);
- the current "materially changed version" explanation string
  (`cortex/stop_signals.py:153-154`).

What it risks adding:

- a relation taxonomy that sounds richer than the current signatures can justify;
- a second state layer if relation and escalation are both added but not
  integrated.

Is it truly simpler or merely cleaner-looking?

- It is genuinely better only if the new relation replaces the current
  changed/not-changed primitive and removes `moved` as the umbrella state.
- If it only adds labels on top of the old boolean comparison, it is cleaner-
  looking only.

### Candidate B: Canonical Deficit Algebra Only, While Keeping Current Change Semantics

What exact current seam it improves:

- string-encoded unresolved-obligation representation in
  `cortex/stop_signals.py:200-284`;
- downstream string parsing in repair-target construction
  (`cortex/stop_runtime.py:553-720`).

What current primitives it leaves untouched:

- exact identity/non-identity change semantics
  (`cortex/stop_signals.py:110-114`);
- current unchanged-attempt escalation thresholds and labels
  (`cortex/stop_signals.py:133-154`);
- the current verdict law
  (`cortex/stop_policy.py:16-88`).

What current primitives it might replace:

- some gap-entry strings like `REQ:missing` and
  `modified_files:src/app.py:unverified`
  (`cortex/stop_signals.py:232-284`);
- some downstream parsing branches in repair-target code
  (`cortex/stop_runtime.py:591-720`).

What it risks adding:

- a typed wrapper over the same coarse change law;
- a larger object model before the minimal stronger relation is proven.

Is it truly simpler or merely cleaner-looking?

- As a first slice, it is only truly simpler if string conventions actually
  disappear and the new deficit object becomes the controller's real comparison
  surface.
- If typed deficits are added while the controller still reasons in the same
  changed/not-changed way, it is mostly cleaner-looking.

### Candidate C: Canonical Deficit Algebra Plus Richer Change Relation Together

What exact current seam it improves:

- both the string/object seam in `cortex/stop_signals.py:53-114` and
  `cortex/stop_runtime.py:553-720`;
- the current coarse relation between previous and current unresolved
  obligations in `cortex/stop_signals.py:110-154`.

What current primitives it leaves untouched:

- current challenge, requirement, truth, and invariant report production unless
  it expands scope into evidence algebra work
  (`cortex/challenges.py:58-136`, `cortex/requirements.py:28-213`,
  `cortex/invariants.py:71-120`);
- current verdict priorities unless the slice drifts into control-law change
  (`cortex/stop_policy.py:48-88`).

What current primitives it might replace:

- both the string gap-entry conventions and the changed/not-changed comparison;
- much of the current downstream repair-target parsing by projecting from typed
  deficits rather than reparsing strings.

What it risks adding:

- the broadest blast radius of any live candidate;
- a stealth rewrite if it reaches into report algebra or object-model cleanup at
  the same time.

Is it truly simpler or merely cleaner-looking?

- It could be genuinely simpler eventually.
- As the first implementation slice, it is only simpler if the typed deficit
  object can be introduced without also forcing evidence-algebra and object-split
  work in the same move.

### Candidate D: Smaller Kernel Object Split First

What exact current seam it improves:

- `StopPathOutcome` breadth and mixed assessment/control/persistence transport
  (`cortex/stop_runtime.py:47-77`, `cortex/stop_runtime.py:402-518`);
- overlapping verdict/control/UI fields in `StopVerdict`
  (`cortex/stop_policy.py:6-13`, `cortex/stop_policy.py:81-88`).

What current primitives it leaves untouched:

- the current unresolved-obligation comparison logic
  (`cortex/stop_signals.py:110-154`);
- the current string gap-entry conventions
  (`cortex/stop_signals.py:200-284`);
- the current evidence split across challenge, requirement, truth, and invariant
  surfaces.

What current primitives it might replace:

- some omnibus transport fields if assessment, decision, and repair guidance are
  split into smaller objects.

What it risks adding:

- more objects with the same underlying primitives still alive;
- "same complexity in prettier clothes."

Is it truly simpler or merely cleaner-looking?

- As a first slice, it is mostly cleaner-looking. It does not fix the coarsest
  current mathematical seam.

### Candidate E: Minimal Evidence Algebra First

What exact current seam it improves:

- inconsistent evidence-report vocabulary across challenge, requirement, truth,
  and invariants (`cortex/challenges.py:25-50`,
  `cortex/requirements.py:12-25`, `cortex/invariants.py:35-52`).

What current primitives it leaves untouched:

- the current objective-gap change relation
  (`cortex/stop_signals.py:110-154`);
- the current string signature and repair-target seam;
- the current verdict law.

What current primitives it might replace:

- some duplicated local notions of verified/unverified/uncheckable evidence
  (`cortex/challenges.py:89-108`, `cortex/requirements.py:139-187`,
  `cortex/invariants.py:253-258`).

What it risks adding:

- a new abstraction layer before it is proven that the evidence distinctions are
  reducible rather than genuinely different;
- broader scope than the current high-value seam requires.

Is it truly simpler or merely cleaner-looking?

- As a first slice, it is more likely cleaner-looking. It does not directly solve
  the most important coarseness in unresolved-obligation transitions.

## 4. Primitive-Reduction Analysis

This section answers the only simplicity question that matters: if a candidate is
real, what current primitives should actually disappear?

### Candidate A

If Candidate A is real, these current primitives should disappear:

- `objective_gap_materially_changed(...)` as a separate boolean predicate
  (`cortex/stop_signals.py:110-114`);
- `moved` as the only label for every non-identical unresolved gap
  (`cortex/stop_signals.py:150-154`);
- the current reason string that conflates new, changed, and improved gaps
  (`cortex/stop_signals.py:153-154`).

These current overloaded states should become unnecessary:

- the implicit equivalence between "changed" and "freshly useful for continued
  repair";
- the current need to read `moved` as either first observation or any changed
  version of the prior gap.

Evidence that Candidate A only wrapped existing complexity instead of reducing it:

- if the code keeps `objective_gap_materially_changed(...)` and simply maps
  `True` to a richer relation elsewhere;
- if `moved` remains as an umbrella state while the new relation is only
  attached as metadata;
- if the unchanged-attempt logic still reasons only in boolean changed/not-
  changed terms after the new relation exists.

### Candidate B

If Candidate B is real, these current primitives should disappear:

- the current gap-entry string conventions assembled in
  `cortex/stop_signals.py:200-284`;
- at least some repair-target reparsing branches over `item_id:gap_kind` and
  `field:value:gap_kind` entries in `cortex/stop_runtime.py:591-720`.

These current overloaded states should become unnecessary:

- string encoding as the controller's main unresolved-obligation transport.

Evidence that Candidate B only wrapped existing complexity instead of reducing it:

- if typed deficits are added but the old string gap entries still remain the
  authoritative controller state;
- if repair-target logic still reparses the same string conventions after the new
  deficit object exists;
- if change semantics remain coarse enough that the new object improves structure
  but not controller honesty.

### Candidate C

If Candidate C is real, these current primitives should disappear:

- the boolean changed/not-changed comparison;
- the overloaded `moved` state;
- at least part of the string gap-entry transport and downstream reparsing seam.

Evidence that Candidate C only wrapped existing complexity instead of reducing it:

- if the implementation introduces typed deficits, relation categories, and still
  preserves the old string gap entries and boolean comparison in parallel;
- if the slice has to add a new evidence wrapper plus new object split just to
  keep the system compiling.

### Candidate D

If Candidate D is real, these current primitives should disappear:

- a meaningful subset of `StopPathOutcome` fields in
  `cortex/stop_runtime.py:47-77`;
- duplicated packing across close-session metadata and response payload
  (`cortex/stop_runtime.py:402-518`).

Evidence that Candidate D only wrapped existing complexity instead of reducing it:

- if the same fields simply move into multiple dataclasses with no change in
  controller inputs or outputs;
- if no current boolean, signature, or overloaded state disappears.

### Candidate E

If Candidate E is real, these current primitives should disappear:

- repeated evidence-status distinctions and duplicated local diagnostic handling
  across challenge, requirement, truth, and invariant surfaces.

Evidence that Candidate E only wrapped existing complexity instead of reducing it:

- if the same evidence distinctions remain intact and a shared evidence object is
  just another layer on top;
- if the controller still has to special-case each evidence surface exactly as
  before.

## 5. Comparative Elimination

This section reduces the candidate set using one rule:

- a candidate survives only if it is more mathematically honest at equal
  primitive complexity, or equally honest with fewer primitive distinctions.

### Candidate A — currently preferred

Status:

- `currently preferred`

Why it survives:

- it directly targets the weakest current mathematical seam:
  changed/non-changed unresolved-obligation logic
  (`cortex/stop_signals.py:110-154`);
- it can improve honesty without broadening the controller or the evidence model;
- it can remove current primitive ambiguity rather than just decorate it.

Why it is not merely the easiest patch:

- the value is not a rename of `moved`;
- the value is replacing a binary change predicate with an explicit relation that
  the current canonical signatures can already support honestly at set level.

### Candidate B — eliminated as the first implementation target

Status:

- `eliminated`

Why it is eliminated:

- by itself it does not solve the main current coarseness around unresolved-
  obligation transition;
- it risks adding a typed deficit wrapper while the controller still reasons in
  changed/not-changed terms;
- that would be broader than Candidate A without delivering a stronger first
  honesty gain.

### Candidate C — still viable, but not first

Status:

- `still viable`
- `dependent on a stronger justification than the repo currently has`

Why it survives:

- it is the strongest long-form candidate if the goal is eventual compression of
  both string transport and coarse change semantics.

Why it is not first:

- the current repo evidence does not yet show that typed deficits can be
  introduced without pulling evidence algebra and object-model work into the same
  slice;
- that makes the blast radius materially larger than Candidate A while the first
  honesty gain is still the change relation itself.

### Candidate D — eliminated as the first implementation target

Status:

- `eliminated`

Why it is eliminated:

- it does not fix the current mathematical coarseness around unresolved
  obligations;
- it would most likely produce a cleaner-looking object graph over the same
  underlying primitives.

### Candidate E — eliminated as the first implementation target

Status:

- `eliminated`

Why it is eliminated:

- it attacks a real weakness, but not the highest-value current seam;
- as a first slice it widens scope faster than it sharpens the controller's core
  honesty.

## 6. Chosen Target

Chosen target:

- `Candidate A: an explicit richer objective-gap change relation over the current canonical signatures, replacing the current binary changed/not-changed seam`

More concrete statement of the target:

- keep the current canonical objective-gap signature surface;
- replace `objective_gap_materially_changed(...)` plus the overloaded `moved`
  state with an explicit relation over previous and current signatures;
- keep the current verdict law and bounded action set;
- let `objective_gap_state` become a function of the new relation plus the
  unchanged-attempt count, rather than a function of raw boolean inequality.

Why the evidence is strong enough to choose:

- the current signatures are already canonicalized, comparable, and tested
  (`cortex/stop_signals.py:53-107`, `tests/test_stop_signals.py:56-154`);
- the main mathematical dishonesty is precisely the current binary comparison and
  overloaded `moved` label
  (`cortex/stop_signals.py:110-154`);
- this target sharpens that seam directly without forcing broader report, object,
  or runtime changes.

## 7. Why The Chosen Target Is The Best Small Solution

Candidate A is the best small solution because it is the narrowest slice that
improves the kernel's formal honesty where the current code is most misleading.

It is smaller than the broader alternatives because:

- it does not require replacing current report objects;
- it does not require new evidence algebra;
- it does not require splitting `StopPathOutcome`;
- it does not require changing the action set or the stop verdict law.

It is stronger than the easier local patches because:

- renaming `moved` alone would not fix the fact that the controller still reasons
  in changed/not-changed terms;
- Candidate A changes the controller's actual comparison primitive rather than
  polishing the wording around it.

It is more faithful to Cortex's humane mission because:

- it makes the system more honest about whether the unresolved obligation is the
  same, reduced, expanded, or substituted;
- it does that without rewarding more activity, adding planner logic, or
  weakening truthful stuck.

It is more likely to reduce primitive complexity rather than rename it because:

- the old boolean changed/not-changed seam can disappear;
- the overloaded `moved` catch-all can disappear;
- the new relation can become the single comparison primitive for this seam.

This is the "genius" bar in Cortex terms:

- more truth per unit of machinery, not more machinery per unit of truth.

## 8. Three-Phase Implementation Order

### Phase 1 — Implementation Thesis And Exact Target Seam

Implementation thesis:

- replace the current boolean objective-gap change predicate with an explicit
  relation over canonical signatures;
- keep existing signatures, reports, action set, and verdict priorities.

What exactly changes:

- the change/comparison seam in `cortex/stop_signals.py:110-154`;
- the stop-runtime use of `objective_gap_state`, warnings, and persistence
  fields in `cortex/stop_runtime.py:322-355`, if required to carry the relation
  explicitly.

What does not change:

- challenge, requirement, truth, and invariant report generation
  (`cortex/challenges.py:58-136`, `cortex/requirements.py:28-213`,
  `cortex/invariants.py:71-120`);
- the deterministic verdict law in `cortex/stop_policy.py:16-88`;
- the bounded action set in `cortex/stop_policy.py:115-127`;
- repair-target taxonomy over current gap entries in `cortex/stop_runtime.py:528-720`;
- runtime-facing product truth or release surfaces.

Likely touched files:

- `cortex/stop_signals.py`
- `cortex/stop_runtime.py`
- `tests/test_stop_signals.py`
- `tests/test_stop_runtime.py`
- only narrow note updates if later needed

Must not be touched in Phase 1:

- `cortex/challenges.py`
- `cortex/requirements.py`
- `cortex/invariants.py`
- runtime adapters / bridges
- release/version/changelog surfaces

### Phase 2 — Hardening / Proof

Existing tests that must continue to pass:

- `tests/test_stop_signals.py` current canonicalization and escalation expectations
  where still valid;
- `tests/test_stop_policy.py` truthful stuck and bounded action invariants;
- `tests/test_stop_runtime.py` repair-target behavior and stop payload behavior;
- `tests/test_requirements.py` because objective-gap examples depend on current
  truth-claim and requirement semantics.

New tests that must be added:

- relation classification for `identical`;
- relation classification for genuine `reduced` gap;
- relation classification for `expanded` gap;
- relation classification for `substituted` gap;
- repeated `identical` gap still escalates with the same bounded thresholds unless
  the slice explicitly justifies changing them;
- truthful stuck still suppresses escalation;
- completion still clears objective-gap relation state.

Manual/kernel verification that matters:

- trace the four worked-example families from `docs/KERNEL_MATH_NOTE.md:478-606`
  through the new relation and confirm the emitted classification is more honest;
- verify response payload and persisted stop metadata still expose bounded,
  reviewable state without introducing a second overlapping relation layer.

How to prove the implementation is a real simplification:

- show that the old boolean changed/not-changed helper is gone;
- show that `moved` no longer hides distinct cases;
- show that no new omnibus abstraction layer was introduced elsewhere to pay for
  the change.

### Phase 3 — Closure / Audit

How to determine whether the slice truly reduced complexity:

- compare the before/after primitive seam for objective-gap comparison;
- confirm the relation is now the single comparison primitive;
- confirm no duplicate boolean comparison path still exists.

How to determine whether humane boundedness was preserved:

- verify the same hard-stop and truthful-stuck invariants still hold
  (`tests/test_stop_policy.py:6-160`);
- verify the action set is still `repair`, `reorient`, `halt`, or no control
  action (`cortex/stop_policy.py:115-127`);
- verify no new planner or optimization surface appeared.

How to detect false simplification:

- the old boolean helper still exists alongside the new relation;
- `moved` still exists as umbrella terminology;
- the new relation is emitted as metadata while control still reasons on
  changed/not-changed only;
- new object layers or config flags were added to compensate.

How to detect "same complexity in prettier clothes":

- the implementation adds a relation enum and keeps the old comparison path;
- the number of controller primitives does not shrink;
- the worked examples do not become more honest in classification.

## 9. Invariants That Implementation Must Preserve

Any later implementation of the chosen target must preserve:

- one-product philosophy: no native/assisted philosophy split
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:68-87`);
- truthful stop boundary: hard truth constraints remain hard
  (`cortex/stop_policy.py:48-58`);
- humane support, not supervision
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:97-109`);
- truthful stuck as a respected terminal outcome
  (`cortex/stop_policy.py:60-68`);
- boundedness: the controller remains a finite bounded control seam
  (`cortex/stop_policy.py:115-127`);
- no planner drift or reward logic;
- no bridge/runtime philosophy split;
- no change that makes public runtime or release truth less honest.

## 10. Audit Hooks For Future Review

Future review should use these hooks.

What current primitives should disappear:

- `objective_gap_materially_changed(...)`
  (`cortex/stop_signals.py:110-114`);
- `moved` as the umbrella first-state for every non-identical failed gap
  (`cortex/stop_signals.py:150-154`);
- the current generic "materially changed version" reason string.

What behaviors must remain unchanged:

- canonical signature construction still ignores irrelevant prose variation
  (`tests/test_stop_signals.py:56-154`);
- truthful stuck still suppresses escalation
  (`cortex/stop_signals.py:128-131`, `tests/test_stop_policy.py:140-160`);
- the verdict law still blocks on unresolved hard constraints
  (`cortex/stop_policy.py:48-58`);
- repair-target generation still covers the current gap taxonomy
  (`tests/test_stop_runtime.py:184-296`).

What would count as failure:

- the new relation cannot classify current worked examples more honestly;
- escalation semantics become less predictable or less bounded;
- the slice forces unrelated report or runtime changes;
- the slice weakens truthful stuck or hard-stop behavior.

What would count as false simplification:

- the implementation adds new relation names but leaves old primitives alive;
- relation categories exist only in docs or response payloads, not the controller;
- the slice needs new config flags to preserve prior behavior.

What would count as real gain:

- one comparison primitive replaces the old binary seam;
- the four worked-example families classify more honestly;
- the controller stays bounded and smaller than the nearby alternatives;
- later deficit algebra work, if it ever happens, has a cleaner relation seam to
  build on rather than a muddier one.

## 11. External-Review Questions That Matter To The Decision

These are the narrow external-review questions that would most change the chosen
target:

1. Are the current canonical objective-gap signatures in `cortex/stop_signals.py:53-107`
   rich enough to support an honest relation such as `identical`, `reduced`,
   `expanded`, and `substituted`, or does that already require a typed deficit
   object?
2. If Candidate A removes the binary changed/not-changed seam but keeps current
   signatures, is that a real mathematical simplification or just a more honest
   local patch?
3. Does Candidate B fail as a first move because typed deficits without a richer
   relation would still leave the main controller coarseness intact?
4. Is Candidate C strong enough to justify its larger blast radius now, or is it
   still too likely to become stealth rewrite or wrapper complexity?
5. What is the smallest honest relation over current unresolved-obligation
   signatures that does not overclaim improvement?
6. Would implementing Candidate A first make later deficit algebra easier, or
   would it harden the current signature encoding in the wrong way?

## Bottom Line

The current evidence is strong enough to choose a first implementation target.

That target is not a typed-deficit rewrite, not an object split, and not an
evidence-algebra unification pass.

The best small solution is:

- implement an explicit richer objective-gap change relation over the current
  canonical signatures first;
- keep the rest of the kernel stable;
- audit the change by primitive disappearance, not by elegance claims.

If that slice cannot remove the current changed/not-changed primitive cleanly, it
has failed the decision standard and should not proceed.
