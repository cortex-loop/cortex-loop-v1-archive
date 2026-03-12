# C-S-78 Audit — reduce deficit report gap-entry duplication

## Status

- landed on `codex/kernel-math-method-hardening`
- bounded canonical-deficit-algebra implementation slice

## Repo / workflow state

- `observed`: branch at slice start was `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was
  `7caa98818b2299eec254096a899acbb266b51274`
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
- `docs/KERNEL_MATH_SLICE_C_S_76_AUDIT.md`
- `docs/KERNEL_MATH_SLICE_C_S_77_AUDIT.md`

## Seam

- `observed`: canonical requirement deficits already came only from explicit
  typed `RequirementAuditEvaluation.gap_entries`
- `observed`: canonical truth deficits already came only from explicit typed
  `TruthClaimsEvaluation.gap_entries`
- `observed`: internal requirement/truth report mappings still duplicated those
  typed entries through `report["gap_entries"]`
- chosen seam:
  - remove typed `gap_entries` from the nested requirement/truth report mappings
  - preserve explicit typed `gap_entries` only on the post-run evidence carriers
  - keep outward `requirement_audit_report["gap_entries"]` /
    `truth_claims_report["gap_entries"]` as public string compatibility
    projected from those explicit typed fields

## Implementation

- `cortex/requirements.py` no longer stores typed `gap_entries` inside
  `minimal_requirement_audit_report(...)` or inside truth report mappings built
  by `evaluate_truth_claims_payload(...)`
- `cortex/stop_runtime.py` now carries typed requirement/truth `gap_entries` on
  `StopPathRequirementAuditEvidence` and `StopPathTruthClaimsEvidence`
- `cortex/stop_runtime.py` now serializes outward requirement/truth
  `gap_entries` compatibility from those explicit typed post-run evidence fields
  instead of from nested report transport

## Strongest proof

- `tests/test_requirements.py` now proves requirement/truth evaluation keeps the
  explicit typed `gap_entries` field while the nested internal report no longer
  carries duplicated typed `gap_entries`
- `tests/test_stop_runtime.py` now proves the post-run requirement/truth
  evidence carriers keep explicit typed `gap_entries` even though the nested
  report mappings no longer do
- `tests/test_stop_runtime.py` also proves the outward response still emits the
  same public string `gap_entries` wire for requirement/truth compatibility

## Residual defect

- outward requirement/truth `gap_entries` compatibility is still string-encoded
  at the public edge
- the next canonical-deficit-algebra comparison should reopen from the
  remaining outward typed-vs-string compatibility seam rather than from report
  fallback ownership
- the returned stop object is still not the final explicit kernel object

## Verdict

- `C-S-78` removes a real duplicated typed-deficit primitive from the internal
  requirement/truth report transport
- it does not change the public wire, but it makes that wire more clearly a
  projection from explicit typed post-run evidence fields rather than a nested
  report-owned carrier
