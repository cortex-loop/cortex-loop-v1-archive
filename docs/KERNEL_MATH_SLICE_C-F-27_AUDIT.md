# Kernel Math Slice C-F-27 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-B-8`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/requirements.py`,
  `cortex/stop_signals.py`, `cortex/retry.py`, and `cortex/graveyard.py`

## 3. Current Grounded Reality

- `observed`: after `C-B-8`, the branch was back at a clean slice boundary
  with no live next-slice artifact selected yet.
- `observed`: the latest evidence slice removed the internal challenge
  diagnostic string transport and reparsing path, making challenge-side deficit
  representation more canonical.
- `observed`: `StopPathOutcome` is still broad in `cortex/stop_runtime.py:49-61`.
- `observed`: many outward control and metadata surfaces are already explicit
  derivations in `cortex/stop_runtime.py:389-446` and
  `cortex/stop_runtime.py:490-520`.
- `observed`: the strongest surviving evidence-family seams now look weaker or
  broader than one obvious micro-slice, while the main structural gap remains
  the stop-time object itself.

## 4. First-Principles Framing

- `observed`: the active plan requires fresh candidate comparison at clean
  boundaries, judged by whole-kernel elegance, movement toward explicit
  `B_t / D_t / M_t`, and product mission fit
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `observed`: Phase C must distinguish kernel truth from host-envelope truth,
  so runtime-envelope cost does not decide the winner here
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).
- `observed`: later slices should remove broad mixed outcome transport,
  overlapping control summaries, remaining encoded outward compatibility, and
  reparsing/duplicated derivation paths where they are no longer primary
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from this boundary, the strongest whole-kernel pressure shifts
  back to state/object compression rather than another deficit micro-slice by
  momentum.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_27.md`
  - `docs/KERNEL_MATH_SLICE_C-F-27_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared families:
  - `state / object-model structure`
  - `evidence / deficit representation`
  - `heuristic / policy rationalization`
- `observed`: selected winner:
  - `state / object-model structure`
- `observed`: strongest nearby family that lost:
  - `evidence / deficit representation`, because its nearest surviving seams
    now lean toward outward compatibility churn or broader representation work
    rather than the strongest bounded next move.

## 6. Hardening Review

- `observed`: the comparison stays inside active Phase C authority and does not
  reopen implementation by momentum.
- `observed`: the family winner was chosen from live code pressure, not from
  host-envelope latency evidence.
- `inferred`: this is the honest clean-boundary move because the broad stop-
  time object again looks like the strongest remaining whole-kernel elegance
  defect after the latest evidence cleanup.

## 7. Closure Review

- `observed`: the branch remains at a clean slice boundary after this docs-only
  pass.
- `observed`: no realization-model score change is justified by this slice,
  because runtime/product behavior did not change.
- `inferred`: the next Phase C move should be one exact state/object decision
  artifact rather than direct implementation.

## 8. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-b8 family comparison"`

## 9. Final Verdict

- `observed`: from the clean `C-B-8` boundary, `state / object-model
  structure` now wins honestly as the next Phase C family-level move.
- `observed`: the branch remains at a clean slice boundary with no live exact
  implementation artifact selected yet.
