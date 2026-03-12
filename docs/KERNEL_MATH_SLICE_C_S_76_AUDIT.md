# C-S-76 Audit — embody typed requirement deficit ownership

## Status

- landed on `codex/kernel-math-method-hardening`
- bounded canonical-deficit-algebra implementation slice

## Repo / workflow state

- `observed`: branch at slice start was `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was
  `1192348276c85e1c9efb96d13613348544e9a8b4`
- `observed`: this remained the explicit non-session manual branch, so
  `finalize` was the correct closeout path

## Authority surfaces read

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_75.md`

## Seam

- `observed`: truth-side deficit ownership was already explicit through
  `TruthClaimsEvaluation.gap_entries` in `cortex/requirements.py:29-34`
- `observed`: requirement-side canonical deficit extraction still depended on
  helper/report fallback inside `_requirement_gap_entries(...)` in
  `cortex/stop_signals.py:244-262`
- chosen seam:
  - add explicit typed `gap_entries` ownership to
    `RequirementAuditEvaluation`
  - make canonical requirement deficit extraction read only that explicit field
  - preserve outward `requirement_audit_report["gap_entries"]` string wire
    compatibility

## Implementation

- `RequirementAuditEvaluation` now includes explicit typed `gap_entries` in
  `cortex/requirements.py:19-26`
- `evaluate_requirement_audit_payload(...)` now populates that field on the
  required-missing path and the validated-report path in
  `cortex/requirements.py:45-100`
- `_requirement_gap_entries(...)` now reads only
  `requirement_audit.gap_entries` in `cortex/stop_signals.py:244-252`
- outward requirement report serialization remains unchanged in
  `cortex/requirements.py:259-270` and
  `cortex/stop_runtime.py:558-559`

## Strongest proof

- `tests/test_requirements.py:14-32` proves the missing-audit path now returns
  explicit typed requirement `gap_entries`
- `tests/test_requirements.py:76-101` proves the validated-report path now
  returns explicit typed requirement `gap_entries`
- `tests/test_stop_signals.py:563-621` proves canonical requirement deficits now
  follow only the explicit typed field and do not reconstruct from report or
  `missing_required_ids` fallback
- `tests/test_stop_signals.py:624-678` proves objective-gap signature building
  now follows the explicit typed requirement field rather than report fallback
- `tests/test_stop_runtime.py:2935-2944` proves outward requirement/truth
  `gap_entries` wire compatibility remains unchanged at the response edge

## Residual defect

- truth-side canonical extraction still keeps the narrower typed-report fallback
  when explicit `TruthClaimsEvaluation.gap_entries` are absent
- outward requirement/truth `gap_entries` compatibility is still string-encoded
- the returned stop object is still not the final explicit kernel object

## Verdict

- `C-S-76` removes a real requirement-side fallback primitive from canonical
  deficit extraction
- it does not solve the broader typed-deficit family, but it makes
  requirement-side `D_t` ownership more explicit without changing outward wire
  compatibility
