# Kernel Math Slice C-F-31 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-B-9`.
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
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/requirements.py`, `cortex/retry.py`, and `cortex/graveyard.py`

## 3. Current Grounded Reality

- `observed`: after `C-B-9`, the branch returned to a clean slice boundary with
  no live next implementation artifact selected yet.
- `observed`: no-report challenge deficits now reach objective-gap assembly
  through direct typed `challenge_gap_entries` in
  `cortex/stop_runtime.py:125-175` and `cortex/stop_signals.py:218-239`.
- `observed`: `StopPathOutcome` remains a broad mixed bundle in
  `cortex/stop_runtime.py:49-61`.
- `observed`: many outward stop/control and metadata fields are already derived
  at the boundary in `cortex/stop_runtime.py:372-452` and
  `cortex/stop_runtime.py:467-543`.
- `observed`: the strongest remaining evidence-family seams are now outward
  string compatibility in `cortex/requirements.py:217-250`, partial deficit
  unification across challenge/requirement/truth surfaces in
  `cortex/challenges.py:139-163`, `cortex/stop_signals.py:218-267`, and
  `cortex/requirements.py:217-250`, and broader heterogeneous deficit assembly
  in `cortex/stop_runtime.py:125-255`.
- `observed`: the strongest surviving state/object seams are the still-broad
  `StopPathOutcome`, no-report fallback `challenge_diagnostics`, and the mixed
  `warnings` surface in `cortex/stop_runtime.py:106-175`,
  `cortex/stop_runtime.py:330-340`, and `cortex/stop_runtime.py:630-636`.
- `observed`: the main heuristics remain hand-set in `cortex/retry.py:15-21`,
  `cortex/graveyard.py:121-133`, and `cortex/stop_runtime.py:693-702`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to consume the next local
  candidate (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-537`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)`, and later slices should remove broad mixed transport and overlapping
  projections not truly part of that state
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).
- `observed`: the current-cycle plan still requires clean-boundary
  re-evaluation against whole-kernel elegance, movement toward the intended
  mathematical object, and the humane-executive / hard-enforcement mission
  (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`).
- `inferred`: from the clean `C-B-9` boundary, the next honest move was to ask
  whether the strongest remaining whole-kernel pressure had shifted back from
  deficit representation to the still-broad stop-time object.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_31.md`
  - `docs/KERNEL_MATH_SLICE_C-F-31_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared families:
  - `state / object-model structure`
  - `evidence / deficit representation`
  - `heuristic / policy rationalization`
- `observed`: selected winner:
  - `state / object-model structure`
- `observed`: strongest family-level reason:
  - after `C-B-9`, the next strongest bounded whole-kernel pressure is again
    the still-broad stop object rather than the next evidence compatibility
    seam.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_31.md` now
  reopens candidate comparison from the clean `C-B-9` boundary under the
  explicit kernel-truth vs host-envelope-truth rule.
- `observed`: the note selects `state / object-model structure` because
  `StopPathOutcome` is still broader than the intended stop-time object, while
  recent evidence-family gains made the nearest surviving evidence seams less
  compelling bounded wins from this boundary.
- `observed`: the note leaves implementation for the next exact state/object
  decision slice and names the target surfaces in `cortex/stop_runtime.py`.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the comparison stayed within the three live remaining families
  rather than reopening broad campaign strategy.
- `observed`: the winning family was selected using the current clean-boundary
  rule and the kernel-truth vs host-envelope-truth distinction now carried by
  active authority docs.
- `inferred`: this is the smallest honest move that re-centers Phase C on
  whole-kernel elegance after `C-B-9` instead of letting the next evidence
  micro-slice win by inertia.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch still has no live exact implementation artifact yet.
- `inferred`: the next Phase C move should be one exact state/object-model
  decision artifact, not implementation by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: reopen post-b9 family comparison"`

## 10. Final Verdict

- `observed`: Slice `C-F-31` reopens the remaining families from the clean
  `C-B-9` boundary and selects `state / object-model structure` as the next
  honest family-level move.
- `inferred`: this is the right next move for Cortex because it best serves
  whole-kernel elegance, movement toward explicit `B_t`, `D_t`, and `M_t`, and
  the repo's humane-executive / hard-enforcement product mission.
