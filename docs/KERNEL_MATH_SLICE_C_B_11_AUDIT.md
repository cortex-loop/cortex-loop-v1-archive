# Kernel Math Slice C-B-11 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-38`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/requirements.py`, `cortex/stop_signals.py`, and current
  tests

## 3. Current Grounded Reality

- `observed`: after `C-F-38`, the branch remained at a clean slice boundary
  with one live exact implementation artifact: `C-B-11`.
- `observed`: `TruthClaimsEvaluation.gap_entries` already carries the canonical
  typed invalid-shape entry at construction time in
  `cortex/requirements.py:115-137`.
- `observed`: `_truth_claims_gap_entries(...)` still rebuilt that same truth
  from `report["errors"]` when typed entries were empty in
  `cortex/stop_signals.py:242-252`.
- `observed`: outward truth-claims string report surfaces still remain at the
  boundary in `cortex/requirements.py:217-242`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove reparsing and duplicated derivation
  where canonical typed state already exists
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: the smallest honest move was to remove the duplicated
  truth-claims invalid-shape derivation while preserving outward report
  compatibility and human-readable error wording.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_signals.py`
  - `tests/test_stop_signals.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_11.md`
  - `docs/KERNEL_MATH_SLICE_C_B_11_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - the `report["errors"]` invalid-shape fallback branch in
    `_truth_claims_gap_entries(...)`
- `observed`: invariants preserved:
  - outward `truth_claims.report["gap_entries"]`
  - outward `truth_claims.report["errors"]`
  - truth-claims invalid-shape taxonomy
  - truth-claims diagnostics and warnings wording
  - hard verdict law
  - bounded action set
  - no runtime/product drift

## 6. Implementation

- `observed`: `_truth_claims_gap_entries(...)` now reads only canonical typed
  `truth_claims.gap_entries` in `cortex/stop_signals.py:242-249`.
- `observed`: the fallback that rebuilt `__truth_claims__:invalid_shape` from
  `report["errors"]` is removed.
- `observed`: the upstream typed constructor for invalid payload shape remains
  unchanged in `cortex/requirements.py:115-137`.
- `observed`: outward truth-claims report string compatibility remains
  unchanged in `cortex/requirements.py:217-242`.
- `observed`: `tests/test_stop_signals.py:492-516` now proves that
  `report["errors"]` alone no longer acts as an internal truth-claims deficit
  carrier.

## 7. Hardening Review

- `observed`: this slice changed no outward product contract shape.
- `observed`: the invalid-shape truth still exists canonically upstream and is
  still serialized outward as before.
- `observed`: the slice removes one duplicated internal derivation and does not
  widen into outward compatibility churn.
- `inferred`: this is a direct improvement to explicit `D_t`, not merely local
  cleanup.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: no live exact implementation artifact remains selected yet.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean `C-B-11` boundary, not continue by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_signals.py tests/test_requirements.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: remove truth invalid shape fallback"`

## 10. Final Verdict

- `observed`: Slice `C-B-11` removed the duplicated truth-claims invalid-shape
  fallback in `_truth_claims_gap_entries(...)`.
- `inferred`: this is the right bounded move because it makes the truth-claims
  side of `D_t` more canonical without disturbing outward truth-claims
  reporting or explanation.
