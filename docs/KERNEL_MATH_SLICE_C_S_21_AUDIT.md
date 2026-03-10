# Kernel Math Slice C-S-21 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-24`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_21.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `cortex/stop_policy.py`, `tests/test_stop_runtime.py`,
  `tests/test_core.py`, and `tests/test_openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-24`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: `recommend_revert` was still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:49-61`, even though it is already a bounded verdict
  consequence in `cortex/stop_policy.py:13-66`.
- `observed`: after `run(...)`, that stored field was only consumed by outward
  response projection in `cortex/stop_runtime.py:463-549`.
- `observed`: `core.on_stop(...)` already held the exact hook configuration
  needed to reproduce the bounded strict/advisory revert law at the boundary in
  `cortex/core.py:419-456`.
- `inferred`: that made internal `recommend_revert` storage an overlapping
  control projection rather than irreducible stop-time state.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete overlapping stop-object projections
  that are already downstream of canonical state in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains bounded in
  `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains unchanged in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to remove the stored
  `recommend_revert` field and derive the outward revert/proceed surfaces from
  the same bounded verdict law plus existing hook configuration at the
  boundary.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `tests/test_openai_app_server_bridge.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_21.md`
  - `docs/KERNEL_MATH_SLICE_C_S_21_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.recommend_revert`
- `observed`: invariants that could not move:
  - outward `recommend_revert`
  - outward `proceed`
  - outward `feedback_mode`
  - outward `terminate_session`
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - internal `StopPathOutcome.challenge_diagnostics`, because it still carries
    rich humane explanatory evidence used by outward responses, repair targets,
    and assisted prompts.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `recommend_revert` in
  `cortex/stop_runtime.py:49-61`.
- `observed`: `run(...)` still computes the bounded verdict in
  `cortex/stop_runtime.py:264-327`, but the returned stop outcome now omits the
  revert flag in `cortex/stop_runtime.py:337-349`.
- `observed`: stop response now derives `recommend_revert` from the current
  verdict inputs via `_derived_recommend_revert(...)` in
  `cortex/stop_runtime.py:463-549` and `cortex/stop_runtime.py:653-684`.
- `observed`: `core.on_stop(...)` now threads the already-available hook mode
  and requirement/challenge gate flags into `response_payload(...)` in
  `cortex/core.py:443-456`.
- `observed`: focused proof now locks that the internal field is absent while
  outward revert/proceed semantics stay intact in
  `tests/test_stop_runtime.py:186-302`,
  `tests/test_core.py:986-999`,
  `tests/test_core.py:1656-1695`, and
  `tests/test_openai_app_server_bridge.py:1538-1605`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not introduce a new policy transport object.
- `observed`: the derivation reuses the existing bounded verdict law through
  `compute_stop_outcome(...)` in `cortex/stop_runtime.py:665-684` rather than
  inventing a second revert rule.
- `observed`: the slice did not weaken strict/advisory distinction; proof still
  holds for strict structured-stop rejection in `tests/test_core.py:986-999`
  and advisory requirement-gap non-blocking behavior in
  `tests/test_core.py:1656-1665`.
- `inferred`: this is a real state/object compression slice because one stored
  verdict consequence disappeared and the surviving outward control surface now
  derives from canonical stop evidence plus existing hook policy inputs.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_21.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-21`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
  - `17 passed in 0.07s`
- `python3 -m pytest -q tests/test_core.py`
  - `84 passed in 12.22s`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py`
  - `35 passed in 0.07s`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
  - `25 passed in 0.29s`

## 10. Final Verdict

- `observed`: Slice `C-S-21` removes internal
  `StopPathOutcome.recommend_revert` storage while preserving outward
  `recommend_revert`, outward `proceed`, and the current bounded strict versus
  advisory revert law.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
