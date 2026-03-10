# Kernel Math Slice C-S-12 Audit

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
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_12.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`, and
  `cortex/core_helpers.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_12.md:66-115`
  identified one remaining stored stop-object provenance field:
  internal `StopPathOutcome.git_snapshot`.
- `observed`: the decision note required preserving outward metadata
  `git_snapshot` while deleting the internal field and rejecting the slice if
  that preservation required extra git probes or broader transport drift
  (`docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_12.md:150-186`).
- `observed`: the baseline snapshot already existed in persisted session
  metadata from SessionStart or auto-start in `cortex/core.py:125-130` and
  `cortex/core.py:580-581`, so the main implementation question was whether the
  metadata field could be re-derived honestly at the boundary.

## 4. First-Principles Framing

- `observed`: the ideal formalism still defines irreducible stop-time state as
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete broad mixed outcome transport outside
  that state where possible in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:336-350`.
- `observed`: the campaign rebaseline still identifies state/object-model
  structure as the main remaining elegance gap in
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:285-292`.
- `inferred`: the baseline snapshot is provenance about the session-start repo
  state, not irreducible stop-time kernel state, so it should live at the
  metadata boundary rather than inside `StopPathOutcome`.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_12.md`
  - `docs/KERNEL_MATH_SLICE_C_S_12_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.git_snapshot`
- `observed`: invariants that could not move:
  - outward metadata `git_snapshot`
  - session-scoped modified-file verification semantics
  - no extra git probes at stop time
  - hard verdict law
  - bounded action set
  - no truth-claim delta redesign
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]` compatibility removal,
    because it remained outward compatibility drift rather than stop-object
    compression.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `git_snapshot` in
  `cortex/stop_runtime.py:49-69`.
- `observed`: stop-path execution still loads the session-start baseline
  snapshot for modified-file verification in `cortex/stop_runtime.py:115-118`,
  but no longer stores that baseline on the outcome object in
  `cortex/stop_runtime.py:347-367`.
- `observed`: `close_session_metadata(...)` now takes `git_snapshot` as a
  boundary-only argument in `cortex/stop_runtime.py:371-417`.
- `observed`: `core.on_stop(...)` now re-derives the baseline snapshot at the
  close-session boundary from persisted session metadata in
  `cortex/core.py:384-417`, without triggering another git probe.
- `observed`: focused proof now locks that the internal field is absent while
  outward metadata still preserves the baseline snapshot in
  `tests/test_stop_runtime.py:120-169`,
  `tests/test_stop_runtime.py:254-285`,
  `tests/test_core.py:2068-2103`, and
  `tests/test_core.py:2105-2159`.

## 7. Hardening Review

- `observed`: the decision-note abort condition did not trigger. Preserving the
  outward metadata field required only one boundary derivation from persisted
  session metadata in `cortex/core.py:404-414`, not a new git probe.
- `observed`: stop-response payload shape remained unchanged because
  `git_snapshot` was never part of the outward stop response; it remains
  metadata-only in `cortex/stop_runtime.py:389-446`.
- `observed`: the targeted proofs still show that Stop without a modified-files
  claim does not trigger an extra stop-time snapshot probe in
  `tests/test_core.py:2068-2103`.
- `inferred`: this is a real state/object-model compression slice because one
  stored provenance field disappeared from `StopPathOutcome` and the surviving
  outward metadata remains derived rather than stored.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_12.md` is now consumed
  decision provenance rather than an unimplemented next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C implementation step should reopen candidate
  comparison rather than assuming another stop-object seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "git_snapshot or modified_files_claim or auto_started_session_preserves_baseline"`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive baseline snapshot at the boundary"`

## 10. Final Verdict

- `observed`: Slice C-S-12 removed internal `StopPathOutcome.git_snapshot`
  storage while preserving outward metadata compatibility by boundary
  derivation from persisted session metadata.
- `inferred`: this moves the stop runtime closer to the target model where the
  stop object carries less provenance transport outside irreducible `B_t`, `D_t`,
  and `M_t`, without widening into truth-claim delta redesign or outward
  response drift.
