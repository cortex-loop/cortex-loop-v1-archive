# Kernel Math First-Principles Method

Date: 2026-03-09

## 1. Why This Document Exists

Candidate A was valuable not only because it improved one kernel seam, but
because it established a disciplined way to choose, implement, harden, and close
kernel-math work without drifting into shallow patching or overbuilt redesign.

That method is high ROI and should be reused.

This document records the exact first-principles approach that Candidate A used
so later kernel-math slices are judged by the same standard, not by convenience,
elegance theater, or release pressure.

It is not:

- a substitute for `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`;
- a substitute for `docs/KERNEL_MATH_NOTE.md`;
- a substitute for `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`;
- a license to skip comparative elimination and jump straight to code.

## 2. Core Law

The method starts from one question:

- What is the smallest, strongest change that makes the kernel more truthful,
  more mathematically honest, and easier to audit without widening the product?

A candidate is only better if it is better in one of two ways:

- more mathematically honest at equal primitive complexity;
- equally honest with fewer primitive distinctions.

If it does neither, it is not a real improvement.

## 3. What Candidate A Actually Did

Candidate A did not start from "what code change is easiest?"

It started from the real weak seam:

- old unresolved-gap comparison was binary changed/not-changed in the prior seam
  selected by `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`;
- the current live replacement is the richer relation in
  `cortex/stop_signals.py:110-129`;
- the current controller consumes that relation directly in
  `cortex/stop_runtime.py:322-355`.

What made Candidate A in-depth rather than shallow:

- it reduced the problem to first principles before touching code;
- it separated irreducible requirements from implementation choices;
- it reconstructed the current kernel formally from code;
- it inventoried primitives instead of just admiring abstractions;
- it compared serious candidates, not just one favorite;
- it required primitive disappearance as proof of real simplification;
- it used implementation, hardening review, and closure review as three distinct
  gates.

That is the standard later slices should follow.

### What made Candidate A strong rather than merely clever

Candidate A was strong for six concrete reasons:

- `It attacked the weakest honest seam first.` The chosen seam was the old
  binary changed/not-changed objective-gap comparison rather than broader typed
  deficit or object work. That seam was the live controller weakness in the
  earlier decision artifact and is now the live relation seam in
  `cortex/stop_signals.py:110-192`.
- `It improved honesty without widening the product.` The hard verdict law in
  `cortex/stop_policy.py:16-88` and the bounded action set in
  `cortex/stop_policy.py:115-127` stayed untouched.
- `It required primitive disappearance.` The old boolean comparison helper and
  umbrella `moved` state were not allowed to survive underneath the new labels.
  That replacement is now visible in `cortex/stop_signals.py:110-192`.
- `It stayed inside one seam.` The implementation changed the objective-gap
  relation seam and the minimum downstream tests, not report generation,
  evidence algebra, runtime adapters, or public docs.
- `It proved itself through the full three-phase order.` Candidate A did not
  stop after code landed. It then passed hardening review and closure review.
- `It stayed comparative.` Even after implementation, Candidate A was
  re-tested against deficit algebra, object split, and evidence algebra-first
  options rather than being treated as correct because it already existed.

This is what later slices must reproduce if they are going to claim the same
quality bar.

## 4. Step 1: Reduce The Problem To First Principles

Before talking about current code, answer:

- What claim is the kernel judging?
- What makes that claim acceptable?
- What makes that claim rejectable?
- What support is humane?
- What would become supervisory or fake?
- What must stay a hard constraint?

For Candidate A, that reduction was captured in
`docs/KERNEL_MATH_NOTE.md`.

Why this step matters:

- it prevents code gravity from defining the problem too early;
- it protects humane support from being replaced by more control;
- it prevents a local patch from pretending to solve a deeper issue.

## 5. Step 2: Separate Irreducible Requirements From Implementation Choices

List what a Cortex-like kernel must represent or decide regardless of current
encoding.

Candidate A used the irreducible requirements in
`docs/KERNEL_MATH_NOTE.md`:

