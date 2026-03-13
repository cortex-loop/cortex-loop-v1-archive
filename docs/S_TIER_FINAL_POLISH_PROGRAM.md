# S-Tier Final Polish Program

Status: landed closed follow-on authority after completion-guide and post-guide
closeout; no currently active follow-on program remains on current repo truth

Adoption status:

- `FP-0` is landed on `codex/kernel-math-method-hardening`
- `FP-1` is landed on `codex/kernel-math-method-hardening`
- `FP-2` is landed on `codex/kernel-math-method-hardening`
- `FP-3` is landed on `codex/kernel-math-method-hardening`
- `FP-4` is landed on `codex/kernel-math-method-hardening`
- `FP-5` is landed on `codex/kernel-math-method-hardening`
- `FP-6` is landed on `codex/kernel-math-method-hardening`
- `FP-7` is landed on `codex/kernel-math-method-hardening`
- `FP-8` is landed on `codex/kernel-math-method-hardening`
- the blocker-clearing decision after `FP-8` is landed on
  `codex/kernel-math-method-hardening`
- the final-polish program is now complete: no further implementation seam is
  honestly justified on current repo truth

Scope: response-edge minimality, outward compatibility residue reduction,
final-minimal boundary decision, and bounded theorem re-close on the reduced
surface.

Non-goals:

- do not reopen the finished completion guide
- do not reopen the finished post-guide program
- do not widen into new kernel ontology work
- do not widen into native OpenAI promotion work
- do not widen into generic payload cleanup or adapter redesign by momentum
- do not chase minimality past operator truth or theorem-backed adapter needs

## 1. Governing Goal

Make the response edge and surviving boundary smaller, more explicit, and easier
to justify without weakening completion-boundary truth, humane support, or
theorem-backed adapter behavior.

This program exists because the kernel is already explicit, theorem-backed at
the current bounded/local bar, and packet-aligned, but the current docs still
say the boundary is not yet fully final-minimal and that outward compatibility
residue remains.

The mission constraint stays the same:

- the stop path is the product
- the verdict is mechanical
- humane support and adapters remain downstream of the same kernel-owned truth

## 2. Why This Program Is Worth Doing

This program is justified only if it improves one of these:

- the explicitness of the completion boundary
- the trustworthiness of the public stop surface
- the legibility of the kernel/adapter quotient
- the ability of a serious reviewer to see why each surviving field exists

It is not justified merely because the code is cleaner or because a field is
derivable.

The current code already has explicit `H/D/S/M/R/A/C/W` ownership, an explicit
returned `StopPathOutcome(kernel, witness)` shape, and a theorem-backed runtime
set. So the remaining work is elegance pressure, not hidden completion failure.

## 3. Core Rule: Projected Is Not Automatically Residue

Do not treat every projected field as debt.

Projection is part of the model:

- `C_t` is canonical semantic truth
- `Omega(C_t, E_t)` is the outward rendering/witness layer

A projected field is only eligible for deletion if it is one of:

1. Pure compatibility residue
   - it exists for historical/public-shape reasons and is not independently
     required by operators or theorem-backed adapters
2. Redundant public aliasing
   - it restates information already present in a smaller public quotient
3. Derived report decoration
   - it can move fully into witness/report rendering without changing
     claim-bearing meaning

A projected field is not an early deletion candidate if it is still:

- part of the minimal public control quotient
- part of theorem-backed bridge behavior
- the clearest operator-facing explanation of why the session did not close

## 4. Program Success Criteria

This program succeeds only if all of these happen:

1. at least one real outward field or field-family disappears
2. the smaller public stop surface remains truthful and adapter-honest
3. at least one bounded theorem is re-closed or strengthened on the smaller
   surface
4. the final-minimal boundary question is answered more sharply than it is now
5. code, tests, spec, paper, and dossiers tell the same smaller story

This program should stop once no further field can be deleted without either:

- weakening operator truth
- weakening theorem-backed adapter behavior
- reopening kernel ontology rather than finishing the edge

## 5. Decision Gates

Every slice must pass:

`PHI_MINIFY`

- does this remove a real field, branch, derivation path, or compatibility
  primitive?

