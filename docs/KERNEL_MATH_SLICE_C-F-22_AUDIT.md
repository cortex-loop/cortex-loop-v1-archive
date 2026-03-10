# Kernel Math Slice C-F-22 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-21`.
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
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_21.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: after `C-F-21`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the winning family is now `evidence / deficit representation`
  from `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_21.md:185-254`.
- `observed`: `build_objective_gap_signature(...)` still accepts
  `missing_challenge_coverage` as a separate internal deficit input in
  `cortex/stop_signals.py:58-69`.
- `observed`: `_challenge_gap_entries(...)` already prefers structured
  challenge diagnostic `gap_entries` and only falls back to the boolean when
  diagnostics yield no entries in `cortex/stop_signals.py:227-231`.
- `observed`: the current missing/invalid challenge helper paths already emit
  structured diagnostic `gap_entries` in `cortex/challenges.py:139-160`.
- `observed`: the local boolean still remains necessary for the hard verdict law
  in `cortex/stop_policy.py:13-55`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove parallel deficit-representation paths
  where possible (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from the clean `C-F-21` boundary, the next honest move was to
  choose one exact evidence seam that removes duplicated challenge deficit
  transport without weakening either humane diagnostics or strict challenge
  gating.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_7.md`
  - `docs/KERNEL_MATH_SLICE_C-F-22_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives expected to disappear:
  - internal `missing_challenge_coverage` transport into
    `build_objective_gap_signature(...)`
  - boolean fallback branch inside `_challenge_gap_entries(...)`
- `observed`: invariants that could not move:
  - local `missing_challenge_coverage` boolean for the hard verdict law
  - outward `challenge_coverage_missing`
  - outward `challenge_diagnostics`
  - missing vs `invalid_shape` challenge taxonomy
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - removing diagnostic string reparsing in `_challenge_gap_entries(...)`
    before a bounded typed no-report replacement exists.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_7.md` now compares:
  - internal `missing_challenge_coverage` transport removal from
    objective-gap assembly;
  - challenge-diagnostic gap reparse removal inside `_challenge_gap_entries(...)`.
- `observed`: the note selects `C-B-7` because the current repo already
  carries structured challenge diagnostic `gap_entries` for missing/invalid
  no-report cases, so the boolean is now parallel deficit input for
  objective-gap assembly rather than an irreducible part of `D_t`.
- `observed`: the note rejects the diagnostic-reparse-removal candidate because
  the repo does not yet have a bounded typed replacement for those same
  no-report cases.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the decision stayed inside the winning evidence family selected by
  `C-F-21`.
- `observed`: the selected seam names one exact primitive disappearance and one
  exact losing nearby alternative rather than reopening broad strategy.
- `inferred`: this is the smallest honest move that converts the family-level
  win into one concrete implementation target centered on explicit `D_t`.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one live exact implementation artifact again.
- `inferred`: the next Phase C move should now be implementation of `C-B-7`,
  not another family-level comparison, unless a new grounded comparison reopens
  the candidate set.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next challenge deficit slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-22` converts the `C-F-21` family win into one exact
  evidence/deficit implementation artifact: `C-B-7`.
- `inferred`: this is the right next move for Cortex because it removes a real
  parallel challenge deficit input, advances the kernel toward more explicit
  `D_t`, and keeps both humane challenge explanation and hard challenge-gate
  truth central.
