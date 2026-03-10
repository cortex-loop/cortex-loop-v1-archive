# Kernel Math Slice C-F-24 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-23`.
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
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_23.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: after `C-F-23`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the winning family is now `state / object-model structure`
  from `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_23.md:179-246`.
- `observed`: `recommend_revert` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:58` even though it is already defined by the bounded
  verdict law in `cortex/stop_policy.py:64-79`.
- `observed`: after `run(...)`, the stored field is consumed only in outward
  metadata/response projection and bridge forwarding
  (`cortex/stop_runtime.py:445-449`,
  `cortex/stop_runtime.py:519-523`,
  `cortex_ops_cli/openai_app_server_bridge.py:43-60`).
- `observed`: `challenge_diagnostics` still carries distinct humane explanatory
  evidence to outward responses, repair targets, and assisted prompts in
  `cortex/stop_runtime.py:395`, `cortex/stop_runtime.py:482`,
  `cortex/stop_runtime.py:698-755`, and
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove broad mixed transport and overlapping
  projections not truly part of that state
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from the clean `C-F-23` boundary, the next honest move was to
  distinguish a surviving overlapping control projection from a still-needed
  rich evidence transport.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_21.md`
  - `docs/KERNEL_MATH_SLICE_C-F-24_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared candidates:
  - internal `StopPathOutcome.recommend_revert` transport removal
  - internal `StopPathOutcome.challenge_diagnostics` transport removal
- `observed`: selected winner:
  - `Slice C-S-21 — internal StopPathOutcome.recommend_revert transport removal`
- `observed`: strongest nearby alternative that lost:
  - `challenge_diagnostics`, because it still carries humane explanatory
    evidence the product actively uses and has not replaced.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_21.md` now compares:
  - internal `recommend_revert` transport removal;
  - internal `challenge_diagnostics` transport removal.
- `observed`: the note selects `C-S-21` because `recommend_revert` is already a
  bounded verdict consequence downstream of canonical stop inputs and current
  hook configuration, while `challenge_diagnostics` is not.
- `observed`: the note leaves implementation for the next slice and explicitly
  preserves outward `recommend_revert`, `proceed`, `feedback_mode`, and
  `terminate_session` behavior.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the decision stayed inside the winning state/object family
  selected by `C-F-23`.
- `observed`: the selected seam names one exact primitive disappearance and one
  exact losing nearby alternative rather than reopening broad strategy.
- `inferred`: this is the smallest honest move that converts the family-level
  win into one concrete implementation target centered on whole-kernel
  elegance.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one live exact implementation artifact again.
- `inferred`: the next Phase C move should now be implementation of `C-S-21`,
  not another family-level comparison, unless a new grounded comparison reopens
  the candidate set.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next revert slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-24` converts the `C-F-23` family win into one exact
  state/object implementation artifact: `C-S-21`.
- `inferred`: this is the right next move for Cortex because it removes a real
  overlapping control projection, advances the kernel toward explicit `B_t`,
  `D_t`, and `M_t`, and keeps humane explanatory evidence intact.