`PHI_MISSION`

- does this make completion-boundary truth more explicit or more trustworthy?

`PHI_NICHE`

- is this a Cortex-specific response-edge reduction, not generic cleanup?

If any answer is no, cut scope or reject the slice.

## 6. Adapter Safety Gate

Because shipped adapters are part of product truth, no field deletion is
allowed if the field is still load-bearing for the theorem-backed runtime set
unless the same slice also:

- rewrites the consuming bridge/hook path
- re-proves the relevant bounded bridge quotient

For this program, assume the following are high-risk early cuts:

- `proceed`
- `feedback_mode`
- `stop_stage`
- `objective_gap_reason`

Those fields are too close to current hook/bridge behavior to be the first cut.

## 7. Operator-Truth Gate

No early slice should remove a field that is currently the clearest explanation
of why the session blocked unless that explanation is preserved by a smaller
explicit replacement.

In practice, this means:

- do not start with `objective_gap_reason`
- do not start with requirement/truth outward `gap_entries`
- do not start by hollowing out `challenge_report` into something less legible

The outward requirement/truth string wire is already explicitly scoped as
compatibility residue, but it is still the easiest place to over-compress
incorrectly.

## 8. Workstream A - Residue Census And Comparison Artifact

Goal:

- land one explicit decision artifact that classifies every surviving outward
  stop field into one of four classes:
  1. canonical public control/claim quotient that should survive
  2. bridge-required compatibility
  3. operator-required witness/diagnostic surface
  4. pure response-edge residue candidate

Why first:

- the current audit is strong, but it still groups together fields that are
  merely projected with fields that are truly redundant

Required artifact columns:

- current producer
- current consumers
- whether any theorem-backed adapter reads it
- whether any persistence/metadata surface asserts it
- whether it carries canonical control/claim meaning
- whether it is operator-facing witness value only
- whether it is a pure compatibility alias
- deletion risk
- replacement if deleted

Exit condition:

- one ranked deletion order is written and justified from live code and tests
- landed in `docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_1.md`

## 9. Workstream B - First Real Deletion

Landed first target:

- outward `objective_gap_unchanged_attempts` at the response edge

Why `FP-2` was the right first cut:

- it is already projection-only
- it is not part of the theorem-backed bridge quotient on current consumers
- it remains lower-risk than `proceed`, `feedback_mode`, or `stop_stage`
- it is less semantically dangerous than starting with stringified `gap_entries`
- the residue artifact landed in `FP-1` and the implementation slice removed
  the outward field without touching internal memory or bridge quotient logic

What this slice must do:

- remove outward `objective_gap_unchanged_attempts` from response payload and
  close-session metadata
- preserve internal memory/update semantics
- preserve any operator-visible explanation that actually matters
- re-close the affected tests

What this slice must not do:

- do not touch internal `MemoryState`
- do not touch `StopPathTransition.next_memory`
- do not alter loop detection or stop-stage logic

## 10. Workstream C - Theorem Re-Close After First Cut

Landed theorem re-close after the first deletion:

- reduced-surface projection conservativity / hook contract

What `FP-3` re-earned:

- fixed returned `CanonicalClaims`, `ControlAction`, and `StopPathTransition`
  still imply fixed claim-bearing outward stop meaning on the smaller response
  edge
- theorem-backed adapters and shared hook/output contracts keep the same
  bounded control class even when witness-bearing detail changes or a legacy
  caller still carries the removed outward
  `objective_gap_unchanged_attempts` field
- the claim remains bounded/local for the current shared projection family and
  theorem-backed runtime set rather than universal `Omega` closure

Preferred target:

- projection conservativity on the smaller outward stop surface

If that theorem is unaffected or already implied cleanly, then re-close the
exact hook/bridge contract tests that depend on the reduced surface.

Goal:

- prove that the deleted field was truly residue and not hidden claim-bearing
  meaning

Exit condition:

- a serious reviewer can see that the outward surface is smaller and that the
  theorem-backed meaning is unchanged

## 11. Workstream D - Second Deletion Candidate

Landed `FP-4` decision:

