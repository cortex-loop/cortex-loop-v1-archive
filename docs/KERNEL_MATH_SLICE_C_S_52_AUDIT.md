# C-S-52 Audit — shrink returned invariant evidence carrier

Date: 2026-03-11

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded implementation slice under the active kernel-first pre-critique
  program

`repo / workflow state`

- `observed`: branch `codex/kernel-math-method-hardening`
- `observed`: explicit non-session manual branch
- `observed`: local `main` still differs from `origin/main`
- `observed`: release remains parked and subordinate

`authority surfaces read`

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

`clean-boundary read`

- `observed`: after `C-S-51`, the returned kernel boundary already had explicit
  state, transition, and reduced claim carriers, and requirement/truth evidence
  had already been reduced to the surviving report/warning witness surface.
- `observed`: the strongest remaining live primitive was not inside
  `kernel.claims` or the shared outward claim projection; it was inside the
  returned evidence boundary, where `run(...)` still packed a sanitized
  `InvariantReport`-shaped carrier into `StopPathEvidence` even though the
  dead compatibility fields no longer drove kernel meaning after evaluation.
- `inferred`: that made evidence/output packaging stronger than the next
  theorem-facing or semantic-compression candidate from the true post-`C-S-51`
  boundary.

`candidate comparison`

- `A` lost: the strongest theorem/proof-facing move was deficit
  soundness/canonicality, but no bounded proof surface at this boundary beat the
  live returned-invariant primitive.
- `B` lost: no stronger critic-visible primitive remained inside the returned
  kernel object itself than the surviving invariant evidence scaffolding.
- `C` won: shrink the returned invariant evidence carrier to the surviving
  result/diagnostic witness surface and stop returning broader sanitized
  compatibility-object shape.

`chosen seam`

- replace post-run returned `InvariantReport` transport inside
  `StopPathEvidence` with a smaller explicit evidence carrier;
- preserve only the invariant result/diagnostic witness surface still needed
  for outward repair and report projection;
- prove that the internal returned evidence boundary no longer exposes dead
  `configured_paths`, `ok`, `had_errors`, or `recommend_revert` scaffolding.

`target files`

- `cortex/stop_runtime.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive expected to disappear`

- sanitized post-run `InvariantReport` compatibility scaffolding carried through
  the returned evidence boundary

`invariants that must not move`

- `StopPathOutcome(kernel=..., evidence=...)` remains the returned shape
- `StopPathKernelBoundary(state, transition, claims)` remains the returned
  kernel boundary carrier
- outward payload fields and adapter-facing meaning remain materially unchanged
- invariant results and diagnostics remain available for repair and outward
  witness projection

`what changed`

- `observed`: `StopPathEvidence.invariant_report` is now
  `StopPathInvariantEvidence(results, diagnostics)` rather than a broader
  `InvariantReport` compatibility object in `cortex/stop_runtime.py:70-106`
- `observed`: `StopPathRunner.run(...)` now returns only that smaller invariant
  witness surface in `cortex/stop_runtime.py:340-363`
- `observed`: invariant serialization and repair helpers now derive
  `configured_paths`, `ok`, `had_errors`, and `recommend_revert` at the
  boundary instead of transporting them post-run inside returned evidence in
  `cortex/stop_runtime.py:879-948` and `cortex/stop_runtime.py:1327-1353`
- `observed`: focused tests now prove the returned evidence boundary no longer
  exposes dead invariant compatibility fields while outward payload
  compatibility stays intact in `tests/test_stop_runtime.py:497-893`,
  `tests/test_stop_runtime.py:896-1030`, and
  `tests/test_stop_runtime.py:2188-2286`

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py -k "invariant"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice does not prove a new theorem by itself, but it removes
  one live packaging primitive from the returned evidence boundary.
- `observed`: the returned invariant evidence boundary now keeps only the
  surviving invariant result/diagnostic witness surface instead of broader
  sanitized compatibility-object shape.
- `inferred`: that makes the `K/E/C/O` partition sharper before outside critique
  without widening into adapter redesign or another kernel-object rewrite.
