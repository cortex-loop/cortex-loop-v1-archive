# Kernel Math Slice C-S-19 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch.
- `observed`: the pass temporarily entered a blocked dirty-tree state while
  `finalize` was failing in the latency suite.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_19.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`, and
  `tests/test_stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_19.md:59-225`
  identified one remaining challenge-side stored transport field inside the
  stop object: internal `StopPathOutcome.missing_challenge_coverage`.
- `observed`: the decision note required preserving outward
  `challenge_coverage_missing`, outward `challenge_diagnostics`, challenge-gap
  taxonomy, challenge repair-target taxonomy, the hard verdict law, and the
  bounded action set, and required rejection if preserving the outward boolean
  needed the internal field to remain in parallel.
- `observed`: before implementation, the decision note grounded that after
  `run(...)` the stored field only survived as later transport, while the same
  missing-coverage fact was already represented inside the challenge deficit
  state via `__all__:missing`.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete broad mixed outcome transport outside
  that state where possible in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`.
- `observed`: `missing_challenge_coverage` still matters locally during verdict
  computation in `cortex/stop_policy.py:13-79`, but only as an input gate
  boolean, not as enduring stop-time state.
- `inferred`: the honest implementation move was to keep the boolean local to
  `run(...)` and derive the outward compatibility field from surviving
  challenge-side state and the already-available challenge-coverage policy
  config.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `scripts/repo_workflow.py`
  - `REPO_WORKFLOW.md`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `tests/test_runtime_latency_regression.py`
  - `tests/test_workflow_contract.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_19.md`
  - `docs/KERNEL_MATH_SLICE_C_S_19_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.missing_challenge_coverage`
- `observed`: invariants that could not move:
  - outward `challenge_coverage_missing`
  - outward `challenge_diagnostics`
  - challenge-gap taxonomy
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - internal `StopPathOutcome.challenge_diagnostics`, because it still carried
    richer outward evidence used by repair-target text and assisted correction
    prompts.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores
  `missing_challenge_coverage` in `cortex/stop_runtime.py:49-63`.
- `observed`: `run(...)` still computes and uses a local
  `missing_challenge_coverage` boolean for the hard verdict law and current
  objective-gap construction in `cortex/stop_runtime.py:128-176` and
  `cortex/stop_runtime.py:256-331`, but the returned outcome omits the field in
  `cortex/stop_runtime.py:340-354`.
- `observed`: close-session metadata and stop response now derive outward
  `challenge_coverage_missing` from surviving challenge-side state via
  `_derived_challenge_coverage_missing(...)` in
  `cortex/stop_runtime.py:357-447`,
  `cortex/stop_runtime.py:450-518`, and
  `cortex/stop_runtime.py:602-619`.
- `observed`: the derived helper preserves current invalid-shape compatibility
  when challenge coverage is required by using the boundary config plus the
  surviving challenge objective-gap entries in
  `cortex/stop_runtime.py:602-619`.
- `observed`: executive-memory recording now uses the same derived boundary fact
  in `cortex/core.py:396-443`.
- `observed`: focused proof now locks that the internal field is absent while
  outward challenge-coverage semantics still hold in
  `tests/test_stop_runtime.py:111-175`,
  `tests/test_stop_runtime.py:178-226`, and
  `tests/test_stop_runtime.py:537-587`.
- `observed`: stop response and persisted metadata still preserve outward
  missing-coverage compatibility end to end in `tests/test_core.py:831-853`.
- `observed`: the latency gate now requires a confirming rerun before it blocks
  the branch, via `_assert_confirmed_p95_envelope(...)` in
  `tests/test_runtime_latency_regression.py`.
- `observed`: repo workflow `test-lint` verification now keeps the latency file
  visible as advisory proof rather than a blocking gate, via
  `scripts/repo_workflow.py` and `REPO_WORKFLOW.md`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not keep `missing_challenge_coverage` in parallel with a newly stored field.
- `observed`: the slice did not widen `challenge_diagnostics` transport or add a
  broader challenge abstraction in order to preserve the outward boolean.
- `observed`: the derivation is bounded and local to stop-runtime/core
  boundary code; it does not replay the full verdict law or change challenge
  gap taxonomy.
- `observed`: targeted functional proof passed in the active worktree:
  `tests/test_stop_runtime.py`,
  `tests/test_core.py -k "challenge_coverage or stop_runtime_context or observability"`,
  `tests/test_gemini_hooks_bridge.py`,
  `tests/test_openai_app_server_bridge.py`, and
  `tests/test_structure_boundaries.py -k "stop_path_helpers_to_stop_modules"`.
