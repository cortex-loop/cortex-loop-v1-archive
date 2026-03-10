# Kernel Math Slice C-S-16 Audit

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
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_16.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_16.md:68-125`
  identified one remaining stored stop-object transport field:
  internal `StopPathOutcome.required_requirement_ids`.
- `observed`: the decision note required preserving outward response/metadata
  `required_requirement_ids` and outward metadata
  `required_requirement_ids_source` while deleting the internal field, and
  required rejection if the slice introduced a second boundary reconciliation
  path or parallel id transport
  (`docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_16.md:183-190`).
- `observed`: the live stop path still reconciled required ids once during
  `run(...)` for requirement evaluation and objective-gap construction in
  `cortex/stop_runtime.py:179-208` and `cortex/stop_runtime.py:257-267`.
- `observed`: the same decision was already recomputed at the close-session
  boundary in `cortex/core.py:379-415` to emit
  `required_requirement_ids_source`, so the outward projection boundary already
  had the necessary source of truth.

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
- `inferred`: `required_requirement_ids` was still needed during `run(...)`,
  but not as a stored stop-time field after `run(...)` completed, so the honest
  move was to reuse the already-existing boundary reconciliation for outward
  projection rather than store the list on `StopPathOutcome`.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_16.md`
  - `docs/KERNEL_MATH_SLICE_C_S_16_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.required_requirement_ids`
- `observed`: invariants that could not move:
  - outward response/metadata `required_requirement_ids`
  - outward metadata `required_requirement_ids_source`
  - requirement-audit enforcement semantics
  - requirement gap taxonomy
  - hard verdict law
  - bounded action set
  - no requirement-contract redesign
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]` compatibility removal,
    because it remained outward compatibility drift rather than internal
    stop-object compression.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores
  `required_requirement_ids` in `cortex/stop_runtime.py:49-65`.
- `observed`: `run(...)` still reconciles required ids for requirement
  evaluation and objective-gap construction in
  `cortex/stop_runtime.py:179-208` and `cortex/stop_runtime.py:257-267`, but
  no longer stores that list on the returned outcome in
  `cortex/stop_runtime.py:343-359`.
- `observed`: `core.py` now reuses one boundary reconciliation to derive both
  the outward required-id list and `required_requirement_ids_source` in
  `cortex/core.py:379-415`.
- `observed`: close-session metadata now receives boundary-derived
  `required_requirement_ids` explicitly and emits them without relying on an
  internal stop-object field in `cortex/stop_runtime.py:362-442`.
- `observed`: stop response payload now receives the same boundary-derived id
  list and preserves the outward response surface in
  `cortex/stop_runtime.py:445-503`.
- `observed`: focused proof now locks that the internal field is absent while
  outward metadata/response still preserve required ids in
  `tests/test_stop_runtime.py:113-145` and `tests/test_stop_runtime.py:177-202`.
- `observed`: live kernel integration proof still preserves outward stop ids
  and required-id source semantics in `tests/test_core.py:1495-1538` and
  `tests/test_core.py:1577-1622`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not add a new boundary reconciliation path; it reused the existing
  `core.py` reconciliation and simply consumed both returned values there.
- `observed`: the slice did not keep the removed field in parallel with newly
  passed boundary data.
- `observed`: the broader requirement-evaluation semantics stayed in the
  runtime path that already existed for `run(...)`; outward projection now uses
  the boundary decision instead of stored transport.
- `inferred`: this is a real state/object-model compression slice because one
  stored stop-object field disappeared and the surviving outward behavior is
  now sourced from the already-existing boundary reconciliation.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_16.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary instead of assuming another stop-object seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "required_requirement_ids or requirement_audit"`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive required ids at the boundary"`

## 10. Final Verdict

- `observed`: Slice C-S-16 removed internal
  `StopPathOutcome.required_requirement_ids` storage while preserving outward
  response/metadata `required_requirement_ids` and outward metadata
  `required_requirement_ids_source` by reusing the existing boundary
  reconciliation in `core.py`.
- `inferred`: this moves the stop runtime closer to the target model where the
  stop object carries less overlapping transport outside irreducible `B_t`,
  `D_t`, and `M_t`, without widening into requirement-contract redesign or
  outward stop-response drift.
