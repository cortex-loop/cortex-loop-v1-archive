# Kernel Math Slice C-F-11 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-10`.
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
  implementation seam selected yet after `C-F-10`.
- `observed`: the A2 plan and `AGENTS.md` now both required fresh candidate
  comparison rather than implementation momentum.
- `observed`: the campaign rebaseline still named three open remaining areas:
  evidence/deficit representation, state/object-model structure, and
  heuristic/policy rationalization.
- `observed`: the live stop object is still broad in `cortex/stop_runtime.py:49-65`,
  while many outward control/terminal fields are now explicit derived
  compatibility projections in `cortex/stop_runtime.py:412-503`.
- `observed`: remaining representation residue is now concentrated in outward
  encoded gap-entry compatibility and partial evidence unification
  (`cortex/requirements.py:228-243`, `cortex/stop_signals.py:225-282`).

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a local cleanup competition
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:30-40`, `SOUL.md:29-47`).
- `observed`: the formal target remains explicit `X_t = (B_t, D_t, M_t)` rather
  than a pure FSM, a scalar score, or a theory layer that deletes nothing
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:296-381`).
- `observed`: the campaign now warns that further tiny removals could become
  cleanup-by-momentum rather than the best small solution
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:248-266`).
- `inferred`: the next honest move had to compare the remaining families
  directly against whole-kernel elegance, the intended mathematical object, and
  the humane-executive product mission.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_11.md`
  - `docs/KERNEL_MATH_SLICE_C-F-11_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - ambiguity about which remaining major family should drive the next Phase C
    move from the clean slice boundary
- `observed`: invariants that could not move:
  - Cortex remains one humane executive-layer product
  - hard completion-boundary enforcement remains canonical
  - no runtime/product behavior changes
  - no realization-model score changes
- `observed`: strongest nearby alternative that lost:
  - immediate exact-seam selection without first deciding which family now wins
    honestly at the campaign level.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_11.md` compares
  the three remaining families using the synced Phase C questions:
  - does the move make the kernel more elegant as a whole?
  - does it move the kernel toward the intended mathematical object?
  - does it keep the humane-executive / enforcement mission central?
- `observed`: the comparison selects `state / object-model structure` as the
  winning family because:
  - it is now the main whole-kernel elegance gap;
  - it most directly pressures the live kernel toward `B_t`, `D_t`, and `M_t`;
  - it stays inside Cortex's product mission instead of becoming compatibility
    cleanup or broad evidence-algebra redesign.
- `observed`: the note explicitly leaves exact seam selection for one more
  bounded decision artifact inside the winning family.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the comparison stayed inside the active three-family inventory
  already named by the campaign rebaseline and first-principles method.
- `inferred`: this is the smallest honest move that restores real comparative
  choice before the next implementation note.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the next implementation seam is still not selected yet.
- `inferred`: the next Phase C move should now be one exact state/object-model
  decision artifact, not immediate code and not another family-level recompare.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: compare remaining phase c families"`

## 10. Final Verdict

- `observed`: Slice C-F-11 reopens remaining-area comparison honestly and
  selects `state / object-model structure` as the next winning Phase C family.
- `inferred`: this is the right next step for Cortex because it best improves
  whole-kernel elegance while staying inside the humane-executive product
  mission and the intended mathematical object.
