# Kernel Math Slice C-B-5 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass began from a clean tree on the manual branch.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_5.md`
- live code in `cortex/requirements.py`, `cortex/stop_signals.py`, and
  `cortex/stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: after `C-S-10`, the ledger required a fresh candidate comparison
  before further implementation; this slice uses
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_5.md` as that decision artifact.
- `observed`: the campaign still identified evidence / deficit representation as
  genuinely open in `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:271-282`.
- `observed`: the winning seam was internal truth-claims gap-entry transport,
  not another residual stop-object provenance field, because it directly
  strengthens explicit deficit state.

## 4. First-Principles Framing

- `observed`: the ideal formalism still defines irreducible stop-time state as
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:246-267`.
- `observed`: the hard verdict law remains in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains in `cortex/stop_policy.py:106-118`.
- `inferred`: truth-claim gap entries belong to the explicit deficit state
  `D_t`, so internal string transport plus reparsing was the smallest honest
  next primitive to remove on that surface.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/requirements.py`
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - `tests/test_requirements.py`
  - `tests/test_stop_signals.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_5.md`
  - `docs/KERNEL_MATH_SLICE_C_B_5_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal string transport for truth-claim gap entries
  - reparsing of those strings inside `_truth_claims_gap_entries(...)`
- `observed`: invariants that could not move:
  - outward `truth_claims_report["gap_entries"]` compatibility
  - truth-claim taxonomy
  - objective-gap relation/state law
  - hard verdict law
  - bounded action set
  - no broader truth-report redesign
- `observed`: strongest nearby alternative that lost:
  - internal `StopPathOutcome.required_requirement_ids_source` transport
    removal, because it compressed provenance more than deficit state and did
    not remove a live reparsing seam.

## 6. Implementation

- `observed`: `TruthClaimsEvaluation` now owns typed internal
  `gap_entries: list[ObjectiveGapEntry]` in `cortex/requirements.py:28-33`.
- `observed`: `evaluate_truth_claims_payload(...)` now builds typed internal gap
  entries while keeping outward `report["gap_entries"]` string-encoded in
  `cortex/requirements.py:98-243`.
- `observed`: `build_objective_gap_signature(...)` now consumes the whole
  `truth_claims` evaluation object in `cortex/stop_signals.py:58-71`.
- `observed`: `_truth_claims_gap_entries(...)` now consumes typed internal
  entries instead of reparsing `report["gap_entries"]` strings in
  `cortex/stop_signals.py:272-282`.
- `observed`: stop runtime now passes the typed truth-claims evaluation into the
  objective-gap builder in `cortex/stop_runtime.py:263-274`.
- `observed`: proof now locks typed internal truth-claim gap entries and
  preserved outward string reports in
  `tests/test_requirements.py:197-280` and
  `tests/test_stop_signals.py:18-30`, `tests/test_stop_signals.py:109-170`,
  `tests/test_stop_signals.py:428-458`.

## 7. Hardening Review

- `observed`: outward stop payloads still expose `truth_claims_report` through
  `cortex/stop_runtime.py:468-469`; this slice only changed the internal source
  that feeds `D_t`.
- `observed`: the active authority docs were updated in the same slice so they
  no longer overstate the old truth-claims string transport:
  - `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
  - `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `inferred`: this is a real evidence / deficit representation slice because it
  removes one remaining encoded internal deficit seam without changing the hard
  boundary or outward report contract.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_5.md` is now consumed
  decision provenance rather than an unimplemented next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime behavior did not materially change.
- `inferred`: fresh candidate comparison should reopen before any further Phase
  C implementation rather than assuming the next seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_requirements.py tests/test_stop_signals.py tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: type truth claim gap entries internally"`

## 10. Final Verdict

- `observed`: Slice C-B-5 removed internal truth-claim gap-entry string
  transport and reparsing while preserving outward string report compatibility.
- `inferred`: this moves the truth-claims part of `D_t` closer to the explicit
  typed deficit state the current formalism targets, without widening into a
  broader truth-model redesign.
