# Kernel Math Slice C-S-14 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass started from an in-progress dirty tree on the manual
  branch, limited to `cortex/stop_runtime.py` and `tests/test_stop_runtime.py`,
  then added the required follow-up fix in `cortex/core.py`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_14.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `cortex/stop_signals.py`, `cortex/stop_contract.py`, and
  `tests/test_stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_14.md:68-126`
  identified one remaining stored stop-object transport field:
  internal `StopPathOutcome.contract_diagnostic`.
- `observed`: the decision note required preserving outward
  `contract_diagnostic`, outward `structured_stop_violation`, and contract
  repair-target descriptions while deleting the internal field, and required
  rejection if preservation needed a synthetic `unknown_stop_failure`
  diagnostic or prose parsing
  (`docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_14.md:173-190`).
- `observed`: the live contract taxonomy already carried the structured-stop
  cases as `strict_message_fallback_rejected`,
  `trailer_fallback_rejected`, or `missing_structured_stop_fields` in
  `cortex/stop_signals.py:214-220`, and the repo already had a canonical
  diagnostic constructor in `cortex/stop_contract.py:212-217`.

## 4. First-Principles Framing

- `observed`: the ideal formalism still defines irreducible stop-time state as
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`.
- `observed`: later slices should delete broad mixed outcome transport outside
  that state where possible in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:336-350`.
- `observed`: the campaign rebaseline still identifies state/object-model
  structure as the main remaining elegance gap in
  `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:285-292`.
- `inferred`: `contract_diagnostic` is a projection of current contract-gap
  state, not an irreducible state primitive, so it should be derived at the
  response/boundary layer instead of stored on `StopPathOutcome`.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_14.md`
  - `docs/KERNEL_MATH_SLICE_C_S_14_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.contract_diagnostic`
- `observed`: invariants that could not move:
  - outward response/metadata `contract_diagnostic`
  - outward `structured_stop_violation`
  - contract repair-target taxonomy and gap descriptions
  - hard verdict law
  - bounded action set
  - no stop-contract redesign
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]` compatibility removal,
    because it remained compatibility drift rather than internal stop-object
    compression.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `contract_diagnostic` in
  `cortex/stop_runtime.py:49-67`.
- `observed`: the stop path still computes the local diagnostic during
  `run(...)` only for current warning/verdict normalization, but no longer
  stores it on the outcome in `cortex/stop_runtime.py:118-129` and
  `cortex/stop_runtime.py:345-362`.
- `observed`: close-session metadata now derives outward
  `contract_diagnostic` and `structured_stop_violation` from the carried
  contract objective-gap signature in `cortex/stop_runtime.py:379-418`.
- `observed`: stop response payload now derives the same outward
  `contract_diagnostic` and `structured_stop_violation` from
  `objective_gap_signature` in `cortex/stop_runtime.py:455-478`.
- `observed`: the new derivation path is explicit and bounded:
  `_derived_contract_gap_kind(...)`,
  `_derived_contract_diagnostic(...)`, and
  `_derived_structured_stop_violation(...)` in
  `cortex/stop_runtime.py:526-556`.
- `observed`: repair targets now consume the derived diagnostic instead of the
  removed stored field in `cortex/stop_runtime.py:581-632`.
- `observed`: executive-memory recording had one surviving internal read after
  the initial field removal; that regression was fixed by deriving the same
  structured-stop fact from `objective_gap_signature` in
  `cortex/core.py:388-402`.
- `observed`: focused proof now locks that the internal field is absent while
  outward metadata/response still preserve the diagnostic object in
  `tests/test_stop_runtime.py:117-214`,
  `tests/test_stop_runtime.py:346-482`.

## 7. Hardening Review

- `observed`: the decision-note abort conditions did not trigger. The slice did
  not invent a synthetic diagnostic for `unknown_stop_failure`; the derivation
  only maps the existing structured-stop contract cases from
  `cortex/stop_signals.py:214-220`.
- `observed`: the derivation uses the canonical constructor
  `structured_stop_contract_diagnostic(...)` in
  `cortex/stop_contract.py:212-217`; it does not parse warning strings or
  human-written `gap_description` prose.
- `observed`: outward contract repair-target descriptions remained stable
  because `_build_repair_targets(...)` still receives a diagnostic-shaped
  object and still sources `gap_description` through `_gap_description(...)`
  in `cortex/stop_runtime.py:595-632`.
- `observed`: the only implementation regression introduced during the slice
  was one surviving `core.py` read of the removed field. The broader stop/core
  suite caught it immediately, and the final implementation derives that flag
  from current contract-gap state instead.
- `inferred`: this is a real state/object-model compression slice because one
  stored stop-object field disappeared and all surviving outward behavior now
  derives from already-carried contract deficit state.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_14.md` is now consumed
  decision provenance rather than a live next-slice artifact.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C move should reopen candidate comparison from the
  clean boundary instead of assuming another stop-object seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "contract_diagnostic or structured_stop_violation or strict_message_fallback or stop_runtime_context"`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive contract diagnostics from contract gaps"`

## 10. Final Verdict

- `observed`: Slice C-S-14 removed internal
  `StopPathOutcome.contract_diagnostic` storage while preserving outward
  response/metadata `contract_diagnostic`, outward
  `structured_stop_violation`, and contract repair-target descriptions by
  derivation from the carried contract objective-gap signature.
- `inferred`: this moves the stop runtime closer to the target model where the
  stop object carries less overlapping contract transport outside irreducible
  `B_t`, `D_t`, and `M_t`, without widening into stop-contract redesign or
  outward response drift.