- completion claim validity;
- evidence sufficiency;
- unresolved-obligation tracking;
- bounded correction or escalation;
- truthful stuck;
- persistence across attempts.

Then it separated those from implementation choices such as:

- string-encoded gap entries;
- exact same/different comparison;
- omnibus stop outcome transport;
- hand-set thresholds and weights.

Why this step matters:

- it stops accidental defense of every current detail as if it were kernel law;
- it shows where abstraction is allowed to compress;
- it makes later candidate comparison honest.

## 6. Step 3: Reconstruct The Current Kernel Formally From Code

Do not write from memory. Reconstruct the live kernel from code.

At minimum describe:

- state;
- inputs / observables;
- derived quantities;
- persisted quantities;
- inferred quantities;
- outputs;
- transitions;
- terminal conditions.

Candidate A used the reconstruction in `docs/KERNEL_MATH_NOTE.md`.

Key live seams that mattered:

- hard verdict law in `cortex/stop_policy.py:16-88`;
- bounded action set in `cortex/stop_policy.py:115-127`;
- stop transition in `cortex/stop_runtime.py:120-399`;
- objective-gap relation seam in `cortex/stop_signals.py:110-192`.

Why this step matters:

- it forces mathematical claims to match real code;
- it exposes where behavior is deterministic versus heuristic;
- it reveals whether a candidate would actually touch the claimed seam.

## 7. Step 4: Inventory Primitive Distinctions

Count primitives in a mathematically relevant way.

Do not aim for fake exactness. Aim to understand:

- major state objects;
- major booleans and gate variables;
- major signatures;
- major control outputs;
- major thresholds and weights;
- major special-case branches.

Candidate A used the inventory in `docs/KERNEL_MATH_NOTE.md`.

Why this step matters:

- it gives later simplicity claims something concrete to measure against;
- it prevents "cleaner-looking" from being mistaken for simpler;
- it shows where the system may be carrying duplicated or symptom-specific
  machinery.

## 8. Step 5: Name Anti-Candidates Early

Before choosing a preferred candidate, reject mathematically tempting but wrong
directions.

Candidate A explicitly ruled out:

- scalar completion scores;
- reward-style optimization;
- black-box learned truthfulness policy;
- over-metricized progress models;
- abstractions that add layers without removing primitives.

Those rejections are captured in `docs/KERNEL_MATH_NOTE.md` and sharpened by the
decision criteria in `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`.

Why this step matters:

- it narrows the design space honestly;
- it prevents math theater;
- it keeps humane truth constraints from being traded for smoother-looking
  control.

## 9. Step 6: Compare Serious Candidates, Not Just One Favorite

Candidate A was chosen only after the candidate set was reduced explicitly:

- Candidate A: richer change relation first;
- Candidate B: deficit algebra first;
- Candidate C: deficit algebra plus richer relation together;
- Candidate D: smaller object split first;
- Candidate E: evidence algebra first.

That comparison lives in `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`.

The required comparison questions are:

- what exact seam does each candidate improve?
- what primitives does it leave untouched?
- what primitives could it actually remove?
- what complexity does it add?
- is it simpler, or only cleaner-looking?

Why this step matters:

- it prevents "best small solution" from meaning "favorite local patch";
- it keeps broader candidates alive long enough to be judged seriously;
- it creates a real elimination record instead of a post-hoc story.

## 10. Step 7: Require Primitive Disappearance

A candidate is not real unless the primitive it claims to replace actually
disappears.

Candidate A used this standard explicitly in
`docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`.

For Candidate A, real success meant:

- the old boolean changed/not-changed helper disappeared;
- `moved` disappeared as umbrella control terminology;
- the new relation became the live control seam.

Those success conditions are now true in the live code:

- relation seam in `cortex/stop_signals.py:110-129`;
- live classifier in `cortex/stop_signals.py:132-192`;
- runtime consumption in `cortex/stop_runtime.py:322-355`.

Why this step matters:

- it prevents "same complexity in prettier clothes";
- it turns simplicity from a vibe into an audit question;
- it keeps new layers from being accepted as wins by narration alone.

