# Kernel Math Slice C-B-9 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-30`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_9.md`
- live code in `cortex/challenges.py`, `cortex/stop_runtime.py`,
  `cortex/stop_signals.py`, and `cortex/stop_policy.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-30`, the branch had one live exact implementation
  target inside the `evidence / deficit representation` family rather than a
  fresh candidate question.
- `observed`: no-report challenge diagnostics already carried typed
  `ObjectiveGapEntry` values in `gap_entries` in `cortex/challenges.py:139-160`.
- `observed`: `build_objective_gap_signature(...)` still took
  `challenge_diagnostics` as the no-report challenge deficit carrier in
  `cortex/stop_signals.py:58-80`.
- `observed`: `_challenge_gap_entries(...)` still rebuilt no-report challenge
  deficits from `challenge_diagnostics[*]["gap_entries"]` through
  `_diagnostic_gap_entries(...)` in `cortex/stop_signals.py:223-225` and
  `cortex/stop_signals.py:283-287`.
- `observed`: outward `challenge_diagnostics` still mattered to humane stop
  explanation and repair-target guidance in `cortex/stop_runtime.py:382-396`,
  `cortex/stop_runtime.py:487-500`, and `cortex/stop_runtime.py:702-832`.
- `inferred`: that made the no-report challenge deficit path a live internal
  representation defect in the challenge side of `D_t`, not merely an outward
  compatibility contract.

## 4. First-Principles Framing

- `observed`: the ideal formal target still defines irreducible stop-time state
  as `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove reparsing/duplicated deficit
  derivation where canonical typed state already exists in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to source no-report challenge gap
  entries directly and feed them into objective-gap assembly, while leaving
  outward challenge diagnostics as a humane boundary surface.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/challenges.py`
  - `cortex/stop_runtime.py`
  - `cortex/stop_signals.py`
  - `tests/test_stop_signals.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_9.md`
  - `docs/KERNEL_MATH_SLICE_C_B_9_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - internal use of `challenge_diagnostics[*]["gap_entries"]` as the no-report
    challenge deficit carrier into `_challenge_gap_entries(...)`
  - `_diagnostic_gap_entries(...)` in `cortex/stop_signals.py`
  - the `challenge_diagnostics` objective-gap input path that existed only to
    reconstruct no-report challenge deficits
- `observed`: invariants that could not move:
  - outward `challenge_diagnostics`
  - outward `challenge_coverage_missing`
  - no-report humane diagnostic wording
  - challenge taxonomy
  - challenge repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - outward truth / requirement `gap_entries` compatibility removal, because
    that is now mainly outward contract churn rather than the strongest live
    internal deficit seam.

## 6. Implementation

- `observed`: `ChallengeEnforcer` now exposes canonical typed no-report gap
  entry helpers in `cortex/challenges.py:163-169`, and the no-report
  diagnostics now reuse those helpers in `cortex/challenges.py:139-160`.
- `observed`: `StopPathRunner.run(...)` now tracks direct typed
  `challenge_gap_entries` for invalid and missing challenge coverage in
  `cortex/stop_runtime.py:125-175`.
- `observed`: `build_objective_gap_signature(...)` now consumes
  `challenge_gap_entries` instead of `challenge_diagnostics` in
  `cortex/stop_signals.py:58-80`.
- `observed`: `_challenge_gap_entries(...)` now reads no-report challenge
  deficits directly from typed entries, and `_diagnostic_gap_entries(...)` is
  gone from `cortex/stop_signals.py:218-239`.
- `observed`: proof now locks all three sides of the seam:
  - no-report challenge deficit assembly now reads direct typed entries in
    `tests/test_stop_signals.py:492-537`
  - `run(...)` now produces the missing challenge deficit directly in
    `tests/test_stop_runtime.py:669-686`
  - outward stop payload still shows the same missing challenge diagnostics and
    challenge objective-gap signature in `tests/test_core.py:831-840`

## 7. Hardening Review

- `observed`: outward challenge diagnostics still use the same gap descriptions
  and outward serialized `gap_entries` in `cortex/stop_runtime.py:382-396` and
  `cortex/stop_runtime.py:487-500`; this slice only changed the internal
  challenge deficit carrier into `D_t`.
- `observed`: challenge repair-target construction still consumes the same
  outward-effective challenge diagnostics in `cortex/stop_runtime.py:702-832`.
- `inferred`: this is a real evidence / deficit representation slice because it
  removes one duplicated no-report challenge-deficit transport and one helper
  that existed only to reconstruct that transport, without changing stop-policy
  verdict semantics or humane outward diagnostics.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_9.md` is now consumed
  decision provenance rather than a live next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime behavior did not materially change.
- `inferred`: fresh candidate comparison should reopen before any further Phase
  C implementation rather than assuming the next seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_signals.py`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "challenge_gap_entries or challenge_coverage_missing or stop_runtime_context or challenge_diagnostics"`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: route no-report challenge deficits directly"`

## 10. Final Verdict

- `observed`: Slice `C-B-9` removed internal use of
  `challenge_diagnostics[*]["gap_entries"]` as the no-report challenge deficit
  carrier, deleted `_diagnostic_gap_entries(...)`, and preserved outward
  challenge diagnostics compatibility.
- `inferred`: this makes the no-report challenge side of `D_t` more canonical
  without widening into challenge-object redesign or outward contract churn.
