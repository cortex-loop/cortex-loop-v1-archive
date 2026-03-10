# Kernel Math Slice C-S-32 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree on the manual branch after
  `C-F-55`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_32.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `tests/test_stop_runtime.py`, and `tests/test_core.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-55`, the branch had one live exact implementation
  target inside the `state / object-model structure` family rather than a new
  candidate question.
- `observed`: the returned stop object still carried
  `RequirementAuditEvaluation.missing` post-run in
  `cortex/stop_runtime.py:299-305`.
- `observed`: after `run(...)`, `requirement_audit.missing` was read only by
  metadata, response payloads, and verdict recomputation in
  `cortex/stop_runtime.py:367-420`,
  `cortex/stop_runtime.py:477-519`,
  `cortex/stop_runtime.py:898-901`, and
  `cortex/core.py:395-401`.
- `observed`: required-but-absent requirement audits already encode missing
  deficits canonically through typed gap entries in
  `cortex/requirements.py:47-60`.
- `observed`: those typed missing deficits already feed
  `objective_gap_signature["requirements"]` before the returned outcome is
  assembled through `cortex/stop_runtime.py:224-234` and
  `cortex/stop_signals.py:230-239`.
- `inferred`: that made post-run `requirement_audit.missing` redundant nested
  transport once the same truth could be derived from the report/no-report
  boundary plus requirement gap signature.

## 4. First-Principles Framing

- `observed`: the intended mathematical object remains explicit
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should remove mixed stop-object transport that no
  longer belongs to the returned kernel object in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`.
- `observed`: the hard verdict law remains bounded in
  `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains unchanged in
  `cortex/stop_policy.py:106-118`.
- `inferred`: the smallest honest move was to keep pre-return
  requirement-missing semantics untouched, then strip the nested post-run
  boolean and derive every post-run requirement-missing surface from the
  already-carried report/no-report boundary plus requirement gap signature.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_32.md`
  - `docs/KERNEL_MATH_SLICE_C_S_32_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitives to disappear:
  - post-run transport of `RequirementAuditEvaluation.missing` through
    `StopPathOutcome`
  - reliance on `requirement_audit.missing` after `run(...)` when the same
    post-run truth is derivable from the report/no-report boundary plus
    requirement gap signature
- `observed`: invariants that could not move:
  - outward `requirement_audit_report`
  - outward `requirement_audit_missing`
  - outward `requirement_audit_gap`
  - outward `requirements_gate_gap`
  - requirement taxonomy
  - requirement warnings
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternatives that lost:
  - removing post-run `RequirementAuditEvaluation.warnings`, because warnings
    still own unique outward humane warning text
  - removing post-run `ChallengeReport`, because it remained broader report and
    humane evidence transport

## 6. Implementation

- `observed`: `StopPathRunner.run(...)` now sanitizes the returned requirement
  evaluation to `missing=False` after objective-gap assembly in
  `cortex/stop_runtime.py:299-305`.
- `observed`: `_derived_requirement_audit_missing(...)` now derives post-run
  requirement-missing state from the report/no-report boundary plus
  `objective_gap_signature` in `cortex/stop_runtime.py:783-793`.
- `observed`: post-run metadata now derives both `requirement_audit_ok` and
  `requirement_audit_missing` through that helper in
  `cortex/stop_runtime.py:367-420`.
- `observed`: response payloads now derive `requirement_audit_missing` from
  the same helper in `cortex/stop_runtime.py:477-519`.
- `observed`: post-run verdict recomputation now uses the same derived
  requirement-missing state in `cortex/stop_runtime.py:898-901`.
- `observed`: `core.on_stop(...)` no longer relies on the nested post-run
  boolean and still records executive failure state from the surviving report
  and objective-gap signature in `cortex/core.py:395-401`.
- `observed`: focused proof now locks both key consequences:
  - the returned outcome from `run(...)` no longer carries requirement-missing
    state in `tests/test_stop_runtime.py:820-840`
  - outward metadata and response surfaces still preserve
    `requirement_audit_missing` through existing assertions in
    `tests/test_core.py:1457-1490`

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. All post-run
  readers now use signature-derived truth rather than the nested boolean.
- `observed`: the optional-absent requirement case remains unchanged because
  `_derived_requirement_audit_missing(...)` returns `False` when `report is
  None` and the requirement gap signature has no `missing` entry.
- `observed`: the required-absent requirement case remains unchanged because
  the helper returns `True` when the requirement gap signature contains a
  `missing` entry.
- `observed`: outward requirement report and diagnostics remain unchanged.
- `inferred`: this is a real state/object compression slice because the
  returned stop object no longer transports a post-run requirement boolean that
  is already preserved by the report/no-report boundary plus the requirement
  deficit signature.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_32.md` is now consumed
  decision provenance after implementation.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary rather than continue by momentum from `C-S-32`.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py -k "requirement_missing or requirement_audit or stop_runtime_context"`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "requirement_audit or stop_runtime_context or objective_gap or truth_claims"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive requirement missing at the boundary"`

## 10. Final Verdict

- `observed`: Slice `C-S-32` removed post-run
  `RequirementAuditEvaluation.missing` transport from the returned stop
  outcome.
- `observed`: post-run requirement-missing metadata, response payloads, and
  verdict recomputation now derive from the existing report/no-report boundary
  plus the requirement objective-gap signature.
- `observed`: the slice is landed on the manual branch, and the branch is back
  at a clean slice boundary with no live next-slice artifact selected yet.
