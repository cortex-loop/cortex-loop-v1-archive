# Kernel Math Slice C-F-9 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103` after this slice).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-S-16`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: after `C-S-16`, the ledger explicitly returned the branch to a
  clean slice boundary with no live next-slice artifact yet
  (`docs/KERNEL_MATH_HARDENING_LEDGER.md:91-95` before this slice).
- `observed`: the campaign rebaseline now warns that more tiny removals could
  become "next available cleanup" rather than the best small solution
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:248-266`).
- `observed`: the campaign rebaseline also says the next move should come from a
  fresh candidate selection rather than implementation momentum
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`).
- `observed`: `AGENTS.md` still enforced minify/mission/niche discipline, but
  did not yet name `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md` or
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md` as active Phase C authority, and
  did not yet explicitly require clean-boundary strategy reopening.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a local cleanup contest
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:30-40`, `SOUL.md:29-47`).
- `observed`: the minimum assisted runtime is still bounded and should not drift
  into planner or repeated-retry behavior
  (`docs/ALPHA_RELEASE_PLAN.md:531-548`).
- `observed`: the ideal formalism says later slices should move the kernel
  toward explicit `B_t`, `D_t`, and `M_t`, and reject theory layers that delete
  nothing (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:333-379`).
- `inferred`: once the branch reached this clean-boundary point, the missing
  control surface was no longer another next-slice note. It was an explicit
  repo-level instruction that Phase C work must be re-evaluated against product
  mission and mathematical form before more implementation.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `AGENTS.md`
  - `docs/KERNEL_MATH_SLICE_C-F-9_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - strategy drift that treats consumed initial-slice decisions as standing
    permission to keep exhausting local candidates by momentum
- `observed`: invariants that could not move:
  - Cortex remains one humane executive-layer product
  - hard completion-boundary enforcement remains canonical
  - bounded assisted runtime shape remains unchanged
  - no runtime/product behavior changes
  - no realization-model score changes
- `observed`: strongest nearby alternative that lost:
  - skipping governance updates and proceeding straight to another candidate
    note, because the repo-level strategy guard was the missing seam.

## 6. Implementation

- `observed`: `AGENTS.md` now names
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md` and
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md` as active Phase C authority in
  `AGENTS.md:45-51`.
- `observed`: `AGENTS.md` now adds a `Kernel-Math Strategy Guard` in
  `AGENTS.md:59-66` that:
  - rejects continuing by momentum after a clean slice boundary;
  - requires Phase C candidate reopening at each clean boundary;
  - keeps Cortex's humane-executive / enforcement mission central;
  - requires slices to improve explicit, minimal, robust kernel form;
  - prefers moves toward `B_t`, `D_t`, and `M_t`.
- `observed`: the ledger now records this strategy reorientation slice and keeps
  the branch at a clean boundary with no live next-slice artifact in
  `docs/KERNEL_MATH_HARDENING_LEDGER.md`.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the slice is repo-governance-specific rather than generic process
  expansion, because it only narrows how future Phase C work may proceed.
- `inferred`: this is the smallest honest move that makes the new product/math
  standard explicit at the repo contract level before more implementation.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: no new next-slice candidate has been selected yet.
- `inferred`: the next Phase C move should now be a fresh remaining-areas
  comparison performed under the stronger `AGENTS.md` guard rather than another
  momentum-driven micro-slice.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reorient phase c strategy guard"`

## 10. Final Verdict

- `observed`: Slice C-F-9 updates the repo-level Phase C operating contract so
  future kernel-math work is judged against Cortex's product mission and the
  explicit ideal formalism rather than local candidate exhaustion.
- `inferred`: this is the right precondition for the next Phase C decision
  because the branch is now at the point where strategy quality matters more
  than finding the next removable field.
