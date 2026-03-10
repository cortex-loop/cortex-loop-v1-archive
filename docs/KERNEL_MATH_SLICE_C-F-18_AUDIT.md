# Kernel Math Slice C-F-18 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-17`.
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

- `observed`: after `C-F-17`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the A2 plan now explicitly requires clean-boundary candidate
  reopening and explicit distinction between kernel truth and host-envelope
  truth in `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-537`.
- `observed`: the internal stop object remains broad in
  `cortex/stop_runtime.py:49-64`.
- `observed`: many outward stop/control and metadata fields are already derived
  explicitly at the boundary in `cortex/stop_runtime.py:372-518`.
- `observed`: the strongest remaining evidence-family seams are now outward
  `gap_entries` compatibility in `cortex/requirements.py:217-250` and broader
  partial deficit extraction in `cortex/stop_signals.py:223-271`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and `cortex/stop_runtime.py:250-255`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and operational envelope noise is not itself part of that object
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `observed`: the campaign rebaseline still identifies state/object-model
  structure and evidence/deficit representation as the strongest remaining
  kernel families and warns against continuing by momentum
  (`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:248-266`,
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:273-324`).
- `inferred`: after the `C-F-17` authority sync, the next honest move was to
  decide which remaining family still offers the strongest bounded whole-kernel
  elegance gain when host-envelope evidence is kept in its proper class.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_18.md`
  - `docs/KERNEL_MATH_SLICE_C-F-18_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - ambiguity about which remaining major family should drive the next Phase C
    move after the `C-F-17` authority sync
- `observed`: invariants that could not move:
  - no runtime/product behavior change
  - no realization-model score change
  - keep kernel truth and host-envelope truth distinct
  - keep Cortex's humane-executive / hard-enforcement product mission central
  - keep clean-boundary candidate reopening mandatory
- `observed`: strongest nearby alternative that lost:
  - reopening evidence/deficit work automatically because it won from an
    earlier clean boundary before `C-B-6`, `C-S-19`, and `C-F-17`.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_18.md` now
  compares the three remaining major families under the synced Phase C rules.
- `observed`: the comparison selects `state / object-model structure` because:
  - the internal stop object is still the clearest remaining broad mixed
    kernel object;
  - the evidence family is materially cleaner after `C-B-6` and now tilts
    toward either outward compatibility residue or broader representation work;
  - the heuristic family still lacks a stronger bounded deletion candidate from
    this boundary.
- `observed`: the note leaves exact seam selection for one more bounded
  decision artifact inside the surviving family.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the comparison stayed inside the three active remaining families
  already named by the campaign rebaseline and first-principles method.
- `observed`: the new kernel-truth vs host-envelope-truth rule prevented the
  recent latency/workflow lesson from being misread as heuristic-family
  pressure.
- `inferred`: this is the smallest honest move that reopens comparative choice
  after `C-F-17` without drifting into another implementation slice by
  momentum.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the next implementation seam is still not selected yet.
- `inferred`: the next Phase C move should now be one exact state/object-model
  decision artifact, not immediate code and not automatic continuation of the
  evidence family.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-c-f-17 family comparison"`

## 10. Final Verdict

- `observed`: Slice `C-F-18` reopens remaining-area comparison honestly from
  the `C-F-17` boundary and selects `state / object-model structure` as the
  next winning Phase C family.
- `inferred`: this is the right next move for Cortex because it now best
  improves whole-kernel elegance, moves the kernel toward explicit `B_t`,
  `D_t`, and `M_t`, and keeps the humane-executive / hard-enforcement product
  mission central under the explicit kernel-vs-host truth distinction.
