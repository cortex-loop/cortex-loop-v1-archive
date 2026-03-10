# Kernel Math Slice C-S-23 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-32`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_23.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `tests/test_stop_runtime.py`, `tests/test_core.py`, and
  `tests/test_openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-32`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: `StopPathOutcome` still carried `warnings` in
  `cortex/stop_runtime.py:49-61`.
- `observed`: `run(...)` still accumulated warnings from stop-contract,
  challenge, requirement, truth, invariant, and loop/objective-gap facts in
  `cortex/stop_runtime.py:105-175` and `cortex/stop_runtime.py:330-340`.
- `observed`: `core.on_stop(...)` still returned warnings only by reading
  `stop_outcome.warnings` in `cortex/core.py:439-447`.
- `observed`: the no-report `challenge_diagnostics` fallback still carried
  humane explanatory text and payload-shape detail in
  `cortex/stop_runtime.py:127-175` and `cortex/challenges.py:139-159`.
- `inferred`: that made `warnings` a true stored outward consequence, while
  the no-report challenge fallback remained a bounded humane evidence surface.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove overlapping stop-object projections
  that are already downstream of canonical state in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`.
- `observed`: the hard verdict law remains bounded in
  `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains unchanged in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to stop storing warnings on the
  outcome and derive them at the response boundary from already-carried inputs,
  while leaving no-report challenge diagnostics untouched.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_23.md`
  - `docs/KERNEL_MATH_SLICE_C_S_23_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.warnings` transport
- `observed`: invariants that could not move:
  - outward `warnings`
  - warning wording and ordering
  - strict message-fallback warning
  - no challenge-coverage warning
  - requirement and truth warning wording
  - loop/objective-gap warning wording
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - the no-report `challenge_diagnostics` fallback transport, because it still
    carries humane explanatory evidence and invalid-shape payload detail rather
    than a duplicated outward consequence.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `warnings` in
  `cortex/stop_runtime.py:49-60`.
- `observed`: `run(...)` no longer accumulates or transports a local warnings
  list in `cortex/stop_runtime.py:103-331`.
- `observed`: `StopPathRunner.response_warnings(...)` now derives outward
  warnings from `stop_contract`, carried stop evidence, and bounded loop/objective
  facts in `cortex/stop_runtime.py:177-189` and
  `cortex/stop_runtime.py:616-682`.
- `observed`: `core.on_stop(...)` now returns warnings from the derived
  boundary helper rather than reading a stored outcome field in
  `cortex/core.py:439-452`.
- `observed`: focused proof now locks that `StopPathOutcome` no longer exposes
  the field while warning output still derives correctly in
  `tests/test_stop_runtime.py:201-278`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not require new warning-source scaffolding on the stop object.
- `observed`: the no-report challenge fallback is unchanged and still drives
  outward challenge diagnostics and repair-target gap descriptions.
- `observed`: core integration tests for structured-stop warnings, missing
  challenge warnings, requirement warnings, truth warnings, and loop/objective
  warnings still pass through the current outward response surface.
- `inferred`: this is a real state/object compression slice because one stored
  outward consequence disappeared and the surviving outward explanation now
  derives from existing stop inputs.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_23.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-23`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "warnings or stop_runtime_context or challenge_coverage_missing or structured_stop or objective_gap or requirement_audit or truth_claims"`
  - `25 passed, 80 deselected in 1.20s`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
  - `63 passed in 0.12s`

## 10. Final Verdict

- `observed`: Slice `C-S-23` removes internal `StopPathOutcome.warnings`
  transport while preserving outward warning behavior and ordering.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
