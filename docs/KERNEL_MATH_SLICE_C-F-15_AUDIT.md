# Kernel Math Slice C-F-15 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-B-6`.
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

- `observed`: after `C-B-6`, the branch remained at a clean slice boundary with
  no live next implementation seam selected yet.
- `observed`: the A2 plan and `AGENTS.md` still required fresh candidate
  comparison rather than implementation momentum.
- `observed`: the requirement deficit path is materially cleaner after `C-B-6`,
  while the stop object remains broad in `cortex/stop_runtime.py:49-64`.
- `observed`: many outward control and metadata fields are still explicit
  derived projections in `cortex/stop_runtime.py:372-505`.
- `observed`: surviving evidence-family seams are now concentrated in outward
  string compatibility and broader partial evidence unification rather than a
  similarly sharp internal duplicated derivation path.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a local cleanup contest
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-519`, `SOUL.md:29-47`).
- `observed`: the formal target remains explicit `X_t = (B_t, D_t, M_t)` rather
  than a pure FSM, a scalar score, or a theory layer that deletes nothing
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).
- `observed`: the campaign still requires fresh family-level candidate
  selection at each clean boundary rather than implementation momentum
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`).
- `inferred`: after `C-B-6`, the next honest whole-kernel question was whether
  the strongest remaining pressure still lived in the evidence family or had
  shifted back to the broad stop-time object.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_15.md`
  - `docs/KERNEL_MATH_SLICE_C-F-15_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - ambiguity about which remaining major family should drive the next Phase C
    move from the clean `C-B-6` boundary
- `observed`: invariants that could not move:
  - Cortex remains one humane executive-layer product
  - hard completion-boundary enforcement remains canonical
  - no runtime/product behavior changes
  - no realization-model score changes
- `observed`: strongest nearby alternative that lost:
  - continuing evidence/deficit work automatically just because `C-B-6` came
    from that family.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_15.md` compares
  the three remaining families using the synced Phase C questions:
  - does the move make the kernel more elegant as a whole?
  - does it move the kernel toward the intended mathematical object?
  - does it keep the humane-executive / enforcement mission central?
- `observed`: the comparison selects `state / object-model structure` as the
  winning family because:
  - the internal stop object is still the clearest remaining whole-kernel
    structural pressure;
  - the evidence family is now materially cleaner and its nearest seams are
    either compatibility residue or broader algebra work;
  - the heuristic family still lacks a stronger bounded deletion candidate from
    this boundary.
- `observed`: the note explicitly leaves exact seam selection for one more
  bounded decision artifact inside the winning family.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the comparison stayed inside the active three-family inventory
  already named by the campaign rebaseline and first-principles method.
- `inferred`: this is the smallest honest move that restores real comparative
  choice after `C-B-6` without smuggling in another implementation slice by
  momentum.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the next implementation seam is still not selected yet.
- `inferred`: the next Phase C move should now be one exact state/object-model
  decision artifact, not immediate code and not automatic continuation of the
  evidence family.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-b6 family comparison"`

## 10. Final Verdict

- `observed`: Slice C-F-15 reopens remaining-area comparison honestly from the
  `C-B-6` boundary and selects `state / object-model structure` as the next
  winning Phase C family.
- `inferred`: this is the right next step for Cortex because it now best
  improves whole-kernel elegance while staying inside the humane-executive
  product mission and the intended mathematical object.
