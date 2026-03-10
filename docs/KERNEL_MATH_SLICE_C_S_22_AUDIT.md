# Kernel Math Slice C-S-22 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-28`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_22.md`
- live code in `cortex/stop_runtime.py`, `cortex/challenges.py`,
  `tests/test_stop_runtime.py`, `tests/test_core.py`, and
  `tests/test_openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-28`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: `StopPathOutcome` still carried both `challenge_report` and
  `challenge_diagnostics` in `cortex/stop_runtime.py:49-61`.
- `observed`: when `challenge_report` existed, `run(...)` still copied
  `challenge_report.diagnostics` into `challenge_diagnostics` in
  `cortex/stop_runtime.py:143-157`.
- `observed`: `ChallengeReport` already owned the report-present diagnostics in
  `cortex/challenges.py:27-39`.
- `observed`: outward stop metadata and response payloads still serialized
  `outcome.challenge_diagnostics` directly in
  `cortex/stop_runtime.py:392-449` and `cortex/stop_runtime.py:497-543`.
- `inferred`: that made the report-present path a true overlapping stop-object
  projection, while the no-report path remained the bounded humane fallback.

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
- `inferred`: the smallest honest move was to stop storing report-present
  challenge diagnostics on the outcome and derive effective outward diagnostics
  from `challenge_report` when it already exists, while keeping the no-report
  fallback untouched.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_22.md`
  - `docs/KERNEL_MATH_SLICE_C_S_22_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - parallel storage of `challenge_report.diagnostics` on
    `StopPathOutcome.challenge_diagnostics` when `challenge_report` is present
- `observed`: invariants that could not move:
  - outward `challenge_diagnostics`
  - outward `challenge_report.diagnostics`
  - no-report challenge diagnostics
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - `StopPathOutcome.warnings`, because it is a broader outward messaging
    surface rather than a duplicated report-present stop-object projection.

## 6. Implementation

- `observed`: `run(...)` no longer copies `challenge_report.diagnostics` into
  `challenge_diagnostics` when a report exists in
  `cortex/stop_runtime.py:143-157`.
- `observed`: the returned stop outcome now keeps `challenge_diagnostics` only
  for the no-report fallback path in `cortex/stop_runtime.py:337-349`.
- `observed`: `_effective_challenge_diagnostics(...)` now derives the outward
  effective diagnostics from `challenge_report.diagnostics` when present, and
  otherwise falls back to stored no-report diagnostics in
  `cortex/stop_runtime.py:627-633`.
- `observed`: close-session metadata and response payload now serialize the
  derived effective diagnostics rather than the raw stored field in
  `cortex/stop_runtime.py:382-396` and `cortex/stop_runtime.py:487-500`.
- `observed`: repair targets now consume the same derived effective diagnostics
  in `cortex/stop_runtime.py:702-715`.
- `observed`: focused proof now locks that report-present `run(...)` leaves the
  stored field empty while outward metadata and response payloads still expose
  the canonical diagnostics in `tests/test_stop_runtime.py:653-746`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not require broader challenge-object redesign or extra config threading.
- `observed`: the no-report missing/invalid-shape path is unchanged and still
  drives outward `challenge_diagnostics` through the stored fallback field in
  `tests/test_stop_runtime.py:616-650`.
- `observed`: assisted bridge consumers remain satisfied because the outward
  `challenge_diagnostics` payload shape is unchanged, as covered by
  `tests/test_openai_app_server_bridge.py`.
- `inferred`: this is a real state/object compression slice because one
  overlapping report-present projection disappeared and the surviving outward
  explanation now derives from the canonical report object.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_22.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-22`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py`
  - `19 passed in 0.17s`
- `python3 -m pytest -q tests/test_core.py -k "challenge_coverage or challenge_diagnostics or stop_runtime_context"`
  - `2 passed, 82 deselected in 0.15s`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
  - `63 passed in 0.14s`

## 10. Final Verdict

- `observed`: Slice `C-S-22` removes the report-present parallel transport of
  `challenge_report.diagnostics` on `StopPathOutcome.challenge_diagnostics`
  while preserving outward `challenge_diagnostics`, no-report fallback
  diagnostics, and challenge repair guidance.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
