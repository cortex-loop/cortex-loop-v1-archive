# Kernel Math Slice C-F-21 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-S-20`.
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

- `observed`: after `C-S-20`, the branch returned to a clean slice boundary
  with no live next implementation artifact selected yet.
- `observed`: the A2 plan still requires clean-boundary candidate reopening and
  explicit distinction between kernel truth and host-envelope truth in
  `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-537`.
- `observed`: the internal stop object is materially leaner in
  `cortex/stop_runtime.py:49-62`.
- `observed`: the remaining stop-object fields now lean closer to canonical
  state/evidence than to obvious redundant transport:
  - `recommend_revert` remains policy-sensitive in `cortex/stop_policy.py:64-78`;
  - `challenge_diagnostics` still carries humane explanatory evidence;
  - `stop_attempt_signature`, `objective_gap_state`,
    `objective_gap_unchanged_attempts`, and `objective_gap_signature` remain
    the clearest memory/state primitives.
- `observed`: the strongest remaining evidence-family seams are outward
  requirement/truth `gap_entries` compatibility in
  `cortex/requirements.py:217-250`, heterogeneous deficit extraction in
  `cortex/stop_signals.py:221-287`, and late objective-gap assembly in
  `cortex/stop_runtime.py:126-216` and `cortex/stop_runtime.py:254-265`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and `cortex/stop_runtime.py:253`.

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
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:323-345`).
- `inferred`: after `C-S-20`, the next honest move was to decide whether the
  remaining strongest pressure is still another stop-object slice or whether
  the deficit object itself now wins as the better whole-kernel target.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_21.md`
  - `docs/KERNEL_MATH_SLICE_C-F-21_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - ambiguity about which remaining major family should drive the next Phase C
    move after `C-S-20`
- `observed`: invariants that could not move:
  - no runtime/product behavior change
  - no realization-model score change
  - keep kernel truth and host-envelope truth distinct
  - keep Cortex's humane-executive / hard-enforcement product mission central
  - keep clean-boundary candidate reopening mandatory
- `observed`: strongest nearby alternative that lost:
  - automatic continuation of the state/object family just because it had won
    from earlier boundaries before `C-S-20`.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_21.md` now
  compares the three remaining major families from the clean `C-S-20`
  boundary under the synced Phase C rules.
- `observed`: the comparison selects `evidence / deficit representation`
  because:
  - the stop object is leaner, so its nearest remaining candidates are less
    obviously redundant;
  - the strongest remaining whole-kernel pressure is now the explicit deficit
    object rather than another stop-object transport shave;
  - the evidence family most directly advances the code toward explicit `D_t`.
- `observed`: the note leaves exact seam selection for one more bounded
  decision artifact inside the surviving family.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the comparison stayed inside the three active remaining families
  already named by the campaign rebaseline and first-principles method.
- `observed`: the kernel-truth vs host-envelope-truth rule prevented the now
  resolved latency/workflow lesson from being misread as heuristic-family
  pressure.
- `inferred`: this is the smallest honest move that reopens comparative choice
  after `C-S-20` without drifting into another implementation slice by
  momentum.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the next implementation seam is still not selected yet.
- `inferred`: the next Phase C move should now be one exact evidence/deficit
  decision artifact, not immediate code and not automatic continuation of the
  state/object family.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-c-s-20 family comparison"`

## 10. Final Verdict

- `observed`: Slice `C-F-21` reopens remaining-area comparison honestly from
  the `C-S-20` boundary and selects `evidence / deficit representation` as the
  next winning Phase C family.
- `inferred`: this is the right next move for Cortex because it now best
  improves whole-kernel elegance, moves the kernel toward explicit `D_t`, and
  keeps the humane-executive / hard-enforcement product mission central.
