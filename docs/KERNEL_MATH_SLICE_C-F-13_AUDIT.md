# Kernel Math Slice C-F-13 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-S-17`.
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

- `observed`: the branch remained at a clean slice boundary with no live next
  implementation seam selected yet after `C-S-17`.
- `observed`: the A2 plan and `AGENTS.md` required fresh candidate comparison
  rather than implementation momentum.
- `observed`: after `C-S-17`, the internal stop object is leaner, but the
  deficit object is still assembled late from heterogeneous evidence/report
  surfaces in `cortex/stop_runtime.py:243-266` and
  `cortex/stop_signals.py:225-291`.
- `observed`: outward requirement/truth compatibility still string-encodes
  `gap_entries` at the report boundary in `cortex/requirements.py:217-250`.
- `observed`: the major heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and `cortex/stop_runtime.py:250-255`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a local cleanup competition
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-519`, `SOUL.md:29-47`).
- `observed`: the formal target remains explicit `X_t = (B_t, D_t, M_t)` rather
  than a pure FSM, a scalar score, or a theory layer that deletes nothing
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).
- `observed`: the campaign rebaseline says the next move must come from fresh
  family-level candidate selection rather than implementation momentum
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`).
- `inferred`: after the removal of the strongest stored stop-object control
  projection, the next honest whole-kernel question was whether the main
  remaining pressure now lives more in the deficit object than in the stop
  object.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_13.md`
  - `docs/KERNEL_MATH_SLICE_C-F-13_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - ambiguity about which remaining major family should drive the next Phase C
    move from the clean `C-S-17` boundary
- `observed`: invariants that could not move:
  - Cortex remains one humane executive-layer product
  - hard completion-boundary enforcement remains canonical
  - no runtime/product behavior changes
  - no realization-model score changes
- `observed`: strongest nearby alternative that lost:
  - defaulting to another state/object micro-slice because earlier family-level
    comparison had picked that family before `C-S-17`.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_13.md` compares
  the three remaining families using the synced Phase C questions:
  - does the move make the kernel more elegant as a whole?
  - does it move the kernel toward the intended mathematical object?
  - does it keep the humane-executive / enforcement mission central?
- `observed`: the comparison selects `evidence / deficit representation` as the
  winning family because:
  - the deficit object still exists mostly as reconstruction across
    heterogeneous evidence/report surfaces;
  - the remaining exact state/object candidate set is weaker after `C-S-17`
    because the obvious stored control projection is already gone;
  - a next move in this family now points more directly at explicit `D_t` than
    another state/object cleanup would.
- `observed`: the note explicitly leaves exact seam selection for one more
  bounded decision artifact inside the winning family.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the comparison stayed inside the active three-family inventory
  already named by the campaign rebaseline and first-principles method.
- `inferred`: this is the smallest honest move that restores real comparative
  choice after `C-S-17` without smuggling in another implementation slice by
  momentum.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the next implementation seam is still not selected yet.
- `inferred`: the next Phase C move should now be one exact
  evidence/deficit-representation decision artifact, not immediate code and not
  reuse of the earlier state/object family result by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen phase c family comparison"`

## 10. Final Verdict

- `observed`: Slice C-F-13 reopens remaining-area comparison honestly from the
  `C-S-17` boundary and selects `evidence / deficit representation` as the next
  winning Phase C family.
- `inferred`: this is the right next step for Cortex because it now best
  improves whole-kernel elegance while staying inside the humane-executive
  product mission and the intended mathematical object.
