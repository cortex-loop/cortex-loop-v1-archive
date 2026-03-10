# Kernel Math Slice C-S-38 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the slice began from a dirty tree that already contained the
  H/D/S/M authority-sync docs edits and the in-progress `session_status`
  transport removal.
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
  `cortex/stop_policy.py`, and `tests/test_stop_runtime.py`

## 3. First-Principles Framing

- `observed`: the adopted working semantics treats `session_status` as a
  claim-level verdict surface `B_t = nu(H_t)` and not as kernel-owned post-run
  state.
- `inferred`: once the code and docs moved to `K_t = (H_t, D_t, M_t)`, keeping
  `session_status` on the returned stop object became the clearest remaining
  top-level mismatch from that boundary.
- `observed`: the outward response and close-session layers already had enough
  surviving state plus config to derive `session_status` honestly through the
  existing verdict law.

## 4. Decision Artifact

- consumed decision note:
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_38.md`
- chosen seam:
  remove post-run `session_status` transport from the returned stop object

## 5. Implementation

- `cortex/stop_runtime.py`
  - removed `session_status` from `StopPathOutcome`
  - stopped returning `session_status` from `run(...)`
  - added `_derived_session_status(...)`
  - switched close-session metadata, warnings, and response payload to use the
    derived status
- `cortex/core.py`
  - derives `session_status` at `on_stop(...)` closeout time
  - writes derived status into `close_session(...)`
  - threads the same config flags into metadata/warning helpers
- `tests/test_stop_runtime.py`
  - added proof that the returned stop outcome no longer carries
    `session_status`
  - preserved outward response assertions

## 6. Strongest Proof

- `observed`: the returned stop object no longer owns `session_status`, while
  outward `session_status` remains stable in response payload construction.
- `observed`: close-session and adapter-facing surfaces still consume the same
  outward status values after derivation.

## 7. Commands / Verification

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "session_status or stop_runtime_context or objective_gap or requirement_audit or truth_claims"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive session status at the boundary"`

## 8. Residual Defects

- `observed`: the returned stop object is still broad in
  `cortex/stop_runtime.py:55-62`.
- `observed`: `objective_gap_state`, `objective_gap_unchanged_attempts`, and
  the nested evidence bundles still keep the live object broader than the
  adopted `H/D/S/M` kernel semantics.

## 9. Final Verdict

- `observed`: the slice removes one top-level claim transport that no longer
  belongs to kernel-owned post-run state under the adopted semantics.
- `observed`: outward `session_status` behavior remains intact.
- `inferred`: this is the highest-leverage exact move from the new semantics
  boundary because it reduces object shape rather than only nested residue.
