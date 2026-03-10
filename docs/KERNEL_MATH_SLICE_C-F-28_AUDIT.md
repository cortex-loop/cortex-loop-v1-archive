# Kernel Math Slice C-F-28 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-27`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/challenges.py`,
  `cortex/core.py`, `cortex/stop_policy.py`, and
  `cortex_ops_cli/openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-27`, the branch was back at a clean slice boundary
  with no live next-slice artifact selected yet.
- `observed`: the stop-time object still carries `challenge_report` and
  `challenge_diagnostics` together in `cortex/stop_runtime.py:49-61`.
- `observed`: when `challenge_report` exists, `run(...)` still copies
  `challenge_report.diagnostics` into `challenge_diagnostics` in
  `cortex/stop_runtime.py:143-157`.
- `observed`: `challenge_report` already owns internal diagnostics in
  `cortex/challenges.py:27-50`.
- `observed`: when no `challenge_report` exists, `challenge_diagnostics` still
  carries missing/invalid-shape humane evidence in
  `cortex/stop_runtime.py:158-173` and `cortex/challenges.py:139-160`.
- `inferred`: that makes the report-present challenge-diagnostics path a true
  overlapping state/object projection, while the no-report path remains the
  bounded fallback that preserves humane evidence.

## 4. First-Principles Framing

- `observed`: the active plan requires fresh candidate comparison at clean
  boundaries, judged by whole-kernel elegance, movement toward explicit
  `B_t / D_t / M_t`, and product mission fit
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `observed`: Phase C must distinguish kernel truth from host-envelope truth,
  so runtime-envelope cost does not decide the winner here
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).
- `observed`: later slices should remove broad mixed outcome transport and
  overlapping projections that are not actually part of `B_t`, `D_t`, or `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`).
- `inferred`: from this boundary, the smallest honest structural move is to
  choose one overlapping stop-object projection to disappear, not to widen into
  warning algebra or broader evidence redesign.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_22.md`
  - `docs/KERNEL_MATH_SLICE_C-F-28_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared candidates:
  - parallel `challenge_report.diagnostics` transport on
    `StopPathOutcome.challenge_diagnostics`
  - `StopPathOutcome.warnings` transport
- `observed`: selected winner:
  - `Slice C-S-22 — remove parallel challenge_report diagnostics transport`
- `observed`: strongest nearby candidate that lost:
  - `StopPathOutcome.warnings`, because it is a mixed outward messaging surface
    rather than the clearest overlapping state/object projection.

## 6. Hardening Review

- `observed`: the decision stays inside active Phase C authority and does not
  reopen implementation by momentum.
- `observed`: the winning seam is grounded in duplicated live transport, not in
  host-envelope evidence.
- `inferred`: this is the honest clean-boundary move because it identifies a
  stop-object overlap that can disappear without weakening the hard boundary or
  humane outward explanation.

## 7. Closure Review

- `observed`: the branch remains at a clean slice boundary after this docs-only
  pass.
- `observed`: no realization-model score change is justified by this slice,
  because runtime/product behavior did not change.
- `inferred`: the next Phase C move should be implementation of `C-S-22`
  unless new code inspection falsifies the candidate's boundedness.

## 8. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next stop object slice"`

## 9. Final Verdict

- `observed`: from the clean `C-F-27` boundary, `C-S-22` is now the live exact
  state/object implementation target.
- `observed`: the branch remains at a clean slice boundary with one live exact
  implementation artifact selected again.