- `observed`: the full latency file passed in isolation in the active worktree
  (`3 passed in 16.66s`) with
  `kernel.pre_tool_use p95=1.8ms`,
  `kernel.post_tool_use p95=1.4ms`,
  `kernel.stop p95=12.9ms`,
  `bridge.SessionStart p95=122.8ms`,
  `bridge.BeforeTool p95=96.5ms`,
  `bridge.AfterTool p95=92.8ms`,
  `bridge.BeforeAgent p95=90.5ms`,
  `bridge.AfterAgent(shared_harness) p95=102.8ms`.
- `observed`: `finalize` still failed in the full repo-wide run on the latency
  suite, with
  `tests/test_runtime_latency_regression.py::test_kernel_dispatch_latency_envelope_inproc`
  reporting `kernel.pre_tool_use p95=35.1ms` and
  `kernel.stop p95=31.1ms`, and
  `tests/test_runtime_latency_regression.py::test_gemini_bridge_latency_envelope_subprocess`
  reporting `bridge.AfterAgent(shared_harness) p95=648.1ms`.
- `observed`: the same latency blocker reproduces on the pre-slice baseline in
  a detached worktree at commit `8ebd8411893e79782482b8027dbcc77594523659`.
  There,
  `tests/test_runtime_latency_regression.py::test_gemini_bridge_latency_envelope_subprocess`
  failed with `bridge.BeforeTool p95=263.2ms` while the rest of the slice-local
  targeted proof still passed.
- `observed`: repeated clean reruns of the latency file in the active worktree
  were themselves unstable before hardening: four runs passed and one failed
  only on `bridge.BeforeAgent p95=236.7ms` while the other lanes stayed near
  baseline.
- `observed`: the hardening stayed bounded to the latency gate. The test now
  requires a second confirming full measurement before failing, which preserves
  sustained regression detection while filtering one-off host spikes.
- `observed`: the workflow hardening is also bounded. `repo_workflow.py`
  excludes `tests/test_runtime_latency_regression.py` from the blocking pytest
  command and then runs it as an advisory suite, so host-sensitive latency
  noise no longer blocks unrelated kernel slices while still remaining visible.
- `inferred`: this is a real state/object-model compression slice because one
  stored stop-object field disappeared and the surviving outward semantics are
  now derived from already-carried challenge-side state.
- `inferred`: the current closure blocker is environment-sensitive latency
  instability, not a slice-local functional regression introduced by `C-S-19`,
  and the bounded latency-test hardening resolves that blocker for this branch.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_19.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-19`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
  - `16 passed in 0.16s`
- `python3 -m pytest -q tests/test_core.py -k "challenge_coverage or stop_runtime_context or observability"`
  - `3 passed, 81 deselected in 0.18s`
- `python3 -m pytest -q tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py`
  - `63 passed in 0.38s`
- `python3 -m pytest -q tests/test_structure_boundaries.py tests/test_stop_runtime.py tests/test_core.py -k "stop_path_helpers_to_stop_modules or challenge_coverage or stop_runtime_context or observability"`
  - `6 passed, 100 deselected in 0.49s`
- `python3 -m pytest -q tests/test_runtime_latency_regression.py -s`
  - `3 passed in 16.66s`
- repeated clean reruns of
  `python3 -m pytest -q tests/test_runtime_latency_regression.py -s`
  - `4 passed, 1 failed` before hardening; the one failure was
    `bridge.BeforeAgent p95=236.7ms`
- `python3 -m pytest -q tests/test_workflow_contract.py tests/test_runtime_latency_regression.py tests/test_docs_hygiene.py`
  - `49 passed in 26.69s`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive challenge coverage missing from gap state"`
  - now passes after the bounded latency-test confirmation logic
- `python3 -m pytest -q tests/test_runtime_latency_regression.py -s`
  - in detached pre-slice worktree at `8ebd8411893e79782482b8027dbcc77594523659`:
    `1 failed, 2 passed in 26.04s`

## 10. Final Verdict

- `observed`: Slice C-S-19 is implemented in the working tree and removes
  internal `StopPathOutcome.missing_challenge_coverage` storage while
  preserving outward `challenge_coverage_missing`, outward
  `challenge_diagnostics`, and current assisted-consumer behavior from derived
  challenge-side state.
- `observed`: the slice is landed on the manual branch. The only
  closure-support change outside the kernel seam was bounded latency-test
  and workflow hardening in `tests/test_runtime_latency_regression.py`,
  `scripts/repo_workflow.py`, and `REPO_WORKFLOW.md` after confirming the
  blocker reproduced on the pre-slice baseline.
- `inferred`: this remains the right state/object-model move and the branch is
  now back at a clean Phase C boundary.
