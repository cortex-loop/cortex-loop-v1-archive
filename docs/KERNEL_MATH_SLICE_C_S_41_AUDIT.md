# Kernel Math Slice C-S-41 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`.
- `observed`: the slice began from a dirty tree containing only the in-progress
  bounded split of the returned stop object and its focused test updates.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this slice.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_41.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`, and
  `tests/test_stop_runtime.py`

## 3. First-Principles Framing

- `observed`: under the locked semantics, the main mismatch after `C-S-40` was
  no longer a single derived field but the top-level mixed return shape.
- `observed`: `objective_gap_signature` remained canonical kernel residue,
  while `challenge_report`, `invariant_report`, `requirement_audit`, and
  `truth_claims` read more honestly as evidence/witness carriers.
- `inferred`: the strongest bounded next move was the first explicit split
  between returned kernel state and returned evidence, while keeping the
  current transition carrier intact.

## 4. Decision Artifact

- consumed decision note:
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_41.md`
- chosen seam:
  split the returned stop object into explicit `kernel_state` and `evidence`
  carriers
- bounded replacement:
  `StopPathOutcome(kernel_state=..., evidence=...)` with the existing
  `StopPathTransition(stop_attempt_signature=...)`

## 5. Implementation

- `cortex/stop_runtime.py`
  - introduced `StopPathKernelState` and `StopPathEvidence`
  - changed `StopPathOutcome` to wrap those carriers
  - updated `run(...)` to return explicit kernel-state and evidence carriers
  - updated boundary projection helpers to read `outcome.kernel_state` and
    `outcome.evidence` instead of broad top-level transport
- `cortex/core.py`
  - switched post-stop reads to the new wrapper shape
  - continued threading the existing transition carrier for `S_t`
- `tests/test_stop_runtime.py`
  - updated the shared stop-outcome fixture to the split shape
  - added proof that the returned object no longer exposes the old broad
    top-level fields directly
  - preserved outward boundary behavior assertions
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - updated the implementation-mismatch description and field partition rows so
    the stop return shape is now kernel/evidence/transition rather than one
    broad object
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - updated the live implementation mismatch section to match the new split

## 6. Strongest Proof

- `observed`: the returned stop object no longer directly transports
  `challenge_report`, `invariant_report`, `requirement_audit`, `truth_claims`,
  and `objective_gap_signature` as peer fields.
- `observed`: those are now grouped honestly as kernel residue plus evidence
  carriers, while outward metadata, response payloads, warnings, and adapters
  still preserve the same behavior.
- `observed`: the split reduces top-level shape without widening into evidence
  redesign or semantic debate.

## 7. Commands / Verification

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "objective_gap or stop_runtime_context or requirement_audit or truth_claims or session_status or stop_attempt_signature"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py tests/test_gemini_fixture_hygiene.py tests/test_gemini_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: split stop state from stop evidence"`

## 8. Residual Defects

- `observed`: the code still does not have explicit first-class `H_t`, `K_t`,
  `C_t`, and `O_t` objects; those semantic layers remain distributed.
- `observed`: the returned stop object is smaller and more honest, but it still
  returns broad evidence bundles beside kernel residue.
- `observed`: `rho(...)` is still helper-mediated rather than embodied as one
  explicit semantic transition object.

## 9. Final Verdict

- `observed`: the first bounded object split clearly beat closure from the
  post-`C-S-40` boundary.
- `observed`: the returned stop object is now more honest to the locked
  semantics because kernel residue and evidence are no longer mixed as peer
  top-level fields.
- `inferred`: this was the highest-leverage move available without widening
  into report redesign or a broader stop-runtime rewrite.