1. deleted in `FP-5`: `enforcement_pass`
2. challenge-report context family:
   `active_categories` / `custom_paths` / `config_warnings`
3. metadata challenge summary aliases:
   `challenge_unverified_categories` / `challenge_uncheckable_categories`
4. only later: `proceed`
5. later still: `feedback_mode` / `terminate_session`
6. much later, if ever: requirement/truth outward `gap_entries`

Why `enforcement_pass` is ahead of `proceed`:

- `proceed` is directly useful to current hook bridges
- `enforcement_pass` was the narrowest surviving bridge-read alias over
  completed-session status, while `proceed` remains part of the current
  theorem-backed hook/runtime quotient

How to choose the second cut:

- run the same artifact-based comparison as in Workstream A
- do not choose by intuition alone
- the landed artifact is `docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_4.md`
- that artifact selected `enforcement_pass` as the exact winning next cut, and
  `FP-5` is now landed: `response_payload(...)`,
  `close_session_metadata(...)`, and the OpenAI-assisted bridge no longer
  expose that alias, while the assisted bridge derives completion directly from
  `session_status == "completed"`
- the final-minimal boundary answer and blocker-clearing decision are now both
  landed: no further implementation seam is honestly justified while
  blocker-scoped metadata summary aliases and the still load-bearing
  `proceed` field remain in their current roles

## 12. Workstream E - Report/Witness Residue Reduction

Goal:

- reduce one outward report-expansion family without damaging operator truth

Recommended priority:

- start with challenge-report compatibility context, not requirement/truth
  `gap_entries`

Why:

- challenge-report outward context is visibly reconstructed at the edge
- requirement/truth `gap_entries` are already known over-compression traps
- the current packet already warns against starting there

Candidate families to compare:

- `active_categories`
- `custom_paths`
- `config_warnings`
- derived `ok`
- derived category summary lists

Rule:

- delete only one report-expansion family at a time, and only if
  diagnostics/results still make the remaining report truthful and useful

Landed `FP-6` decision:

- the exact winning next cut is outward `challenge_report["config_warnings"]`
- `custom_paths` and `active_categories` are later deletions, not the next cut
- derived `ok` and `missing_categories` are blocker-scoped because they remain
  behaviorally or persistently load-bearing on the current theorem-backed
  runtime / executive set
- derived `unverified_categories` and `uncheckable_categories` are
  blocker-scoped for now because the current non-executive metadata surface
  still persists them as structured summaries
- the landed artifact is `docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_6.md`

Landed `FP-7` deletion:

- outward `challenge_report["config_warnings"]` is now removed from
  `response_payload(...)`
- the same explanatory content still survives at top-level `warnings`
- no theorem-backed adapter or persistence surface changed behavioral class
- the next honest pressure is now `FP-8`: the final-minimal boundary decision
  artifact

## 13. Workstream F - Final-Minimal Boundary Decision

Goal:

- answer the top-level question honestly:
  is `StopPathOutcome(kernel, witness)` already the smallest honest embodied
  boundary for Cortex’s current mission, or is one stronger exact reduction now
  visible?

Landed `FP-8` judgment:

- `StopPathOutcome(kernel, witness)` remains the smallest honest embodied
  top-level boundary for now
- the current `kernel.action` / `kernel.claims` / `kernel.transition` split
  still earns survival as the smallest honest returned `A_t/C_t/R_t` boundary
- the real remaining reduction pressure is downstream, not top-level:
  blocker-scoped metadata challenge summaries plus still load-bearing
  response-edge control/report fields
- the landed artifact is `docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_8.md`
- no exact next implementation seam is selected from `FP-8`

Landed blocker-clearing judgment after `FP-8`:

- `challenge_unverified_categories` /
  `challenge_uncheckable_categories` remain blocker-scoped because they still
  carry structured non-executive persistence truth with no exact same-surface
  replacement
- challenge `ok` remains blocker-scoped because Gemini native still uses it
  behaviorally and executive persistence still records it
- `missing_categories` remains blocker-scoped because Gemini native still uses
  it behaviorally and it remains the clearest structured challenge-gap summary
