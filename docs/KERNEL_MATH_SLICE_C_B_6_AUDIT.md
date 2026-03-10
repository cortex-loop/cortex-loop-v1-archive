# Kernel Math Slice C-B-6 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-14`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_6.md`
- live code in `cortex/requirements.py`, `cortex/stop_signals.py`, and
  `cortex/stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-14`, the branch had a live exact implementation target
  inside the `evidence / deficit representation` family rather than a fresh
  candidate question.
- `observed`: requirement evaluation already produced typed canonical missing
  entries in `RequirementAuditEvaluation.details["gap_entries"]` for both
  missing-audit and missing-required-id cases in `cortex/requirements.py:44-64`
  and `cortex/requirements.py:386-414`.
- `observed`: `build_objective_gap_signature(...)` still carried a second
  `required_requirement_ids` input only so `_requirement_gap_entries(...)`
  could synthesize fallback missing entries in `cortex/stop_signals.py:58-90`
  and `cortex/stop_signals.py:251-269`.
- `inferred`: that made the required-id fallback a duplicated internal
  derivation path rather than the truthful primary source for requirement
  deficits.

## 4. First-Principles Framing

- `observed`: the ideal formalism still defines irreducible stop-time state as
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete duplicated derivation paths where typed
  deficit state already exists in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`.
- `observed`: the hard verdict law remains in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to make requirement deficits come
  from one canonical typed source, not both typed details and an external
  required-id fallback.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - `tests/test_stop_signals.py`
  - `tests/test_requirements.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_6.md`
  - `docs/KERNEL_MATH_SLICE_C_B_6_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal parallel `required_requirement_ids` transport inside
    requirement-deficit assembly
- `observed`: invariants that could not move:
  - outward `required_requirement_ids` compatibility
  - outward `required_requirement_ids_source` compatibility
  - outward `requirement_audit_report["gap_entries"]` compatibility
  - requirement-gap taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]` compatibility removal,
    because it remained compatibility-only and did not remove internal deficit
    duplication.

## 6. Implementation

- `observed`: `build_objective_gap_signature(...)` no longer accepts
  `required_requirement_ids` in `cortex/stop_signals.py:58-90`.
- `observed`: `_requirement_gap_entries(...)` now reads only typed canonical
  `RequirementAuditEvaluation.details["gap_entries"]` in
  `cortex/stop_signals.py:249-258`.
- `observed`: stop runtime no longer passes a second required-id input into
  objective-gap construction in `cortex/stop_runtime.py:256-266`.
- `observed`: proof now locks both halves of the seam:
  - outward string report compatibility remains in
    `tests/test_requirements.py:75-95` and `tests/test_core.py:1521-1529`
  - requirement-gap construction now works from typed missing entries without
    any required-id fallback in `tests/test_stop_signals.py:422-464`

## 7. Hardening Review

- `observed`: outward stop payloads still expose
  `required_requirement_ids`, `required_requirement_ids_source`, and outward
  `requirement_audit_report["gap_entries"]`; this slice only changed the
  internal source that feeds requirement deficits.
- `observed`: the requirement deficit path now has one source of truth:
  typed canonical gap entries on `RequirementAuditEvaluation.details`.
- `inferred`: this is a real evidence / deficit representation slice because it
  removes one duplicated internal derivation path without widening into outward
  report or requirement-contract redesign.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_6.md` is now consumed
  decision provenance rather than a live next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime behavior did not materially change.
- `inferred`: fresh candidate comparison should reopen before any further Phase
  C implementation rather than assuming the next seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_signals.py tests/test_requirements.py`
  - `40 passed in 0.12s`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "requirement_audit or objective_gap or stop_runtime_context"`
  - `14 passed, 84 deselected in 1.83s`
- `python3 scripts/repo_workflow.py finalize --message "kernel: remove duplicate requirement deficit transport"`

## 10. Final Verdict

- `observed`: Slice C-B-6 removed the duplicated internal required-id transport
  from requirement-deficit assembly while preserving outward requirement-id and
  report compatibility.
- `inferred`: this moves the requirement part of `D_t` closer to the explicit
  typed deficit object the current formalism targets, without widening into
  outward payload redesign.
