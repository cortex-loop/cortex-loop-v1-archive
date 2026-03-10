# Kernel Math Slice C-S-13 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass started from a clean tree on the manual branch.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_13.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`, and
  `tests/test_stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_13.md:68-126`
  identified one remaining stored stop-object transport field:
  internal `StopPathOutcome.strict_message_fallback_violation`.
- `observed`: the decision note required preserving outward metadata
  `strict_message_fallback_violation` and the contract repair-target taxonomy
  while deleting the internal field, and required rejection if preserving those
  projections needed new parallel transport or prose parsing
  (`docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_13.md:173-190`).
- `observed`: the stop path already normalized the strict-fallback fact into
  contract evidence during `run(...)`, so the implementation question was
  whether later projections could be derived honestly from current taxonomic
  signals instead of carrying a second stored flag.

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
- `inferred`: the strict-fallback fact is a contract-gap classification, not a
  separate stop-time state primitive, so it should be derived from the carried
  contract gap signature rather than stored on `StopPathOutcome`.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_13.md`
  - `docs/KERNEL_MATH_SLICE_C_S_13_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.strict_message_fallback_violation`
- `observed`: invariants that could not move:
  - outward metadata `strict_message_fallback_violation`
  - contract repair-target taxonomy
  - hard verdict law
  - bounded action set
  - no stop-contract redesign
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]` compatibility removal,
    because it remained outward compatibility drift rather than stop-object
    compression.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores
  `strict_message_fallback_violation` in `cortex/stop_runtime.py:49-68`.
- `observed`: the stop path still computes the strict-fallback fact locally for
  contract normalization and objective-gap construction during `run(...)` in
  `cortex/stop_runtime.py:119-130` and `cortex/stop_runtime.py:241-272`.
- `observed`: close-session metadata now derives outward
  `strict_message_fallback_violation` from the carried contract objective-gap
  signature in `cortex/stop_runtime.py:425-427` and
  `cortex/stop_runtime.py:530-536`.
- `observed`: `_build_repair_targets(...)` now derives the contract
  `invalid_message_fallback` kind from the same contract objective-gap
  signature instead of from a stored outcome field in
  `cortex/stop_runtime.py:555-606`.
- `observed`: focused proof now locks that the internal field is absent while
  outward metadata still preserves the boolean and the repair-target taxonomy in
  `tests/test_stop_runtime.py:118-171`,
  `tests/test_stop_runtime.py:413-450`, and
  `tests/test_core.py:1341-1375`.

## 7. Hardening Review

- `observed`: the decision-note abort condition did not trigger. The surviving
  outward projections were derived from existing taxonomic signals in
  `objective_gap_signature`, not from added parallel transport and not from
  warning-string or prose parsing.
- `observed`: stop-response payload shape stayed stable because
  `strict_message_fallback_violation` remains metadata-only in
  `cortex/stop_runtime.py:387-445`.
- `observed`: the contract repair-target taxonomy remained stable because
  `tests/test_stop_runtime.py:495-550` still proves the non-strict structured
  contract path yields `contract_kind == "structured_stop"`, while
  `tests/test_stop_runtime.py:413-450` now proves the strict-fallback path
  still yields `contract_kind == "invalid_message_fallback"`.
- `inferred`: this is a real state/object-model compression slice because one
  stored stop-object field disappeared and the surviving outward behavior is
  derived from already-carried kernel evidence.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_13.md` is now consumed
  decision provenance rather than an unimplemented next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime strength and product behavior did not materially
  change.
- `inferred`: the next Phase C implementation step should reopen candidate
  comparison rather than assuming another stop-object seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "strict_message_fallback or repair_targets or structured_stop_violation or stop_runtime_context"`
- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive strict fallback metadata from contract gaps"`

## 10. Final Verdict

- `observed`: Slice C-S-13 removed internal
  `StopPathOutcome.strict_message_fallback_violation` storage while preserving
  outward metadata compatibility and contract repair-target taxonomy by
  derivation from the carried contract objective-gap signature.
- `inferred`: this moves the stop runtime closer to the target model where the
  stop object carries less overlapping contract transport outside irreducible
  `B_t`, `D_t`, and `M_t`, without widening into stop-contract redesign or
  outward response drift.
