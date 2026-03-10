# Kernel Math Slice C-S-36 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remained an intentional non-session manual branch, so the
  correct workflow stayed `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the pass began from a clean tree after `C-F-65`.
- `observed`: local `main` still differs from `origin/main`; publish and
  reconcile remain outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_36.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/invariants.py`, and
  `tests/test_stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-65`, the branch carried one live exact implementation
  artifact: `C-S-36`, remove post-run `InvariantReport.diagnostics` transport.
- `observed`: post-run result-backed `InvariantReport.diagnostics` still rode
  on the returned stop object in `cortex/stop_runtime.py:314-317`.
- `observed`: those diagnostics were only consumed post-run for outward
  serialization and derived invariant `ok` replay in
  `cortex/stop_runtime.py:806-842` and `cortex/core.py:421-424`.
- `observed`: canonical invariant `results` already survived in
  `InvariantReport.results`, and `_invariant_diagnostic(...)` could rebuild the
  same structured explanation from those results in `cortex/invariants.py:273-278`.

## 4. First-Principles Framing

- `observed`: humane and adapter-facing invariant explanation should become a
  projection from canonical invariant evidence rather than a second stored
  post-run layer.
- `inferred`: the smallest honest repair was to strip the returned diagnostics
  list after stop-state assembly and derive outward diagnostics from invariant
  `results`.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_36.md`
  - `docs/KERNEL_MATH_SLICE_C_S_36_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive removed:
  - post-run `InvariantReport.diagnostics` transport through the returned stop
    object

## 6. Implementation

- `observed`: `run(...)` now sanitizes returned result-backed
  `InvariantReport.diagnostics` to `[]` after stop-state assembly, while
  preserving a no-result diagnostics fallback.
- `observed`: `_derived_invariant_report_diagnostics(...)` now rebuilds outward
  invariant diagnostics from canonical invariant `results`.
- `observed`: `_derived_invariant_report_ok(...)` and
  `_serialize_invariant_report(...)` now consume that derived diagnostics view
  instead of stored post-run diagnostics.

## 7. Verification

- `python3 -m pytest -q tests/test_stop_runtime.py -k "invariant or stop_runtime_context"`
- `python3 -m pytest -q tests/test_core.py -k "truth_claims or stop_runtime_context or objective_gap or requirement_audit"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive invariant diagnostics at the boundary"`

## 8. Final Verdict

- `observed`: `C-S-36` removed result-backed post-run
  `InvariantReport.diagnostics` transport from the returned stop object.
- `observed`: outward invariant diagnostics remained stable through derived
  serialization from canonical invariant results, while no-result fallback
  diagnostics remained intact.
- `observed`: the branch returned to a clean slice boundary after the slice
  landed.
