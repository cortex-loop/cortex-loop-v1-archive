# Kernel Math Slice C-F-26 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-25`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_25.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/challenges.py`, `cortex/stop_signals.py`,
  `cortex/stop_runtime.py`, and `cortex/requirements.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-25`, the branch remained at a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the winning family is now `evidence / deficit representation`
  from `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_25.md:182-239`.
- `observed`: `ChallengeReport.gap_entries` are already typed internally and
  boundary-serialized in `cortex/challenges.py:37-50`.
- `observed`: challenge diagnostics still use internal string `gap_entries`
  through `encode_gap_entry(...)` in `cortex/challenges.py:147-254`.
- `observed`: `_challenge_gap_entries(...)` still reparses those strings in
  `cortex/stop_signals.py:224-225` and `cortex/stop_signals.py:284-291`.
- `observed`: outward truth/requirement `gap_entries` remain string-encoded in
  `cortex/requirements.py:217-250`, but that is now mostly outward
  compatibility rather than a live internal kernel defect.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove remaining encoded outward compatibility
  and reparsing/duplicated deficit derivation where canonical typed state
  already exists (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from the clean `C-F-25` boundary, the next honest move was to
  choose one exact evidence seam that removes a live internal deficit-reparse
  path rather than spending the slice on weaker outward compatibility churn.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_8.md`
  - `docs/KERNEL_MATH_SLICE_C-F-26_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives expected to disappear:
  - internal string transport for
    `challenge_diagnostics[*]["gap_entries"]`
  - reparsing of those internal strings inside `_diagnostic_gap_entries(...)`
- `observed`: invariants that could not move:
  - outward `challenge_diagnostics[*]["gap_entries"]`
  - outward `challenge_report["gap_entries"]`
  - outward `challenge_coverage_missing`
  - challenge taxonomy
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - outward truth / requirement `gap_entries` compatibility removal, because it
    is now mainly outward contract churn rather than a live internal deficit
    representation seam.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_8.md` now compares:
  - internal typed challenge-diagnostic `gap_entries`;
  - outward truth / requirement `gap_entries` compatibility removal.
- `observed`: the note selects `C-B-8` because the current repo already uses a
  typed internal gap-entry object on the challenge side through
  `ChallengeReport`, while the no-report path still reparses strings only to
  rebuild challenge deficits.
- `observed`: the note rejects the outward compatibility candidate because it
  is weaker against the current whole-kernel elegance and mission standard.

## 7. Hardening Review

- `observed`: this slice changes no runtime code, no product behavior, and no
  realization scores.
- `observed`: the decision stays inside the winning evidence family selected by
  `C-F-25`.
- `observed`: the selected seam names one exact primitive disappearance and one
  exact losing nearby alternative rather than reopening broad strategy.
- `inferred`: this is the smallest honest move that converts the family-level
  win into one concrete implementation target centered on explicit `D_t`.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one live exact implementation artifact again.
- `inferred`: the next Phase C move should now be implementation of `C-B-8`,
  not another family-level comparison, unless a new grounded comparison
  reopens the candidate set.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next typed challenge slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-26` converts the `C-F-25` family win into one exact
  evidence/deficit implementation artifact: `C-B-8`.
- `inferred`: this is the right next move for Cortex because it removes a live
  internal challenge-deficit reparse seam, advances the kernel toward more
  explicit `D_t`, and keeps humane outward challenge explanation intact.
