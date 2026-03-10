# Kernel Math Slice C-S-33 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-57`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_33.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/invariants.py`, `cortex/stop_runtime.py`,
  `cortex/core.py`, and `tests/test_stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-57`, the branch had one live exact implementation
  artifact: `C-S-33`.
- `observed`: the returned stop object still transported
  `InvariantReport.had_errors` through `cortex/stop_runtime.py:314-317`.
- `observed`: no post-run kernel reader in `cortex/stop_runtime.py` or
  `cortex/core.py` consumed `outcome.invariant_report.had_errors`.
- `observed`: outward `invariant_report` still serialized `had_errors`
  directly from the nested field in `cortex/invariants.py:44-52`.
- `observed`: invariant `results` already preserved the same error truth in
  `cortex/invariants.py:100-120`.

## 4. First-Principles Framing

- `observed`: the target remains explicit stop-time state
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `inferred`: from this boundary, the smallest honest cut was to stop
  transporting `had_errors` post-run while preserving outward invariant-report
  compatibility by deriving the field from canonical `results`.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_33.md`
  - `docs/KERNEL_MATH_SLICE_C_S_33_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: primitive expected to disappear:
  - post-run `InvariantReport.had_errors` transport
- `observed`: strongest exact reason:
  - the boolean no longer carried unique post-run kernel truth once invariant
    `results` had been assembled.

## 6. Implementation

- `observed`: `cortex/stop_runtime.py` now sanitizes the returned invariant
  report to `had_errors=False` after pre-return stop-state assembly.
- `observed`: `cortex/invariants.py` now derives outward `had_errors` from
  canonical `results` during `to_dict()` serialization.
- `observed`: focused proof was added in `tests/test_stop_runtime.py`.

## 7. Hardening Review

- `observed`: the slice removed one redundant nested post-run boolean without
  widening into invariant-report redesign.
- `observed`: direct `InvariantRunner.run(...)` behavior remains unchanged;
  only the returned stop object is sanitized after stop-state assembly.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: no live exact implementation artifact remains yet.
- `inferred`: the next Phase C move should be fresh clean-boundary candidate
  comparison, not another implementation slice by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py -k "invariant_had_errors or stop_runtime_context"`
- `python3 -m pytest -q tests/test_core.py -k "truth_claims or stop_runtime_context or objective_gap or requirement_audit"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive invariant error state at the boundary"`

## 10. Final Verdict

- `observed`: Slice `C-S-33` removed post-run `InvariantReport.had_errors`
  transport from the returned stop object.
- `observed`: outward `invariant_report.had_errors` remained intact through
  report-derived serialization.
- `inferred`: this is a valid bounded compression of the returned kernel object
  and keeps the branch moving toward a decently small formal core.
