# Kernel Math Slice C-F-40 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-39`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/requirements.py`, `cortex/invariants.py`, `cortex/core.py`, and
  current tests

## 3. Current Grounded Reality

- `observed`: after `C-F-39`, the branch remained at a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: `RequirementAuditEvaluation.details` still rides through the
  stop object after requirement gap extraction, even though the post-run code
  only reads `details.get("ok")` in `cortex/stop_runtime.py:397-398`.
- `observed`: requirement gap truth already enters `objective_gap_signature`
  from typed `details["gap_entries"]` before the outcome is returned in
  `cortex/stop_signals.py:233-239`.
- `observed`: outward requirement report truth already exists in
  `RequirementAuditEvaluation.report` at `cortex/requirements.py:246-253`.
- `observed`: by contrast, `invariant_report` still owns outward report,
  warning, executive, and policy inputs in
  `cortex/stop_runtime.py:349-366`, `cortex/stop_runtime.py:498`,
  `cortex/stop_runtime.py:677-678`, `cortex/stop_runtime.py:771-779`, and
  `cortex/core.py:393-415`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove mixed transport that no longer belongs
  to the stop-time kernel object
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from the clean `C-F-39` boundary, the next honest move was to
  compare the strongest exact redundant state transports inside the surviving
  state/object family rather than widen into report redesign.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_25.md`
  - `docs/KERNEL_MATH_SLICE_C-F-40_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - post-run `RequirementAuditEvaluation.details` transport
  - `StopPathOutcome.invariant_report` transport
- `observed`: selected winner:
  - `Slice C-S-25 — remove post-run RequirementAuditEvaluation.details transport`
- `observed`: strongest exact reason:
  - after requirement gap extraction, `details` no longer carry unique
    stop-time kernel truth, while `invariant_report` still owns live humane and
    policy behavior.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_25.md` now selects
  `C-S-25` from the clean `C-F-39` boundary.
- `observed`: the note leaves implementation for the next slice and states the
  exact primitives expected to disappear plus the abort conditions.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the winning seam stays inside the currently winning
  state/object family rather than reopening family selection.
- `inferred`: this is the smallest honest move that turns the `C-F-39` family
  win into one exact implementation seam without drifting into broader report
  redesign.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one live exact implementation artifact again.
- `inferred`: the next Phase C move should be implementation of `C-S-25`, not
  another strategy pass, unless new grounded evidence reopens the candidate
  set.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next requirement details slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-40` selects `C-S-25` from the clean `C-F-39`
  boundary.
- `inferred`: this is the right next move because it removes a clearly
  redundant nested transport from the stop-time object without weakening
  outward requirement explanation.
