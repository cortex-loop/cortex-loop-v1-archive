# Kernel Math Slice C-F-25 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-S-21`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/requirements.py`, `cortex/retry.py`, and `cortex/graveyard.py`

## 3. Current Grounded Reality

- `observed`: after `C-S-21`, the branch was back at a clean slice boundary
  with no live next-slice artifact selected yet.
- `observed`: the internal stop object is leaner in
  `cortex/stop_runtime.py:49-61`, with `recommend_revert` now boundary-derived
  instead of stored.
- `observed`: the strongest remaining evidence-family seams are still live in
  `cortex/requirements.py:217-250`,
  `cortex/stop_signals.py:219-291`, and
  `cortex/stop_runtime.py:125-263`.
- `observed`: the strongest remaining state/object candidate pressure is now
  weaker because the nearest surviving stop-object transports still carry rich
  humane evidence rather than obviously redundant control projections.

## 4. First-Principles Framing

- `observed`: the active plan requires fresh candidate comparison at clean
  boundaries, judged by whole-kernel elegance, movement toward explicit
  `B_t / D_t / M_t`, and product mission fit
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `observed`: Phase C must distinguish kernel truth from host-envelope truth,
  so runtime-envelope cost does not decide the winner here
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:353-381`).
- `observed`: later slices should remove overlapping stop-object transport,
  remaining encoded outward compatibility, and reparsing/duplicated deficit
  derivation paths where they are no longer primary
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `inferred`: from this boundary, the strongest whole-kernel pressure shifts
  back to making `D_t` more canonical rather than removing one more stop-object
  projection by momentum.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_25.md`
  - `docs/KERNEL_MATH_SLICE_C-F-25_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared families:
  - `evidence / deficit representation`
  - `state / object-model structure`
  - `heuristic / policy rationalization`
- `observed`: selected winner:
  - `evidence / deficit representation`
- `observed`: strongest nearby family that lost:
  - `state / object-model structure`, because its nearest surviving candidates
    now lean toward rich humane evidence transport rather than clearly
    redundant state.

## 6. Hardening Review

- `observed`: the comparison stays inside active Phase C authority and does not
  reopen implementation by momentum.
- `observed`: the family winner was chosen from live code pressure, not from
  host-envelope latency evidence.
- `inferred`: this is the honest clean-boundary move because it restores a
  campaign-level answer to which remaining major family now most directly
  improves the kernel as one product.

## 7. Closure Review

- `observed`: the branch remains at a clean slice boundary after this docs-only
  pass.
- `observed`: no realization-model score change is justified by this slice,
  because runtime/product behavior did not change.
- `inferred`: the next Phase C move should be one exact evidence/deficit
  decision artifact rather than direct implementation.

## 8. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-c-s-21 family comparison"`

## 9. Final Verdict

- `observed`: from the clean `C-S-21` boundary, `evidence / deficit
  representation` now wins honestly as the next Phase C family-level move.
- `observed`: the branch remains at a clean slice boundary with no live exact
  implementation artifact selected yet.
