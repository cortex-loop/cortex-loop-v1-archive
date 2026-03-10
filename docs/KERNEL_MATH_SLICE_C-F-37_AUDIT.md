# Kernel Math Slice C-F-37 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-S-24`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_SLICE_C_S_24_AUDIT.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/requirements.py`, `cortex/retry.py`, and `cortex/graveyard.py`

## 3. Current Grounded Reality

- `observed`: `C-S-24` is landed and the branch is back at a clean slice
  boundary.
- `observed`: `StopPathOutcome` is leaner after `C-S-24`, but the strongest
  nearby remaining state/object candidate now leans toward `challenge_report`,
  which still carries report-present humane evidence and response/executive
  inputs.
- `observed`: the strongest nearby evidence-family seams are still the
  truth-claims invalid-shape fallback, outward truth/requirement
  string-encoded `gap_entries`, and the still-heterogeneous `objective_gap_signature`
  assembly path.
- `inferred`: from this boundary, the strongest next move has shifted back to
  `D_t`, not another stop-object seam by default.

## 4. First-Principles Framing

- `observed`: the target formal object remains explicit `X_t = (B_t, D_t, M_t)`
  in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: clean boundaries must reopen candidate comparison rather than
  continue by momentum (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `observed`: the comparison must distinguish kernel truth from host-envelope
  truth (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`).
- `inferred`: the next family winner should be the one that most improves the
  kernel as a whole without broadening into challenge-report redesign or
  heuristic tuning.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_37.md`
  - `docs/KERNEL_MATH_SLICE_C-F-37_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: selected family:
  - `evidence / deficit representation`
- `observed`: strongest losing family:
  - `state / object-model structure`, because the nearest surviving exact
    candidate is now less clearly redundant than the strongest remaining
    evidence seams.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_37.md` now
  records the clean-boundary comparison after `C-S-24`.
- `observed`: the note selects `evidence / deficit representation` as the next
  family-level winner from this boundary.

## 7. Hardening Review

- `observed`: this slice did not change the kernel, so no realization-model
  score change is justified.
- `inferred`: the comparison is now more honest than continuing to delete the
  next visible stop-object field by momentum.

## 8. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-c-s-24 family comparison"`

## 9. Final Verdict

- `observed`: `C-F-37` reopens the remaining-family comparison from the clean
  `C-S-24` boundary and selects `evidence / deficit representation` as the
  winning family-level next move.
- `observed`: the branch remains at a clean slice boundary and no live exact
  implementation artifact is selected yet.
