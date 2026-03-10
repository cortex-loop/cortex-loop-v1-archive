# Kernel Math Slice C-S-34 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-59`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_34.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/invariants.py`, `cortex/stop_runtime.py`,
  `cortex/core.py`, and related tests

## 3. Current Grounded Reality

- `observed`: after `C-F-59`, the branch had one live exact implementation
  artifact: `C-S-34`.
- `observed`: the returned stop object still transported
  `InvariantReport.ok` through `cortex/stop_runtime.py:314-317`.
- `observed`: post-run readers still consumed `outcome.invariant_report.ok`
  for metadata, warnings, repair-target construction, and verdict
  recomputation in `cortex/stop_runtime.py:367-388`,
  `cortex/stop_runtime.py:700-704`,
  `cortex/stop_runtime.py:885-909`,
  `cortex/stop_runtime.py:1235-1242`, and `cortex/core.py:398`.
- `observed`: canonical invariant outcome truth already survived in
  `InvariantReport.results` and `InvariantRunner.run(...)` in
  `cortex/invariants.py:35-52` and `cortex/invariants.py:104-121`.
- `observed`: custom failure cases with no invariant `results` but with
  non-empty `diagnostics` still existed in test doubles such as
  `tests/test_core.py:1973-1983`.

## 4. First-Principles Framing

- `observed`: the target remains explicit stop-time state
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `inferred`: the smallest honest cut was to stop transporting invariant `ok`
  post-run while preserving outward invariant truth by deriving it from
  invariant `results`, with a diagnostics fallback for custom no-result
  failure cases.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_34.md`
  - `docs/KERNEL_MATH_SLICE_C_S_34_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: primitive expected to disappear:
  - post-run `InvariantReport.ok` transport
- `observed`: strongest exact reason:
  - the boolean no longer carried unique post-run kernel truth once invariant
    result assembly had completed.

## 6. Implementation

- `observed`: `cortex/invariants.py` now derives outward invariant `ok` from
  canonical `results`, with diagnostics preserving custom no-result failure
  behavior.
- `observed`: `cortex/stop_runtime.py` now sanitizes the returned invariant
  report to `ok=False` after pre-return stop-state assembly.
- `observed`: post-run metadata, warning aggregation, repair-target
  construction, and verdict recomputation now use one derived invariant-ok
  helper instead of the stored nested field.
- `observed`: focused proof was added in `tests/test_stop_runtime.py`.

## 7. Hardening Review

- `observed`: the slice removed one redundant nested post-run boolean without
  widening into invariant-report redesign.
- `observed`: direct `InvariantRunner.run(...)` behavior remains unchanged;
  only the returned stop object is sanitized after stop-state assembly.
- `observed`: the diagnostics fallback preserves the custom no-result failure
  shape already exercised by the advisory invariant core test.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: no live exact implementation artifact remains yet.
- `inferred`: the next Phase C move should be fresh clean-boundary candidate
  comparison, not another implementation slice by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py -k "invariant_ok or invariant_had_errors or stop_runtime_context"`
- `python3 -m pytest -q tests/test_core.py -k "invariant_failure_blocks_even_in_advisory_mode or truth_claims or stop_runtime_context or objective_gap or requirement_audit"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive invariant ok at the boundary"`

## 10. Final Verdict

- `observed`: Slice `C-S-34` removed post-run `InvariantReport.ok` transport
  from the returned stop object.
- `observed`: outward invariant `ok` remained intact through result-derived
  serialization plus diagnostics fallback for no-result failure cases.
- `inferred`: this is a valid bounded compression of the returned kernel
  object and keeps the branch moving toward a decently small formal core.
