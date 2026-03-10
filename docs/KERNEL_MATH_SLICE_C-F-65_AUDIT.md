# Kernel Math Slice C-F-65 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree after `C-F-64`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remain outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_64.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/invariants.py`, `cortex/core.py`

## 3. Current Grounded Reality

- `observed`: `C-F-64` already said the strongest remaining family was
  `state / object-model structure`.
- `observed`: the returned stop object still transports top-level nested
  `challenge_report`, `invariant_report`, `requirement_audit`, and
  `truth_claims` in `cortex/stop_runtime.py:55-65`.
- `observed`: inside `invariant_report`, post-run `ok`, `had_errors`, and
  `recommend_revert` are already sanitized in `cortex/stop_runtime.py:314-317`,
  but `diagnostics` still survive post-run.
- `observed`: post-run invariant diagnostics are only consumed for outward
  serialization and derived invariant `ok` replay in
  `cortex/stop_runtime.py:806-842` and `cortex/core.py:421-424`.
- `observed`: canonical invariant results already survive in
  `InvariantReport.results`, and `_invariant_diagnostic(...)` can rebuild the
  structured explanation from those results in `cortex/invariants.py:273-278`.
- `inferred`: from this boundary, post-run `InvariantReport.diagnostics` is the
  cleanest surviving bounded seam that still beats closure.

## 4. First-Principles Framing

- `observed`: the next slice must still beat closure explicitly from a clean
  boundary under `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:172-187`.
- `inferred`: a valid next slice must make humane/adaptor-facing explanation
  more clearly a projection from canonical kernel evidence rather than a second
  stored post-run layer.
- `inferred`: that makes the broader `InvariantReport.results` seam too large
  from this boundary, while one more bounded invariant-side explanation list
  still looks honest.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_36.md`
  - `docs/KERNEL_MATH_SLICE_C-F-65_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact seam:
  - select the next exact state/object slice after `C-F-64`
- `observed`: compared candidates:
  - post-run `InvariantReport.diagnostics` transport
  - post-run `InvariantReport.results` transport
  - closure
- `observed`: primitive expected to disappear if the winner lands:
  - post-run transport of `InvariantReport.diagnostics` through the returned
    stop object

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_36.md` now records the
  exact next implementation artifact from the clean `C-F-64` boundary.
- `observed`: the note keeps closure as an explicit challenger and rejects the
  broader raw-result seam as not minimal enough yet.

## 7. Hardening Review

- `observed`: the diagnostics-side winner is still bounded because the outward
  explanation can be recovered from invariant `results` via
  `_invariant_diagnostic(...)`.
- `observed`: the broader `InvariantReport.results` candidate still carries too
  much humane and adapter-facing evidence to be the smallest honest next cut.
- `inferred`: closure still loses because the residual-seam gate does not pass
  while this smaller bounded invariant slice remains.

## 8. Closure Review

- `observed`: this pass did not declare closure.
- `observed`: closure was considered explicitly and lost on the residual-seam
  gate.
- `observed`: the branch remains at a clean slice boundary after this pass, but
  now with one live exact implementation artifact selected.

## 9. Verification Commands

- `git status --short --branch`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next invariant diagnostics slice"`

## 10. Final Verdict

- `observed`: `C-S-36` is now the live next implementation artifact from the
  clean `C-F-64` boundary.
- `inferred`: this is the strongest surviving bounded stop-object compression
  seam because it removes one more redundant post-run invariant explanation
  transport without widening into broader report transport redesign.
