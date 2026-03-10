# Kernel Math Slice C-F-67 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree after `C-F-66`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remain outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_66.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/invariants.py`, `cortex/core.py`

## 3. Current Grounded Reality

- `observed`: `C-F-66` already said the strongest remaining family was
  `state / object-model structure`.
- `observed`: the returned stop object still transports nested
  `invariant_report` in `cortex/stop_runtime.py:55-65`.
- `observed`: inside that nested report, `configured_paths` still ride
  post-run in `cortex/stop_runtime.py:858`, even though they are already
  canonical invariant configuration in `cortex/invariants.py:92` and
  `cortex/genome.py:199`.
- `observed`: raw invariant `results` still carry humane and adapter-facing
  evidence and remain actively consumed for outward explanation and repair
  targets in `cortex/stop_runtime.py:823-865` and
  `cortex/stop_runtime.py:1318-1324`.
- `inferred`: from this boundary, post-run `configured_paths` are the cleanest
  surviving invariant-side explanatory transport that still beats closure.

## 4. First-Principles Framing

- `observed`: the next slice must still beat closure explicitly from the clean
  boundary under `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md:172-187`.
- `inferred`: a valid next move should remove explanatory transport that can be
  projected from canonical configuration, while preserving raw invariant
  evidence that adapters and humane explanation still need.
- `inferred`: that makes `configured_paths` smaller and cleaner than a broader
  `results` removal.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_37.md`
  - `docs/KERNEL_MATH_SLICE_C-F-67_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact seam:
  - select the next exact state/object slice after `C-F-66`
- `observed`: compared candidates:
  - post-run `InvariantReport.configured_paths` transport
  - post-run `InvariantReport.results` transport
  - closure
- `observed`: primitive expected to disappear if the winner lands:
  - post-run transport of `InvariantReport.configured_paths` through the
    returned stop object

## 6. Implementation

- `observed`: no runtime code changed in this slice.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_37.md` now records the
  exact next implementation artifact from the clean `C-F-66` boundary.
- `observed`: the note keeps closure as an explicit challenger and rejects the
  broader raw-results seam as not minimal enough from this boundary.

## 7. Hardening Review

- `observed`: the `configured_paths` winner is still bounded because the same
  outward value can be rebuilt from canonical invariant configuration.
- `observed`: the broader `results` candidate still carries too much humane and
  adapter-facing evidence to be the smallest honest next cut.
- `inferred`: closure still loses because the residual-seam gate does not pass
  while this smaller bounded invariant-side slice remains.

## 8. Closure Review

- `observed`: this pass did not declare closure.
- `observed`: closure was considered explicitly and lost on the residual-seam
  gate.
- `observed`: the branch remains at a clean slice boundary after this pass, but
  now with one live exact implementation artifact selected.

## 9. Verification Commands

- `git status --short --branch`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next invariant path slice"`

## 10. Final Verdict

- `observed`: `C-S-37` is now the live next implementation artifact from the
  clean `C-F-66` boundary.
- `inferred`: this is the strongest surviving bounded stop-object compression
  seam because it removes one more redundant post-run invariant explanatory
  transport without widening into raw invariant-evidence redesign.