- `proceed` remains blocker-scoped because it is still the explicit public
  control bit for the theorem-backed hook/runtime quotient
- the landed artifact is `docs/KERNEL_MATH_NEXT_SLICE_DECISION_FP_BLOCKER.md`
- the honest answer is now "stop here"; no further response-edge deletion is
  justified on current repo truth

Important recommendation:

- do not start here

The current boundary is coherent and explicitly acknowledged as the stabilized
finish-line shape. Touching it before response-edge residue is reduced risks
reopening ontology work rather than finishing elegance work.

What this artifact should decide:

- whether any top-level wrapper/carrying object can actually disappear
- whether any surviving kernel subcarrier is now unjustified
- whether the honest answer is "not yet"

Valid outcomes:

- one stronger exact reduction
- one explicit blocker note saying the current boundary remains the smallest
  honest one for now

Both are acceptable.

## 14. Workstream G - Optional Stronger Theorem Statement

Only after at least one real residue deletion and one theorem re-close should
the architect ask whether one bounded/local theorem can now be strengthened.

Preferred candidate order:

1. projection conservativity on the smaller surface
2. hard-fact sufficiency / verdict law on the smaller public quotient
3. memory/control exactness only if response-edge reduction clarifies it

Rule:

- do not universalize
- strengthen only to the strongest exact embodied statement the live code
  actually supports

## 15. Hard Do-Not List

Do not:

- reopen completion-guide or post-guide closure as if it were hidden unfinished
  work
- use native OpenAI promotion as a reason to delay response-edge reduction
- start with `proceed`, `feedback_mode`, `stop_stage`, or `objective_gap_reason`
- start with outward requirement/truth `gap_entries`
- rename wrappers and call that compression
- delete fields faster than you can re-prove the bridge quotient
- trade away operator truth for elegance theater

## 16. Recommended Slice Order

1. `FP-0` - create this program note and keep previous programs closed
2. `FP-1` - residue census / ranking artifact
3. `FP-2` - delete outward `objective_gap_unchanged_attempts`
4. `FP-3` - re-close projection conservativity / hook contract on the reduced
   surface
5. `FP-4` - second residue comparison: prefer `enforcement_pass` over `proceed`
6. `FP-5` - delete outward `enforcement_pass`
7. `FP-6` - compare one challenge-report context reduction seam
8. `FP-7` - delete outward `challenge_report["config_warnings"]`
9. `FP-8` - final-minimal boundary decision artifact
10. clear the `FP-8` blocker with one exact downstream comparison artifact
11. if that artifact says the remaining survivors are still justified, stop the
    program there

## 17. Definition Of Done

This final polish program is done when all of these are true:

- at least one outward residue field is gone
- at least one second residue family is either removed or blocker-scoped
- the reduced outward surface is theorem- and adapter-honest
- the top-level boundary question has a sharper answer than "future work
  pressure"
- the remaining fields are either:
  - canonical public control/claim quotient
  - operator-needed witness
  - clearly justified compatibility that survived explicit scrutiny

At that point, Cortex should be able to say not just "guide-complete" or
"post-guide complete," but "final-polished to the smallest response-edge
surface currently justified by the mission."

That bar is now met on `codex/kernel-math-method-hardening`.

## 18. Bottom-Line Recommendation

Recommended direction:

- keep pushing only if the target is stricter-than-current S-tier elegance
- do not reopen kernel discovery
- start a new narrow response-edge minimality program
- make the first implementation slice outward
  `objective_gap_unchanged_attempts`, not `gap_entries`, not `proceed`, and not
  wrapper renaming
- treat the now-deleted `enforcement_pass` alias as proof that response-edge
  reduction should continue only where the bridge/runtime quotient can be
  re-expressed directly from surviving canonical sources
- keep `proceed` behind the challenge-report context family because it remains
  behaviorally load-bearing for the theorem-backed hook/runtime set
- treat the landed blocker-clearing decision as the current stop signal: the
  edge has now shrunk enough that no further response-edge deletion is
  justified on current repo truth

This is the smallest program that improves Cortex by the repo’s own standards,
preserves the mission, and respects the theorem-backed adapter set.
