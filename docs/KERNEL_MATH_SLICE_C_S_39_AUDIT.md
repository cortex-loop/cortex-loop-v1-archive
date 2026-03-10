# Kernel Math Slice C-S-39 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`.
- `observed`: the slice began from a dirty tree containing only the in-progress
  `objective_gap_state` / `objective_gap_unchanged_attempts` transport removal
  and its focused test updates.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this slice.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `cortex/stop_signals.py`, and `tests/test_stop_runtime.py`

## 3. First-Principles Framing

- `observed`: the adopted working semantics treats `objective_gap_state` as
  `R_t`, and the unchanged-gap count as bounded memory residue produced by the
  same `rho(H_t, D_t, S_t, M_t)` transition.
- `inferred`: once `session_status` was removed in `C-S-38`, these progress
  transports became the clearest remaining top-level mismatch from the locked
  semantics.
- `observed`: the outward response, metadata, warning, and repair-target paths
  already had enough surviving state plus config to derive these values
  honestly through the existing progress classifier.

## 4. Decision Artifact

- consumed decision note:
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_39.md`
- chosen seam:
  remove post-run `objective_gap_state` transport from the returned stop object
- coupled disappearance:
  remove post-run `objective_gap_unchanged_attempts` transport from the
  returned stop object in the same seam

## 5. Implementation

- `cortex/stop_runtime.py`
  - removed `objective_gap_state` and `objective_gap_unchanged_attempts` from
    `StopPathOutcome`
  - replaced the direct `classify_objective_gap_state(...)` call in `run(...)`
    with `_derived_objective_gap_transition(...)`
  - switched `response_warnings(...)`, `close_session_metadata(...)`, and
    `response_payload(...)` to derive outward progress claims at the boundary
  - passed explicit derived progress into warning and repair-target helpers
- `cortex/core.py`
  - reads previous objective-gap signature and unchanged count from stored
    session metadata
  - threads them into metadata, warning, and response projection helpers
- `tests/test_stop_runtime.py`
  - updated stop-outcome fixture to remove the transported fields
  - added proof that the returned stop outcome no longer carries either field
  - preserved outward metadata/response assertions by feeding prior gap state
    into the boundary derivation path
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - updated the field partition to treat objective-gap progress as boundary
    projection rather than stored post-run transport
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - updated the live-implementation mismatch section to reflect the removal of
    top-level objective-gap progress transport

## 6. Strongest Proof

- `observed`: the returned stop object no longer owns
  `objective_gap_state` or `objective_gap_unchanged_attempts`, while outward
  response and metadata still expose the same values by derivation.
- `observed`: warning and repair-target behavior remain intact after taking
  derived progress as explicit inputs.
- `observed`: the slice makes `rho(H_t, D_t, S_t, M_t)` more explicit in code
  without widening into broader redesign.

## 7. Commands / Verification

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "objective_gap or stop_runtime_context or requirement_audit or truth_claims or session_status"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 -m pytest -q tests/test_kernel_density_targets.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive objective gap progress at the boundary"`

## 8. Residual Defects

- `observed`: the returned stop object is still broad in
  `cortex/stop_runtime.py:55-62`.
- `observed`: `challenge_report`, `invariant_report`, `requirement_audit`,
  `truth_claims`, `stop_attempt_signature`, and `objective_gap_signature` still
  keep the live object broader than the adopted `H/D/S/M` kernel semantics.
- `observed`: the implementation still lacks explicit first-class `H_t`,
  `K_t`, `C_t`, and `O_t` objects.

## 9. Final Verdict

- `observed`: the slice removes the strongest surviving top-level progress
  transport mismatch under the locked semantics.
- `observed`: outward metadata, response, warnings, and repair targets remain
  intact.
- `inferred`: this is the highest-leverage exact move from the post-`C-S-38`
  boundary because it removes top-level semantic transport rather than only
  nested residue.
