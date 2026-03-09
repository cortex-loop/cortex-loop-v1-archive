# Kernel Math Slice C-F-1 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass started from a clean tree on the manual branch.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/CORTEX_REALIZATION_MODEL.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- live code in `cortex/stop_policy.py`, `cortex/stop_signals.py`, and
  `cortex/stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: the campaign-level judgment is now "strong, but not yet elegant
  enough," and it explicitly says the next move should be answered in writing
  before more implementation momentum takes over
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:198-344`).
- `observed`: the live kernel is now richer than the old boolean
  equality/inequality controller:
  - unresolved obligations are normalized into typed signatures in
    `cortex/stop_signals.py:58-96`
  - the live relation is `identical`, `reduced`, `expanded`, or `substituted`
    in `cortex/stop_signals.py:99-118`
  - the bounded action set remains `repair`, `reorient`, `halt`, or no further
    control action in `cortex/stop_policy.py:106-118`
- `observed`: the main remaining elegance gap is now structural:
  - broad mixed `StopPathOutcome` transport in `cortex/stop_runtime.py:49-72`
  - remaining encoded gap-entry boundaries in
    `cortex/requirements.py:235-245` and `cortex/stop_signals.py:274-291`
  - transparent but hand-set heuristics in `cortex/retry.py:15-21`,
    `cortex/graveyard.py:121-133`, and `cortex/stop_runtime.py:259-263`

## 4. First-Principles Framing

- `observed`: Cortex is still an enforcement loop at the boundary of completion
  and the verdict is mechanical (`SOUL.md:45-47`).
- `observed`: the kernel must remain small and load-bearing boundaries must stay
  intact (`SOUL.md:69-77`).
- `observed`: the minimum assisted runtime remains bounded to one normal attempt
  and one corrective attempt before truthful stuck or clean halt
  (`docs/ALPHA_RELEASE_PLAN.md:531-548`).
- `inferred`: the smallest honest next move is not another implementation
  micro-slice by momentum. It is to define the target mathematical object
  clearly enough that later slices can be judged against it.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - `docs/KERNEL_MATH_SLICE_C-F-1_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: this is a docs-only design slice, not a runtime or release slice.
- `observed`: no live code primitive is removed in this slice by design.
- `observed`: primitives now explicitly expected to disappear in later winning
  slices if the formalism is right:
  - broad mixed outcome transport not part of the irreducible kernel state
  - overlapping terminal/control compatibility projections
  - remaining encoded gap-entry transport where explicit typed deficit state
    should be primary
- `observed`: invariants that must not move:
  - hard verdict law in `cortex/stop_policy.py:13-79`
  - bounded action set in `cortex/stop_policy.py:106-118`
  - no planner-shell or runtime philosophy drift
- `observed`: strongest nearby alternative that lost:
  - opening another code micro-slice first, because the campaign rebaseline had
    already identified missing target-formalism clarity as the current blocker
    to honest next-slice selection.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md` now defines the
  bounded target object as an extended finite-state controller over explicit
  completion deficits.
- `observed`: the note separates:
  - observations `E_t`
  - hard boundary verdict `B_t`
  - explicit deficit state `D_t`
  - minimal memory `M_t`
  - deficit-change relation `rho_t`
  - bounded control action `a_t`
- `observed`: the note explicitly rejects scalar scoring, plain-FSM
  oversimplification, planner-shell drift, black-box truth policy, and theory
  layers that delete nothing.
- `observed`: the hardening ledger now records this design slice so later
  reviewers can see why implementation paused for bounded formalism grounding.

## 7. Hardening Review

- `observed`: the note is grounded in live code rather than stale pre-H2
  passages.
- `observed`: it does not claim the ideal formalism is already implemented.
- `observed`: it does not widen the product, relax the truth boundary, or claim
  a scalar benchmark model the repo does not have.
- `inferred`: this slice removes one form of campaign risk: continuing by local
  cleanup momentum without an explicit target object.

## 8. Closure Review

- `observed`: the branch is still at a clean slice boundary after this pass.
- `observed`: the next code slice should now be chosen against the explicit
  `B_t` / `D_t` / `M_t` target rather than against local convenience.
- `observed`: no realization-model score change is justified by this slice,
  because it changes only documentation/design grounding, not runtime behavior.
- `inferred`: the most likely next real winners remain bounded state/object-model
  compression or evidence/deficit representation, but that still requires a
  fresh exact seam decision after this pass.

## 9. Verification Commands

- `git status --short --branch`
- `git rev-parse --short HEAD`
- `python3 scripts/repo_workflow.py finalize --message "docs: define ideal kernel formalism target"`

## 10. Final Verdict

- `observed`: Slice C-F-1 is a bounded design-grounding pass that makes the
  target mathematical object explicit without pretending the repo has already
  reached it.
- `inferred`: this is the smallest honest move before further Phase C
  implementation, because it converts a campaign-level open question into an
  auditable target for later primitive-disappearance slices.
