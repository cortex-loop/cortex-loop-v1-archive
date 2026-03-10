# Kernel Math Slice C-S-20 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_20.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_20.md:60-213`
  identified one remaining inferred stop-object transport field: internal
  `StopPathOutcome.loop_similarity`.
- `observed`: the decision note required preserving outward `loop_similarity`,
  outward `loop_detected`, the `0.85` threshold, loop-warning behavior,
  canonical `stop_attempt_signature`, the hard verdict law, the bounded action
  set, and current objective-gap semantics.
- `observed`: before implementation, `loop_similarity` was still stored on
  `StopPathOutcome` in `cortex/stop_runtime.py:49-63`, even though the runtime
  only needed it after `run(...)` for outward metadata and response projection.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit `X_t = (B_t,
  D_t, M_t)` in `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete broad mixed outcome transport outside
  that state where possible in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the kernel note still classifies `stop_attempt_signature`,
  `objective_gap_signature`, and unchanged-attempt count as canonical
  memory-bearing primitives while treating `loop_similarity` as inferred
  (`docs/KERNEL_MATH_NOTE.md:232-243`,
  `docs/KERNEL_MATH_NOTE.md:335-337`).
- `inferred`: the honest move was to keep `loop_similarity` local to
  `run(...)` for warning behavior, then derive outward loop surfaces at the
  boundary from the prior and current canonical stop-attempt signatures.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `tests/test_gemini_hooks_bridge.py`
  - `tests/test_openai_app_server_bridge.py`
  - `tests/test_structure_boundaries.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_20.md`
  - `docs/KERNEL_MATH_SLICE_C_S_20_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.loop_similarity`
- `observed`: invariants that could not move:
  - outward `loop_similarity`
  - outward `loop_detected`
  - loop threshold `0.85`
  - loop-warning behavior
  - canonical `stop_attempt_signature`
  - hard verdict law
  - bounded action set
  - objective-gap taxonomy and unchanged-gap semantics
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - internal `StopPathOutcome.challenge_diagnostics`, because it still carries
    richer explanatory evidence used by repair targets and assisted prompt
    composition.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `loop_similarity` in
  `cortex/stop_runtime.py:49-62`.
- `observed`: `run(...)` still computes a local `loop_similarity` from the
  prior and current stop-attempt signatures in `cortex/stop_runtime.py:241-253`
  and uses the resulting `loop_detected` only for current warning behavior in
  `cortex/stop_runtime.py:330-338`.
- `observed`: the returned stop outcome now omits the inferred scalar in
  `cortex/stop_runtime.py:339-352`.
- `observed`: close-session metadata and stop response now derive outward
  `loop_similarity` and `loop_detected` from the prior session signature plus
  the current canonical `stop_attempt_signature` in
  `cortex/stop_runtime.py:355-450`,
  `cortex/stop_runtime.py:452-526`, and
  `cortex/stop_runtime.py:630-638`.
- `observed`: `core.on_stop(...)` now threads the already-available prior
  `stop_attempt_signature` from session metadata into those boundary helpers in
  `cortex/core.py:380-449`.
- `observed`: focused proof now locks that the internal field is absent while
  outward loop surfaces remain intact in
  `tests/test_stop_runtime.py:118-237`,
  `tests/test_stop_runtime.py:341-376`, and
  `tests/test_core.py:1068-1111`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not keep `loop_similarity` in parallel with another stored loop scalar.
- `observed`: the slice did not widen `stop_attempt_signature` into a richer
  transport object just to preserve the outward loop fields.
- `observed`: the slice did not move or weaken loop-warning behavior; the
  warning path still uses the local computed signal inside `run(...)`.
- `observed`: the derivation stayed bounded to stop-runtime/core boundary code
  and did not replay the hard verdict law or objective-gap controller.
- `inferred`: this is a real state/object-model compression slice because one
  stored inferred scalar disappeared and the surviving outward loop surfaces now
  derive from the canonical memory-bearing signature the repo already treats as
  primary.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_20.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-20`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
  - `16 passed in 0.07s`
- `python3 -m pytest -q tests/test_core.py -k "loop_detected or loop_similarity or objective_gap_state or stop_stage or challenge_coverage_missing or stop_runtime_context or observability"`
  - `2 passed, 82 deselected in 0.15s`
- `python3 -m pytest -q tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py`
  - `63 passed in 0.48s`
- `python3 -m pytest -q tests/test_structure_boundaries.py -k "stop_path_helpers_to_stop_modules"`
  - `1 passed, 5 deselected in 0.02s`

## 10. Final Verdict

- `observed`: Slice `C-S-20` removes internal
  `StopPathOutcome.loop_similarity` storage while preserving outward
  `loop_similarity`, outward `loop_detected`, current loop warnings, the
  `0.85` threshold, and canonical `stop_attempt_signature`.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
