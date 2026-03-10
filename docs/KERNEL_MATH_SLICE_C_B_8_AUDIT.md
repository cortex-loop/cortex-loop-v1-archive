# Kernel Math Slice C-B-8 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-26`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_8.md`
- live code in `cortex/challenges.py`, `cortex/stop_signals.py`,
  `cortex/stop_runtime.py`, and `cortex/stop_policy.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-26`, the branch had one live exact implementation
  target inside the `evidence / deficit representation` family rather than a
  fresh candidate question.
- `observed`: `ChallengeReport.gap_entries` were already typed internally and
  serialized only at the outward report boundary in
  `cortex/challenges.py:37-50`.
- `observed`: challenge diagnostics still carried internal string
  `gap_entries` in `cortex/challenges.py:139-254`.
- `observed`: `_diagnostic_gap_entries(...)` still reparsed those strings in
  `cortex/stop_signals.py:284-291` when `challenge_report is None`.
- `observed`: outward `challenge_diagnostics` still mattered to humane stop
  explanation and repair-target guidance in `cortex/stop_runtime.py:390-446`,
  `cortex/stop_runtime.py:449-536`, and `cortex/stop_runtime.py:743-810`.
- `inferred`: that made the internal string transport plus reparsing path a
  live representation defect in the challenge side of `D_t`, not merely an
  outward compatibility contract.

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
- `inferred`: the smallest honest move was to type challenge diagnostic
  `gap_entries` internally, then serialize them only at the outward boundary,
  matching the repo's typed-internal/string-outward pattern already used for
  challenge reports, requirements, and truth claims.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/challenges.py`
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - `tests/test_challenges.py`
  - `tests/test_stop_signals.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_8.md`
  - `docs/KERNEL_MATH_SLICE_C_B_8_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - internal string transport for `challenge_diagnostics[*]["gap_entries"]`
  - reparsing of those internal strings inside `_diagnostic_gap_entries(...)`
- `observed`: invariants that could not move:
  - outward `challenge_diagnostics[*]["gap_entries"]` string compatibility
  - outward `challenge_report["gap_entries"]` string compatibility
  - outward `challenge_coverage_missing`
  - challenge missing / invalid_shape / uncovered / unverified / uncheckable
    taxonomy
  - challenge repair-target taxonomy and humane explanatory text
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - outward truth / requirement `gap_entries` compatibility removal, because
    that is now mostly outward contract churn rather than the strongest live
    internal deficit seam.

## 6. Implementation

- `observed`: challenge diagnostic constructors now emit typed
  `ObjectiveGapEntry` objects directly in `cortex/challenges.py:139-254`.
- `observed`: `ChallengeReport.to_dict()` now serializes diagnostics at the
  boundary in `cortex/challenges.py:40-50`, and
  `serialize_challenge_diagnostics(...)` provides the shared outward encoding
  path in `cortex/challenges.py:258-267`.
- `observed`: `_diagnostic_gap_entries(...)` now consumes diagnostic
  `gap_entries` through `normalize_gap_entries(...)` instead of reparsing
  strings in `cortex/stop_signals.py:283-287`.
- `observed`: stop metadata and stop response payloads now serialize internal
  challenge diagnostics at the boundary in `cortex/stop_runtime.py:390-446`
  and `cortex/stop_runtime.py:449-536`.
- `observed`: proof now locks all three sides of the seam:
  - internal diagnostics are typed while outward challenge report diagnostics
    stay string-encoded in `tests/test_challenges.py:27-42`
  - objective-gap construction consumes typed diagnostic entries in
    `tests/test_stop_signals.py:492-547`
  - outward stop/core challenge diagnostics remain string-encoded in
    `tests/test_stop_runtime.py:116-170`,
    `tests/test_stop_runtime.py:616-651`, and
    `tests/test_core.py:831-854`

## 7. Hardening Review

- `observed`: challenge repair-target construction still consumes the same
  `challenge_diagnostics` objects in `cortex/stop_runtime.py:774-832`; this
  slice only changed internal `gap_entries` typing, not gap descriptions or
  outward humane messaging.
- `observed`: challenge no-report and invalid-shape taxonomy is still carried
  by the same diagnostic constructors in `cortex/challenges.py:139-160`.
- `inferred`: this is a real evidence / deficit representation slice because it
  removes one internal string transport and one reparsing path without changing
  stop-policy verdict semantics or product-facing diagnosis text.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_8.md` is now consumed
  decision provenance rather than a live next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime behavior did not materially change.
- `inferred`: fresh candidate comparison should reopen before any further Phase
  C implementation rather than assuming the next seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_challenges.py tests/test_stop_signals.py`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "challenge_coverage_missing or stop_runtime_context or challenge_diagnostics"`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: type challenge diagnostic gap entries internally"`

## 10. Final Verdict

- `observed`: Slice C-B-8 removed the internal string transport for
  `challenge_diagnostics[*]["gap_entries"]` and the reparsing path in
  `_diagnostic_gap_entries(...)` while preserving outward challenge-diagnostic
  compatibility.
- `inferred`: this makes the no-report challenge side of `D_t` more canonical
  without widening into challenge-object redesign or outward contract churn.
