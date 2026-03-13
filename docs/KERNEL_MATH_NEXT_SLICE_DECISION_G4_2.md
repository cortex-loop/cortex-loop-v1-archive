# G4-2 Decision: native OpenAI closed-set status

Date: 2026-03-13  
Status: landed decision artifact for Phase 6 / `G4-2`

## Question

Is native OpenAI inside the current closed theorem-backed adapter set, or must it
remain outside that set on current repo truth?

## Decision

Native OpenAI is outside the current closed theorem-backed set.

The current closed theorem-backed set is:

- Gemini native
- OpenAI assisted
- Claude native

Native OpenAI remains outside that set until either:

- a dedicated bounded native OpenAI adapter-preservation theorem lands on the
  stabilized boundary, or
- new committed runtime evidence falsifies the current blocker story.

## Why This Is The Honest Choice

- `docs/ADAPTERS.md:107-112` already classifies OpenAI as `Experimental` because
  the positive strict-close lane is still unstable on the latest stable surface.
- `docs/ADAPTER_VALIDATION.md:223` records the current 2026-03-09 evidence base:
  native OpenAI proves install, wiring, malformed-stop rejection, truthful
  `truth_gap`, approval-blocking, and terminality, but still fails the shared
  positive strict-close lane at the challenge gate.
- `docs/CORTEX_REALIZATION_MODEL.md:238-266` already treats native OpenAI as the
  weakest runtime on this evidence base and says the remaining blocker is
  semantic positive strict close after terminality is proven.
- `docs/ADAPTER_IMPLEMENTATION_DOSSIER.md:3102-3108` already says the remaining
  blocker is positive strict close and keeps native OpenAI in `Experimental`
  status on the same evidence base.
- There is still no dedicated native OpenAI Gap 4 theorem artifact in the repo.

So the honest action is not to theorem-back native OpenAI by narration. The
honest action is to keep it outside the closed theorem-backed set on the current
evidence base.

## Interaction With Public Runtime Truth

No public runtime-status change is required by this decision.

- `docs/ADAPTERS.md`
- `docs/ADAPTER_VALIDATION.md`
- `docs/CORTEX_REALIZATION_MODEL.md`
- `docs/ADAPTER_IMPLEMENTATION_DOSSIER.md`

already agree that native OpenAI remains `Experimental` and blocked on positive
strict close. This decision sharpens the kernel-program closed set; it does not
upgrade native OpenAI or rewrite the public runtime story.

## Phase Result

Phase 6 can now be marked `landed`.

Reason:

- Gemini native, OpenAI assisted, and Claude native are now theorem-backed
  locally on their current bounded bridge surfaces.
- Native OpenAI is now explicitly outside the current closed theorem-backed set.
- The Phase 6 exit condition is therefore earned for the current closed set,
  while native OpenAI remains future work rather than hidden debt inside that
  set.

## What This Does Not Claim

- It does not theorem-back native OpenAI.
- It does not change native OpenAI public status away from `Experimental`.
- It does not raise realization scores or runtime rankings.
- It does not globally close every possible future adapter path.