## 11. Step 8: Force The Three-Phase Order

Every serious kernel-math slice should go through three distinct phases:

1. implementation;
2. hardening review;
3. closure review.

Candidate A used all three:

- implementation targeted one seam and kept the rest stable;
- hardening review re-tested first-principles honesty, primitive reduction,
  boundedness, blast radius, and whether Candidate A was still the best first
  move;
- closure review decided whether stopping was integrity or fatigue.

This sequencing is defined in `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`.

Why this step matters:

- implementation alone can still be decorative;
- hardening review catches "nice taxonomy over same seam";
- closure review prevents endless tinkering and also prevents premature stop.

### Required prompting style for future kernel-math slices

Future prompts for kernel-math work should force the same discipline that
Candidate A used. At minimum, a good prompt should require all of the
following:

- `governing authority`: name the current plan, kernel-math note, and
  implementation-decision artifacts that constrain the slice;
- `first-principles thesis`: restate the irreducible kernel problem before
  talking about current code;
- `exact target seam`: name the file or files that are allowed to move and the
  surrounding seams that must not move;
- `smallest honest target`: require the smallest relation, object, or policy
  change the current structures can actually support;
- `primitive disappearance`: state which current primitive must disappear if the
  slice is real;
- `what must not change`: explicitly protect hard truth gates, bounded action
  set, truthful stuck, runtime/product surfaces, and release work;
- `three-phase order`: require implementation, hardening review, and closure as
  separate steps;
- `proof duty`: require targeted tests, worked examples, and downstream seam
  checks rather than only helper-level proof;
- `residual-vs-later separation`: require the review to distinguish slice-local
  defects from later-phase concerns.

If a future prompt does not force those constraints, it is too weak for
Cortex-grade kernel work.

### Phase 1 checks: implementation

Implementation is allowed only when all of these are true:

- the candidate won a comparative elimination rather than being chosen for
  convenience;
- the slice names the exact primitive to remove and the exact replacement;
- the chosen change works over current kernel structures honestly;
- the blast radius is explicitly bounded to the named seam;
- the slice does not require deficit algebra, evidence algebra, object
  splitting, or runtime/product changes unless those were the chosen candidate;
- the success condition includes primitive disappearance, not just better
  wording.

For Candidate A, those conditions were satisfied by:

- the decision artifact's candidate comparison and elimination;
- the relation seam replacement in `cortex/stop_signals.py:110-192`;
- the unchanged hard verdict and bounded action surfaces in
  `cortex/stop_policy.py:16-88` and `cortex/stop_policy.py:115-127`.

### Phase 2 checks: hardening review

Hardening review must ask all of these:

- did the new seam really replace the old one, or merely wrap it?
- is the new relation or object honest relative to the current representation?
- does the controller actually consume the new primitive?
- were hard truth gates, truthful stuck, bounded control, and no planner drift
  preserved?
- did the slice stay narrow?
- after seeing the code, is this still the best first move against the nearby
  candidates?
- is the proof surface strong enough to justify closure?

For Candidate A, those questions were answered against:

- live seam in `cortex/stop_signals.py:110-192`;
- runtime consumption in `cortex/stop_runtime.py:322-355`;
- worked-example proof in `tests/test_stop_signals.py:157-305`,
  `tests/test_core.py:1115-1290`, and
  `tests/test_openai_app_server_bridge.py:1010-1109`.

### Phase 3 checks: closure

Closure is allowed only when all of these are true:

- the slice did the exact job it claimed to do;
- the remaining issues are later-phase concerns, not residual defects inside the
  slice;
- stopping now is integrity, not fatigue;
- the current proof surface is enough to support that stop decision;
- keeping the slice open would necessarily widen it beyond its own candidate.

For Candidate A, closure was justified because:

- the old primitive was gone;
- the new relation was the live control seam;
- the hard boundary and bounded control law were preserved;
- the remaining concerns were object-model, evidence-algebra, and broader
  heuristic-compression concerns, not Candidate A defects.

