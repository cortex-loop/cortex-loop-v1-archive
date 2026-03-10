# Kernel Math Slice C-S-11 Audit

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
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`, and
  `cortex/stop_contract.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md:65-113`
  identified one remaining stored stop-object provenance field:
  internal `StopPathOutcome.required_requirement_ids_source`.
- `observed`: the decision note required preserving outward metadata
  `required_requirement_ids_source` while deleting the internal field and
  rejecting the slice if that preservation needed broad extra transport
  (`docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md:147-183`).
- `observed`: the exact source law already existed in
  `cortex/stop_contract.py:178-194`, so the main implementation question was
  whether the metadata source could be re-derived honestly at the boundary.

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
- `inferred`: `required_requirement_ids_source` was provenance about how the
  requirement contract was chosen, not irreducible kernel state, so it should
  live at the metadata boundary rather than inside `StopPathOutcome`.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md`
  - `docs/KERNEL_MATH_SLICE_C_S_11_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.required_requirement_ids_source`
- `observed`: invariants that could not move:
  - outward metadata `required_requirement_ids_source`
  - requirement id set semantics
  - hard verdict law
  - bounded action set
  - no requirement-contract redesign
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `truth_claims_report["gap_entries"]` compatibility removal, because
    it remained outward compatibility drift rather than stop-object
    compression.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores
  `required_requirement_ids_source` in `cortex/stop_runtime.py:49-70`.
- `observed`: stop-path execution still reconciles requirement ids for gate
  enforcement in `cortex/stop_runtime.py:184-191`, but no longer stores the
  source on the outcome object in `cortex/stop_runtime.py:348-369`.
- `observed`: `close_session_metadata(...)` now takes
  `required_requirement_ids_source` as a boundary-only argument in
  `cortex/stop_runtime.py:372-416`.
- `observed`: `core.on_stop(...)` now re-derives the source at the close-session
  boundary by reusing `reconcile_required_requirement_ids(...)` with the live
  session and stop inputs in `cortex/core.py:401-413`.
- `observed`: focused proof now locks that the internal field is absent while
  outward metadata still preserves the source value in
  `tests/test_stop_runtime.py:120-164`,
  `tests/test_stop_runtime.py:254-284`,
  `tests/test_stop_runtime.py:364-396`,
  `tests/test_core.py:1513-1538`, and `tests/test_core.py:1609-1622`.

## 7. Hardening Review

- `observed`: the decision-note abort condition did not trigger. Preserving the
  outward metadata field required only one boundary derivation in
  `cortex/core.py:404-410`, not a new internal transport layer.
- `observed`: stop-response payload shape remained unchanged because
  `required_requirement_ids_source` was never part of the outward stop response;
  it remains metadata-only in `cortex/stop_runtime.py:390-447`.
- `inferred`: this is a real state/object-model compression slice because one
  stored provenance field disappeared from `StopPathOutcome` and the surviving
  outward metadata remains derived rather than stored.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md` is now consumed
  decision provenance rather than an unimplemented next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C implementation step should reopen candidate
  comparison rather than assuming another stop-object seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "parses_requirement_audit_from_stop_fields_json or ignores_conflicting_stop_requirement_ids_when_session_contract_exists"`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive requirement id source at the boundary"`

## 10. Final Verdict

- `observed`: Slice C-S-11 removed internal
  `StopPathOutcome.required_requirement_ids_source` storage while preserving
  outward metadata compatibility by boundary derivation.
- `inferred`: this moves the stop runtime closer to the target model where the
  stop object carries less provenance transport outside irreducible `B_t`, `D_t`,
  and `M_t`, without widening into contract redesign or outward response drift.
