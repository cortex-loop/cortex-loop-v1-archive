# Kernel-First Pre-Critique Program

Date: 2026-03-11

## 1. Purpose

This note is the active governing kernel program after the Phase C closure result
and the later post-closure sync.

It exists to answer four bounded questions:

- what goal now governs kernel work;
- which authority surfaces are active versus historical;
- which formerly deferred residuals are active obligations again;
- which items still remain honestly deferred even under the stricter goal.

This note is not:

- a claim that `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md` was false;
- a claim that `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` was dishonest under
  its old goal;
- a release-plan re-entry note;
- permission to publish or reconcile by momentum.

## 2. Historical Truth Preserved

- `observed`: `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md` records a passing Phase C
  closure audit under the old threshold.
- `observed`: `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` records the honest
  immediate post-closure governance disposition under that same old goal.
- `observed`: both remain true as historical statements about the old governing
  objective.
- `inferred`: they no longer define the active kernel program because the goal is
  no longer "good enough for this cycle plus explicit defer."

## 3. New Governing Objective

The governing objective is now:

- push the kernel as far toward the ideal kernel state as the live code can
  honestly support before outside critique;
- minimize deferred structural, semantic-compression, and theorem debt instead of
  deferring those by default;
- keep humane executive support and shipped adapter behavior visibly downstream of
  the same kernel-owned truth;
- reject elegance theater: no fake `K_t` / `O_t` carriers, no broad rewrites, and
  no claims the code has not earned.

Release is therefore parked and subordinate. It is no longer the main question
that organizes kernel work.

## 4. Correct Governing Structure

The correct governing structure is:

- successor kernel-first pre-critique program

Why this wins:

- reopening Phase C would blur historical truth by implying that the old closure
  threshold was false rather than merely superseded;
- keeping `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` as the active guide
  would silently preserve the old "later-cycle or non-blocking by default"
  standard even though that is now rejected;
- defaulting to release-plan re-entry would make the parked release question
  govern the branch again before the kernel has been pushed as far as honestly
  possible.

Active governing authority for this program:

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`

Historical or parked supporting authority:

- `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md`
- `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`

## 5. Reactivated Obligations

### 5.1 Formal-Proof / Theorem Debt

These are active again:

- hard-fact sufficiency;
- deficit soundness / canonicality;
- memory sufficiency for bounded control;
- projection conservativity;
- adapter-preservation proof pressure at theorem level.

These are no longer accepted as later-cycle by default because outside critique
of the real kernel should see either stronger proof progress, sharper theorem
formulations with live failure boundaries, or an explicit reason a theorem target
cannot yet move.

### 5.2 Semantic Compression Debt

These are active again:

- pressure toward one more explicit `K_t` reading rather than a split across only
  `kernel_state`, `transition`, and bounded claims;
- pressure to decide how far the returned stop boundary can honestly move toward a
  smaller canonical semantic kernel object;
- pressure on the remaining `O_t` story where projection/output semantics are
  still structurally broader than they need to be.

These are active because outside critique of the real kernel still benefits from
one smaller, more explicit kernel object if that object can be earned honestly
from live code rather than coined in prose.

### 5.3 Evidence / Output Packaging Debt

This bucket is selectively active again:

- broad `StopPathEvidence` bundles are active obligations where they blur the
  boundary between canonical kernel meaning and evidence/witness transport;
- string-encoded outward compatibility surfaces are active obligations where they
  obscure typed deficit continuity or projection conservativity;
- outward packaging that is only formatting and does not hide claim-bearing
  meaning is not an automatic target.

This bucket is reactivated because outside critique should be able to see the
real `K/E/C/O` partition without treating bridge-shaped packaging as the kernel.

## 6. Still-Deferred Items

These still remain honestly deferred even under the new goal:

- release / publish / reconcile integration debt:
  release is parked and subordinate, so version/tag/changelog reconciliation is
  not the governing kernel question yet;
- adapter redesign:
  the active requirement is stronger preservation/projection proof, not a new
  adapter object model or a second semantic kernel in bridges;
- host-envelope or runtime-expansion work:
  subprocess, bridge-host, or broader runtime-shaping work remains outside the
  kernel program unless it changes `H_t`, `D_t`, `S_t`, `M_t`, `R_t`, `A_t`,
  `C_t`, or the honesty of `Omega(C_t, E_t)`;
- broad rewrite pressure:
  any move that does not remove a live primitive or tighten a real theorem/proof
  surface stays deferred even if it sounds more elegant in prose;
- first-class `O_t` packaging by default:
  a stored or returned `O_t` object remains deferred unless the current
  projection path stops being honestly explainable as `Omega(C_t, E_t)`.

## 7. What Should Not Happen Next

Do not:

- default back to release-plan re-entry;
- keep citing later-cycle/non-blocking language from
  `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` as if it were still governing;
- reopen Phase C as if `C-F-74` had been false;
- publish or reconcile by momentum;
- widen into evidence redesign, adapter redesign, or a broad kernel rewrite
  without a bounded dominant reason from live code.

## 8. Program Success Condition

This program succeeds when the repo can honestly say:

- the strongest remaining structural and theorem debt has been pushed materially
  further than the old Phase C threshold required;
- whatever still remains deferred is deferred by explicit technical reason rather
  than by cycle timing or post-closure inertia;
- humane and adapter-facing outputs are still visibly projection from the same
  kernel-owned truth the formal notes describe.