## 12. Step 9: Use Worked Examples, Not Just Static Reading

Candidate A was not judged only by code shape.

It used representative example families:

- genuine shrink;
- repeated identical gap;
- changed-but-not-clearly-improved gap;
- truthful stuck.

Those worked examples were first defined in `docs/KERNEL_MATH_NOTE.md` and then
reused in implementation proof through:

- relation/state tests in `tests/test_stop_signals.py:157-305`;
- core stop-path tests in `tests/test_core.py:1115-1290`;
- downstream contract proof in `tests/test_openai_app_server_bridge.py:1010-1109`.

Why this step matters:

- it tests whether the new seam is more honest in live behavior, not only in the
  helper function;
- it forces the controller to face ambiguous cases;
- it distinguishes real gain from label churn.

## 13. Step 10: Re-Evaluate The Chosen Candidate After Implementation

Choosing a candidate on paper is not enough.

After implementation, ask again:

- is this still the best first move?
- did the implementation reveal that another candidate should have come first?
- did the slice stay small?
- did it quietly seed broader redesign pressure?

Candidate A passed that re-evaluation because:

- it improved the weakest seam directly;
- it kept challenge, requirement, truth, invariant, runtime, and release
  surfaces untouched;
- it did not reveal that deficit algebra, object split, or evidence algebra
  needed to come first.

Why this step matters:

- it prevents sunk-cost reasoning;
- it keeps the candidate ranking honest after code exists;
- it stops the repo from treating "implemented" as "therefore correct."

## 14. Step 11: Distinguish Residual Defects From Later-Phase Concerns

Candidate A closure worked because it separated:

- real residual defects inside Candidate A;
- later-phase concerns like deficit algebra, object-model compression, evidence
  algebra, or broader structural compression.

That distinction is what allowed Candidate A to stop cleanly instead of either:

- staying open forever because later work is imaginable;
- or claiming total Phase C completion after one slice.

Why this step matters:

- it protects anti-bloat discipline;
- it protects later structural work from being forgotten;
- it keeps each slice honest about its own scope.

## 15. What Future Slices Must Reproduce

Any later kernel-math slice should reproduce the same depth as Candidate A:

- first-principles reduction;
- irreducible-vs-choice split;
- formal reconstruction from code;
- primitive inventory;
- anti-candidate rejection;
- candidate-space comparison;
- primitive-disappearance standard;
- three-phase implementation/hardening/closure order;
- worked-example proof;
- post-implementation candidate re-evaluation;
- residual-defect vs later-phase separation.

If a future slice skips those, it is lower-quality work than Candidate A.

## 16. Current Remaining Math-Hardening Inventory

Candidate A closed one real controller seam. It did not complete Phase C.

Based on the live kernel and the current Phase C notes, the remaining
math-hardening work clusters into three major areas.

### Area 1: evidence and deficit representation

This area covers the kernel's current unresolved-obligation encoding and the
split across challenge, requirement, truth, and invariant evidence surfaces.

Current pressure points:

- evidence algebra inconsistency in `docs/KERNEL_MATH_NOTE.md`;
- remaining string-encoded outward report compatibility at requirement/truth
  boundaries in `cortex/requirements.py:234-243`;
- partially split truth-claim internal versus outward transport in
  `cortex/requirements.py:28-33`, `cortex/requirements.py:98-243`, and
  `cortex/stop_signals.py:272-282`;
- concentrated repair-target derivation at the stop-runtime boundary in
  `cortex/stop_runtime.py:549-621`.

Why it still matters:

- the controller is more honest about change now, but it still reasons over a
  representation that is broader and less canonical than it could be;
- this is the clearest remaining candidate family for deficit/evidence
  simplification.

What "addressed to Cortex standards" means here:

- either the representation is made more canonical and auditable;
- or the current string/object split is explicitly defended as irreducible with
  evidence.

### Area 2: state and object-model structure

This area covers mixed terminal/control encoding and the breadth of the current
outcome transport.

Current pressure points:

