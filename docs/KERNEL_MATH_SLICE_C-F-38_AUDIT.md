# Kernel Math Slice C-F-38 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-37`.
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
- live code in `cortex/requirements.py`, `cortex/stop_signals.py`, and current
  tests

## 3. Current Grounded Reality

- `observed`: after `C-F-37`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: `TruthClaimsEvaluation.gap_entries` are already typed internally
  and include invalid-shape entries at construction time in
  `cortex/requirements.py:115-137`.
- `observed`: `_truth_claims_gap_entries(...)` still has a fallback that adds
  `__truth_claims__:invalid_shape` from `report["errors"]` when typed entries
  are empty in `cortex/stop_signals.py:248-251`.
- `observed`: current proof already shows `_truth_claims_gap_entries(...)`
  prefers typed entries over wrong string transport in
  `tests/test_stop_signals.py:461-486`.
- `observed`: outward truth/requirement report `gap_entries` still serialize as
  strings in `cortex/requirements.py:217-253`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove reparsing and duplicated derivation
  where canonical typed state already exists
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `observed`: the current-cycle plan still requires clean-boundary
  re-evaluation against whole-kernel elegance, movement toward the intended
  mathematical object, and the humane-executive / hard-enforcement mission
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `inferred`: from the clean `C-F-37` boundary, the next honest move was to
  compare the strongest exact duplicated-deficit seam inside the surviving
  evidence/deficit family rather than widen into outward contract churn.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_11.md`
  - `docs/KERNEL_MATH_SLICE_C-F-38_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - truth-claims report-error invalid-shape fallback
  - outward truth/requirement string `gap_entries` compatibility
- `observed`: selected winner:
  - `Slice C-B-11 — remove truth-claims report-error invalid-shape fallback`
- `observed`: strongest exact reason:
  - it removes the stronger live duplicated internal derivation from the
    truth-claims side of `D_t`, where canonical typed invalid-shape entries
    already exist upstream.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_11.md` now selects
  `C-B-11` from the clean `C-F-37` boundary.
- `observed`: the note chooses the truth-claims invalid-shape fallback seam
  because typed invalid-shape entries are already canonical in
  `TruthClaimsEvaluation.gap_entries`, while `_truth_claims_gap_entries(...)`
  still has a secondary fallback from outward report error strings.
- `observed`: the note leaves implementation for the next slice and states the
  exact primitives expected to disappear plus the abort conditions.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the decision stayed inside the currently winning
  evidence/deficit family rather than reopening family selection.
- `observed`: the winning seam was selected using the current clean-boundary
  rule and the current formalism pressure on duplicated internal derivation
  into `D_t`.
- `inferred`: this is the smallest honest move that turns the `C-F-37` family
  win into one exact implementation seam without drifting into broader outward
  contract churn.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one live exact implementation artifact again.
- `inferred`: the next Phase C move should be implementation of `C-B-11`, not
  another strategy pass, unless new grounded evidence reopens the candidate
  set.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next truth invalid shape slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-38` selects `C-B-11` from the clean `C-F-37`
  boundary.
- `inferred`: this is the right next move for Cortex because it removes a
  live duplicated internal truth-claims invalid-shape derivation while
  preserving outward truth-claims explanation.
