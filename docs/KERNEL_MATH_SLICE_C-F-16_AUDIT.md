# Kernel Math Slice C-F-16 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-15`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: `C-F-15` selected `state / object-model structure` as the
  winning family from the clean `C-B-6` boundary.
- `observed`: the live stop object still carries both
  `challenge_diagnostics` and `missing_challenge_coverage` in
  `cortex/stop_runtime.py:49-64`.
- `observed`: after `run(...)`, `missing_challenge_coverage` is consumed only as
  later transport in `cortex/stop_runtime.py:389-390`,
  `cortex/stop_runtime.py:465-466`, and `cortex/core.py:392-400`.
- `observed`: the same missing-coverage fact is already encoded in the
  challenge deficit state by `cortex/challenges.py:139-148` and
  `cortex/stop_signals.py:221-231`.
- `observed`: `challenge_diagnostics` still carries richer explanatory evidence
  used by repair-target text in `cortex/stop_runtime.py:653-710` and assisted
  OpenAI prompt composition in
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to exhaust nearby fields
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-519`, `SOUL.md:29-47`).
- `observed`: the formal target remains explicit `X_t = (B_t, D_t, M_t)` and
  later slices should delete broad mixed transport and overlapping projections
  where they are already implied by surviving state
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).
- `inferred`: the next honest move inside the surviving state/object family had
  to distinguish a real duplicate of the deficit object from a still-needed
  humane evidence surface.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_19.md`
  - `docs/KERNEL_MATH_SLICE_C-F-16_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - internal `StopPathOutcome.missing_challenge_coverage`
- `observed`: invariants that could not move:
  - outward `challenge_coverage_missing`
  - outward `challenge_diagnostics`
  - challenge-gap taxonomy
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - internal `StopPathOutcome.challenge_diagnostics`, because it still carries
    distinct rich evidence needed by humane repair prompts and outward audit
    surfaces.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_19.md` compares two
  exact candidates inside the surviving state/object family:
  - internal `missing_challenge_coverage` transport removal;
  - internal `challenge_diagnostics` transport removal.
- `observed`: the note selects `C-S-19` because:
  - after `run(...)`, the missing-coverage boolean duplicates a challenge
    deficit already carried as typed objective-gap state;
  - that fact can still be preserved outward from the live challenge gap
    taxonomy without replaying policy law;
  - `challenge_diagnostics` still owns richer explanatory evidence that the
    product genuinely uses for repair guidance and assisted correction prompts.
- `observed`: the note explicitly leaves outward `challenge_coverage_missing`
  and `challenge_diagnostics` compatibility invariant and leaves implementation
  for the next slice.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the decision stays inside the state/object-model family selected
  by `C-F-15`.
- `inferred`: this is the smallest honest move that restores one explicit live
  next implementation artifact without drifting into another momentum-based
  micro-slice.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one explicit live next implementation artifact
  again: `C-S-19`.
- `inferred`: the next Phase C move should be implementation of `C-S-19`, not
  another family-level recompare.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next challenge coverage slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-16` restores one exact live implementation target by
  selecting `C-S-19`, internal `StopPathOutcome.missing_challenge_coverage`
  transport removal.
- `inferred`: this is the right next step for Cortex because it best improves
  the explicit challenge deficit object while preserving humane outward
  guidance and the hard completion-boundary product mission.
