# Kernel Math Slice C-B-4 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this is an intentional non-session manual branch, so the correct
  workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass started from an intermediate dirty state rather than a
  clean slice boundary. The active worktree already contained unfinished changes
  in `cortex/requirements.py`, `cortex/stop_signals.py`,
  `tests/test_requirements.py`, and `tests/test_stop_signals.py`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`

## 3. Current Grounded Reality

- `observed`: the active unfinished seam was still internal requirement
  `gap_entries` transport, not a fresh candidate.
- `observed`: `evaluate_requirement_audit_payload(...)` and
  `validate_requirement_audit(...)` now keep internal
  `RequirementAuditEvaluation.details["gap_entries"]` as typed
  `ObjectiveGapEntry` values in `cortex/requirements.py:35-94` and
  `cortex/requirements.py:280-407`.
- `observed`: outward requirement-audit payload compatibility still lives at the
  report boundary because `minimal_requirement_audit_report(...)` serializes
  `gap_entries` back to strings in `cortex/requirements.py:235-245`.
- `observed`: `_requirement_gap_entries(...)` now consumes typed internal
  entries through `normalize_gap_entries(...)` instead of reparsing strings in
  `cortex/stop_signals.py:253-271`.
- `inferred`: that makes the remaining open evidence/representation seam smaller
  than before; requirement details are no longer a live string transport path.

## 4. First-Principles Framing

- `observed`: the hard stop verdict law remained unchanged in
  `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remained unchanged in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to finish the already-started
  requirement-report seam, keep outward string compatibility, and avoid widening
  into truth-claim transport, evidence algebra, or object-model work.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/requirements.py`
  - `cortex/stop_signals.py`
  - `tests/test_requirements.py`
  - `tests/test_stop_signals.py`
  - slice-local ledger / audit docs
- `observed`: exact primitive to disappear:
  - internal string transport for
    `RequirementAuditEvaluation.details["gap_entries"]`
  - reparsing of those internal strings inside `_requirement_gap_entries(...)`
- `observed`: invariants that must not move:
  - outward `requirement_audit.report["gap_entries"]` stays string-encoded
  - requirement gap taxonomy
  - objective-gap relation semantics
  - repair-target taxonomy
  - hard verdict law and bounded action set
- `observed`: strongest nearby alternative that lost:
  - widening to typed truth-claim transport in the same slice, because that
    would turn one active seam into a broader evidence-algebra move.

## 6. Implementation

- `observed`: `RequirementAuditEvaluation.details["gap_entries"]` is now typed
  at both missing-payload and validated-report paths in
  `cortex/requirements.py:44-65`, `cortex/requirements.py:299-315`, and
  `cortex/requirements.py:397-407`.
- `observed`: outward compatibility remains string-encoded via
  `serialize_gap_entries(...)` in `cortex/requirements.py:235-245`.
- `observed`: `_requirement_gap_entries(...)` now consumes typed entries through
  `normalize_gap_entries(...)` in `cortex/stop_signals.py:261-271`.
- `observed`: focused proof now covers both sides of the seam in
  `tests/test_requirements.py:75-95` and
  `tests/test_stop_signals.py:385-401`.

## 7. Hardening Review

- `observed`: internal requirement-details transport is no longer stringly.
- `observed`: `_requirement_gap_entries(...)` no longer depends on reparsing a
  report-local string format to recover live kernel objects.
- `observed`: outward compatibility is preserved because
  `minimal_requirement_audit_report(...)` still emits encoded strings and the
  focused proof asserts that exact behavior in
  `tests/test_requirements.py:75-95`.
- `inferred`: this is a real primitive removal, not a wrapper, because the
  remaining requirement internal path no longer needs string transport or
  reparsing to reach the objective-gap signature seam.

## 8. Closure Review

- `observed`: the targeted primitive is gone and the outward contract is still
  intact.
- `observed`: no blocker-level defect remains inside this seam after the focused
  proof update.
- `inferred`: further work on evidence/deficit representation would now widen
  into truth-claim transport or broader algebra questions, so this slice should
  close here rather than continue by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_requirements.py tests/test_stop_signals.py`
  - `37 passed in 0.07s`
- `python3 -m pytest -q tests/test_objective_gap_entries.py`
  - `6 passed in 0.01s`
- `python3 -m pytest -q tests/test_stop_runtime.py`
  - `11 passed in 0.01s`

## 10. Final Verdict

- `observed`: Slice C-B-4 is closed on the manual branch.
- `inferred`: the branch is back at a clean slice boundary and should return to
  fresh candidate selection rather than continuing the evidence/representation
  area by inertia.
