# Kernel Math Slice C-F-32 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-31`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_31.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `cortex/challenges.py`, and `cortex_ops_cli/openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-31`, the branch remained at a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the winning family is now `state / object-model structure` from
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_31.md:176-247`.
- `observed`: `StopPathOutcome` still carries `warnings` in
  `cortex/stop_runtime.py:49-61`.
- `observed`: `run(...)` still accumulates warnings from stop-contract,
  challenge, requirement, truth, invariant, and loop/objective-gap facts in
  `cortex/stop_runtime.py:105-175` and `cortex/stop_runtime.py:330-340`.
- `observed`: `core.on_stop(...)` still returns warnings only by reading
  `stop_outcome.warnings` in `cortex/core.py:439-447`.
- `observed`: the no-report `challenge_diagnostics` fallback still carries
  humane explanatory text and payload detail in
  `cortex/stop_runtime.py:127-175` and `cortex/challenges.py:139-159`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove broad mixed transport and overlapping
  projections not truly part of that state
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from the clean `C-F-31` boundary, the next honest move was to
  choose one exact stop-object primitive that is now a stored outward
  consequence rather than a primary state carrier.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_23.md`
  - `docs/KERNEL_MATH_SLICE_C-F-32_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared candidates:
  - remove `StopPathOutcome.warnings` transport
  - remove the no-report `challenge_diagnostics` fallback transport
- `observed`: selected winner:
  - `Slice C-S-23 — remove StopPathOutcome.warnings transport`
- `observed`: strongest exact reason:
  - `warnings` are now a pure outward messaging transport built from already
    carried inputs, while no-report `challenge_diagnostics` still carries
    bounded humane evidence and payload-shape detail.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_23.md` now compares
  the two live exact candidates inside the winning `state / object-model
  structure` family.
- `observed`: the note selects `C-S-23` because warning transport survives only
  to leave `run(...)` and be returned by `core.on_stop(...)`, so it is not
  part of irreducible stop-time state.
- `observed`: the note rejects the no-report `challenge_diagnostics` candidate
  because that path still owns humane explanatory evidence and invalid-shape
  payload detail.

## 7. Hardening Review

- `observed`: this slice changes no runtime code, no product behavior, and no
  realization scores.
- `observed`: the selected seam names one exact primitive disappearance and one
  exact losing nearby alternative rather than reopening broad strategy.
- `inferred`: this is the smallest honest move that converts the family-level
  state/object win into one concrete implementation target centered on a stored
  outward consequence rather than another broad redesign.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one live exact implementation artifact again.
- `inferred`: the next Phase C move should now be implementation of `C-S-23`,
  not another family-level comparison, unless a new grounded comparison
  reopens the candidate set.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next warning transport slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-32` converts the `C-F-31` family win into one exact
  state/object implementation artifact: `C-S-23`.
- `inferred`: this is the right next move for Cortex because it removes a live
  outward-consequence transport seam, advances the kernel toward more explicit
  `B_t`, `D_t`, and `M_t`, and keeps humane outward warning behavior intact.
