# Kernel Math Slice C-F-41 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-S-25`.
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

- `observed`: after `C-S-25`, the branch returned to a clean slice boundary
  with no live exact implementation artifact selected yet.
- `observed`: the returned stop object is smaller again, because post-run
  requirement details no longer ride on `StopPathOutcome`
  (`cortex/stop_runtime.py:299-316`).
- `observed`: `StopPathOutcome` is still a mixed bundle in
  `cortex/stop_runtime.py:48-57`.
- `observed`: many outward stop/control and metadata fields are already derived
  at the boundary in `cortex/stop_runtime.py:343-440` and
  `cortex/stop_runtime.py:443-539`.
- `observed`: the strongest surviving evidence-family seams now lean toward
  outward compatibility residue or broader canonicalization pressure rather
  than one equally sharp duplicated internal transport.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: Phase C must reopen candidate comparison at each clean boundary
  and choose the move that makes the kernel more elegant as a whole rather than
  merely neater locally (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `observed`: host-envelope evidence does not decide the winner unless it
  changes `B_t`, `D_t`, `M_t`, or the bounded control law
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:521-537`).
- `inferred`: from this boundary, the strongest whole-kernel pressure has moved
  back to the still-broad stop object rather than the next weaker evidence
  residue.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_41.md`
  - `docs/KERNEL_MATH_SLICE_C-F-41_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared families:
  - `state / object-model structure`
  - `evidence / deficit representation`
  - `heuristic / policy rationalization`
- `observed`: winner:
  - `state / object-model structure`
- `observed`: strongest exact reason:
  - after `C-S-25`, the clearest remaining whole-kernel pressure is again the
    broad mixed stop-time object rather than the next evidence residue.

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_41.md` now
  records the clean-boundary family comparison after `C-S-25` and selects
  `state / object-model structure` as the winning family.

## 7. Hardening Review

- `observed`: this slice kept implementation paused at the clean boundary and
  did not continue by momentum.
- `inferred`: that is the correct move because the strongest remaining gain is
  now family selection, not immediate code.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: no live exact implementation artifact is selected yet.
- `inferred`: the next Phase C move should be one exact decision artifact
  inside the winning `state / object-model structure` family.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-c-s-25 family comparison"`

## 10. Final Verdict

- `observed`: Slice `C-F-41` reopens candidate comparison from the clean
  `C-S-25` boundary and selects `state / object-model structure` as the
  winning family-level next move.
- `inferred`: this is the right bounded next step because it keeps the kernel
  moving toward a smaller formal core instead of spending the slice on the next
  weaker evidence residue.
