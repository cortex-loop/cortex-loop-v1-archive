# Kernel Math Slice C-S-40 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`.
- `observed`: the slice began from a dirty tree containing only the in-progress
  `stop_attempt_signature` transport removal and its focused test updates.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this slice.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`, and
  `tests/test_stop_runtime.py`

## 3. First-Principles Framing

- `observed`: under the locked working semantics, `stop_attempt_signature`
  belongs to `S_t`, not `K_t`.
- `observed`: the signature is still needed after `run(...)`, but only for
  narrow transition/persistence and outward projection work.
- `inferred`: once `session_status`, `objective_gap_state`, and
  `objective_gap_unchanged_attempts` were removed from the returned stop
  object, `stop_attempt_signature` became the highest-leverage surviving
  top-level mismatch from the locked semantics.

## 4. Decision Artifact

- consumed decision note:
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_40.md`
- chosen seam:
  remove top-level `stop_attempt_signature` transport from the returned stop
  object
- bounded replacement:
  narrow `StopPathTransition` carrier for the current attempt signature

## 5. Implementation

- `cortex/stop_runtime.py`
  - removed `stop_attempt_signature` from `StopPathOutcome`
  - introduced `StopPathTransition(stop_attempt_signature=...)`
  - changed `run(...)` to return `(StopPathOutcome, StopPathTransition)`
  - switched warnings, metadata, and response projection helpers to read the
    current signature from the transition carrier instead of the returned stop
    object
- `cortex/core.py`
  - unpacks `(stop_outcome, stop_transition)` from `run(...)`
  - threads `stop_transition` into close-session metadata, warnings, and
    response payload helpers
- `tests/test_stop_runtime.py`
  - updated the shared stop-outcome fixture to remove transported
    `stop_attempt_signature`
  - added a shared transition fixture
  - added proof that `run(...)` omits top-level post-run signature transport
  - preserved outward response/metadata assertions by feeding the transition
    carrier into the boundary derivation path
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - updated the field-partition row for `stop_attempt_signature` to
    “transition carrier only”
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - updated the live implementation mismatch section so it no longer claims the
    returned object still transports `stop_attempt_signature`

## 6. Strongest Proof

- `observed`: the returned stop object no longer owns
  `stop_attempt_signature`, while outward metadata and response still expose
  the same current signature through the transition carrier.
- `observed`: loop similarity and loop-detected behavior remain intact after
  taking the signature from the narrow transition carrier instead of the broad
  returned object.
- `observed`: the slice makes `S_t` visible as transition input rather than
  post-run kernel-owned state, which is closer to the locked semantics.

## 7. Commands / Verification

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "objective_gap or stop_runtime_context or requirement_audit or truth_claims or session_status or stop_attempt_signature"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py tests/test_gemini_fixture_hygiene.py tests/test_gemini_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: move stop attempt signature into transition state"`

## 8. Residual Defects

- `observed`: the returned stop object is still broad in
  `cortex/stop_runtime.py:55-59`.
- `observed`: `challenge_report`, `invariant_report`, `requirement_audit`,
  `truth_claims`, and `objective_gap_signature` still keep the live object
  broader than the adopted `H/D/S/M` kernel semantics.
- `observed`: the implementation still lacks explicit first-class `H_t`,
  `K_t`, `C_t`, and `O_t` objects.

## 9. Final Verdict

- `observed`: the slice removes the strongest surviving top-level
  stop-attempt transport mismatch under the locked semantics.
- `observed`: outward metadata, response, warnings, and adapter-facing behavior
  remain intact.
- `inferred`: this is the highest-leverage exact move from the post-`C-S-39`
  boundary because it removes top-level semantic transport rather than only
  nested residue.
