# Kernel Math Slice C-F-34 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-33`.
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
- live code in `cortex/challenges.py`, `cortex/stop_signals.py`,
  `cortex/stop_runtime.py`, `cortex/requirements.py`, and current tests

## 3. Current Grounded Reality

- `observed`: after `C-F-33`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: `ChallengeReport.gap_entries` are already canonical typed entries
  on the report-present path in `cortex/challenges.py:126-136`.
- `observed`: `_challenge_gap_entries(...)` still carries a report-present
  fallback that recomputes challenge deficits from `missing_categories`,
  `unverified_categories`, and `uncheckable_categories` when
  `challenge_report.gap_entries` is empty in `cortex/stop_signals.py:226-239`.
- `observed`: `TruthClaimsEvaluation.gap_entries` are already typed internally,
  but `_truth_claims_gap_entries(...)` still has a narrower invalid-shape
  fallback from `report["errors"]` in `cortex/stop_signals.py:254-264`.
- `observed`: outward requirement/truth string `gap_entries` compatibility
  remains in `cortex/requirements.py:217-250`.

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
- `inferred`: from the clean `C-F-33` boundary, the next honest move was to
  compare the strongest exact duplicated-deficit seams inside the surviving
  evidence/deficit family rather than widening into broader redesign.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_10.md`
  - `docs/KERNEL_MATH_SLICE_C-F-34_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared exact candidates:
  - report-present challenge gap fallback derivation
  - truth-claims report-error invalid-shape fallback
- `observed`: selected winner:
  - `Slice C-B-10 — remove report-present challenge gap fallback derivation`
- `observed`: strongest exact reason:
  - it removes the stronger live duplicated derivation from the challenge side
    of `D_t`, where canonical typed report entries already exist.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_10.md` now selects
  `C-B-10` from the clean `C-F-33` boundary.
- `observed`: the note chooses the report-present challenge fallback seam
  because `ChallengeReport.gap_entries` are already canonical, while the
  surviving `_challenge_gap_entries(...)` category-based fallback remains a
  stronger duplicated derivation than the narrower truth-claims invalid-shape
  fallback.
- `observed`: the note leaves implementation for the next slice and states the
  exact primitives expected to disappear plus the abort conditions.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the decision stayed inside the currently winning
  evidence/deficit family rather than reopening family selection.
- `observed`: the winning seam was selected using the current clean-boundary
  rule and the current formalism pressure on duplicated derivation into `D_t`.
- `inferred`: this is the smallest honest move that turns the `C-F-33` family
  win into one exact implementation seam without drifting into broader
  challenge redesign or outward contract churn.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one live exact implementation artifact again.
- `inferred`: the next Phase C move should be implementation of `C-B-10`, not
  another strategy pass, unless new grounded evidence reopens the candidate
  set.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next report gap slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-34` selects `C-B-10` from the clean `C-F-33`
  boundary.
- `inferred`: this is the right next move for Cortex because it removes the
  stronger live duplicated derivation from the challenge side of `D_t` while
  preserving humane outward challenge explanation.