- terminal/control meaning split across `session_status`, `recommend_revert`,
  `stop_stage`, with outward derived compatibility fields
  such as `terminate_session` and `proceed`, in `cortex/stop_policy.py:79-85`
  and `cortex/stop_runtime.py:382-393`, `cortex/stop_runtime.py:475-540`;
- omnibus outcome transport in `cortex/stop_runtime.py:47-77`.

Why it still matters:

- some current state distinctions may be real, but the object surface is still
  broader and more distributed than a minimal kernel ideally wants;
- this is one of the two main structural overengineering pressures identified in
  the cycle plan.

What "addressed to Cortex standards" means here:

- either the state/object split is compressed in a way that removes primitives;
- or the current breadth is explicitly shown to be necessary and not merely
  historical accumulation.

### Area 3: heuristic and policy rationalization

This area covers the transparent but hand-set thresholds, weights, and local
special-case branches that still shape control behavior.

Current pressure points:

- graveyard weighting in `cortex/graveyard.py:121-133`;
- retry reason limits and delta-sensitive objective-file-delta suppression
  branch in `cortex/retry.py:15-23` and `cortex/retry.py:96-112`;
- executive recency weighting in `cortex/executive.py:67-74`;
- escalation naming/control seams should stay observation-faithful rather than
  inferring more semantics than the current signatures justify;
- local special-case branches noted in `docs/KERNEL_MATH_NOTE.md`.

Why it still matters:

- these seams are mathematically weaker than the hard truth boundary;
- they are also where symptom-specific accretion can quietly continue.

What "addressed to Cortex standards" means here:

- either the heuristics are sharpened, bounded, and honestly named;
- or some of them are replaced by broader abstractions that actually remove
  local special cases.

### Cross-cutting reading of the remaining work

The remaining work is best understood as:

- `3 major hardening areas`; and
- `2 cross-cutting overengineering pressures` inside them:
  - symptom-specific flags, branches, and local handlers that may reflect a
    smaller missing abstraction;
  - state, evidence, and outcome surfaces that may be broader or more
    distributed than necessary.

Candidate A resolved one real controller-honesty seam. To reach the stricter
solid-foundation threshold in the active plan, the repo still needs these three
areas to be fixed, tightly bounded, or explicitly rejected with evidence.

## 17. What Counts As Failure To Follow The Method

The method has failed if any of these happen:

- a slice is chosen because it is easy to patch, not because it wins the
  comparison standard;
- a new abstraction is added without removing primitives underneath;
- a candidate is called "smaller" without a disappearance story;
- implementation starts before a decision artifact exists;
- hardening review does not re-test the chosen candidate against alternatives;
- closure is granted while the slice still has unresolved defects inside its own
  scope;
- later concerns are ignored rather than explicitly separated;
- the remaining hardening inventory is hand-waved away because one good slice
  already landed;
- a slice is called "Cortex standard" before the remaining major hardening areas
  are fixed, bounded, or explicitly rejected with evidence.

## 18. How To Use This Document

Use this document whenever a new kernel-math slice is being considered.

The required order is:

1. read `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md` for current-cycle law;
2. use `docs/KERNEL_MATH_NOTE.md` to reconstruct the current kernel and candidate
   space;
3. use `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md` if a decision-grade
   comparison already exists;
4. update `docs/KERNEL_MATH_HARDENING_LEDGER.md` with the current repo state,
   remaining inventory, and the next slice's decision trace;
5. apply this method to decide whether the next slice is genuinely the best small
   move;
6. only then allow implementation.

Every slice should leave the ledger with enough information that a later
reviewer can answer:

- what was chosen;
- what lost and why;
- what primitive was supposed to disappear;
- what commands and tests were run;
- what remains open;
- whether the slice closed honestly.

## 19. Bottom Line

The main thing Candidate A proved is not just that one seam could be improved.

It proved that Cortex can harden kernel math without drifting if it insists on:

- first principles before code gravity;
- primitive disappearance before elegance claims;
- comparative elimination before implementation;
- hardening and closure review after implementation;
- stopping only when the slice is complete in its own scope.

That is the method future slices should inherit.
