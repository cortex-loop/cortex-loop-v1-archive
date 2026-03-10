# Kernel Math Slice C-F-35 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-B-10`.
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
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/requirements.py`, `cortex/retry.py`, `cortex/graveyard.py`, and
  current tests

## 3. Current Grounded Reality

- `observed`: after `C-B-10`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the challenge side of `D_t` is cleaner because the
  report-present category-list fallback is gone from
  `cortex/stop_signals.py:218-227`.
- `observed`: `StopPathOutcome` still carries a mixed stop object in
  `cortex/stop_runtime.py:49-60`.
- `observed`: many outward stop/control and metadata fields are already
  boundary derivations in `cortex/stop_runtime.py:365-430` and
  `cortex/stop_runtime.py:447-526`.
- `observed`: the strongest surviving evidence-family seams are now narrower:
  the truth-claims invalid-shape fallback in
  `cortex/stop_signals.py:242-252`, outward truth/requirement string
  compatibility in `cortex/requirements.py:217-250`, and broader
  multi-surface `objective_gap_signature` assembly in
  `cortex/stop_runtime.py:120-232`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove broad mixed outcome transport,
  overlapping projections, and duplicated derivation
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `observed`: the current-cycle plan still requires clean-boundary
  re-evaluation against whole-kernel elegance, movement toward the intended
  mathematical object, and the humane-executive / hard-enforcement mission
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `inferred`: from the clean `C-B-10` boundary, the next honest move was to
  compare remaining major families again rather than continue evidence cleanup
  by momentum.

## 5. Slice Decision Artifact

- `observed`: chosen artifact:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_35.md`
  - `docs/KERNEL_MATH_SLICE_C-F-35_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared families:
  - state / object-model structure
  - evidence / deficit representation
  - heuristic / policy rationalization
- `observed`: selected winner:
  - `state / object-model structure`
- `observed`: strongest exact reason:
  - after `C-B-10`, the broad mixed stop object is a stronger bounded
    whole-kernel pressure than the next remaining evidence micro-fallback.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_35.md` now
  reopens family selection from the clean `C-B-10` boundary.
- `observed`: the note selects `state / object-model structure` because the
  stop object is still broad in `cortex/stop_runtime.py:49-60`, while the
  nearest surviving evidence seams are now either narrower fallbacks or
  outward compatibility residue.
- `observed`: the note leaves implementation for the next slice and requires
  one more exact state/object decision artifact before code changes.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the comparison applied the explicit kernel-truth vs
  host-envelope-truth rule and did not let runtime-envelope noise drive the
  family winner.
- `observed`: the selected family best matches the current formalism pressure
  to remove broad mixed outcome transport not part of `B_t`, `D_t`, or `M_t`.
- `inferred`: this is the smallest honest move that reopens clean-boundary
  selection and points the next pass at the stronger whole-kernel pressure.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch still has no live exact implementation artifact yet.
- `inferred`: the next Phase C move should be one exact state/object decision
  artifact, not immediate implementation, unless new grounded evidence
  reopens family selection.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-b10 family comparison"`

## 10. Final Verdict

- `observed`: Slice `C-F-35` reopens candidate comparison from the clean
  `C-B-10` boundary and selects `state / object-model structure` as the
  winning family.
- `inferred`: this is the right next move for Cortex because it puts the next
  bounded effort on the broad mixed stop object, which is now the stronger
  obstacle to a smaller formal core than the remaining evidence residue.
