# Kernel Math Slice C-F-2 Audit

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
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- live code in `cortex/stop_runtime.py`, `cortex/requirements.py`,
  `cortex/stop_signals.py`, `cortex_ops_cli/gemini_hooks.py`, and
  `cortex_ops_cli/openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: the repo now has an explicit ideal target formalism, but it still
  needed one fresh next-slice choice grounded in that target.
- `observed`: the strongest surviving candidate families remained
  state/object-model compression and evidence/deficit representation
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:271-301`).
- `observed`: on the live stop-runtime surface, `repair_targets` are already a
  derived helper output assembled from existing evidence and deficit surfaces in
  `cortex/stop_runtime.py:561-837`, then stored only as transport on
  `StopPathOutcome` in `cortex/stop_runtime.py:351-385`.
- `observed`: the main evidence/deficit competitor is still internal truth-claim
  string gap transport in `cortex/requirements.py:96-231` and reparsing in
  `cortex/stop_signals.py:274-291`.

## 4. First-Principles Framing

- `observed`: the ideal formalism now says later slices should remove fields
  outside explicit `B_t`, `D_t`, and `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:248-340`).
- `observed`: the kernel must stay bounded, evidence-anchored, and free of
  planner drift (`SOUL.md:45-47`, `SOUL.md:69-77`,
  `docs/ALPHA_RELEASE_PLAN.md:531-548`).
- `inferred`: the strongest next slice should therefore be the smallest real
  deletion that moves the live stop object toward the explicit formal target.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_10.md`
  - `docs/KERNEL_MATH_SLICE_C-F-2_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: this is a docs-only decision slice, not an implementation slice.
- `observed`: compared candidates:
  - internal `StopPathOutcome.repair_targets` transport removal
  - internal typed `TruthClaimsEvaluation.report["gap_entries"]`
- `observed`: selected next implementation slice:
  - `Slice C-S-10 — internal StopPathOutcome.repair_targets transport removal`
- `observed`: exact primitive expected to disappear if that slice is real:
  - internal `StopPathOutcome.repair_targets`
- `observed`: invariants that must not move:
  - hard verdict law
  - bounded action set
  - outward `repair_targets` compatibility
  - repair-target taxonomy
  - no broader evidence algebra redesign

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_10.md` now records the
  formalism-grounded candidate comparison and selects `C-S-10`.
- `observed`: the note explains why `repair_targets` wins over the truth-claims
  gap-entry seam at current branch state.
- `observed`: the hardening ledger now records that the repo has moved from
  "fresh decision still needed" to a concrete selected next slice.

## 7. Hardening Review

- `observed`: the winning seam removes a real stored derived field, not just a
  weaker provenance field.
- `observed`: the losing seam remains explicitly alive rather than silently
  discarded.
- `observed`: the decision does not confuse docs/design grounding with runtime
  improvement; no realization change is claimed.
- `inferred`: this is the smallest honest next move because it converts the new
  formalism target into one exact implementation seam.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the next implementation prompt should now implement `C-S-10`, not
  reopen general candidate selection again unless the seam fails its own abort
  conditions.
- `observed`: the truth-claims typed-gap-entry seam remains the strongest backup
  candidate if `C-S-10` proves false or wider than expected.

## 9. Verification Commands

- `git status --short --branch`
- `git rev-parse --short HEAD`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next kernel compression slice"`

## 10. Final Verdict

- `observed`: Slice C-F-2 closes the post-formalism decision gap by selecting
  one exact next implementation seam.
- `inferred`: the repo should now implement `C-S-10` rather than continue
  high-level math discussion by momentum.
