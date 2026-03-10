# Kernel Math Slice C-S-37 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from an active dirty tree on the manual branch
  with unfinished `C-S-37` edits already present in `cortex/stop_runtime.py`,
  `cortex/core.py`, and `tests/test_stop_runtime.py`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_37.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/core.py`,
  `cortex/invariants.py`, and `tests/test_stop_runtime.py`

## 3. Current Grounded Reality

- `observed`: after `C-F-67`, the branch carried one live exact implementation
  artifact: `C-S-37`.
- `observed`: the returned stop object still transported
  `InvariantReport.configured_paths` through `cortex/stop_runtime.py:322-329`.
- `observed`: outward invariant-report serialization still read configured
  paths directly in `cortex/stop_runtime.py:864-881`.
- `observed`: canonical configured paths already lived in invariant/genome
  configuration in `cortex/invariants.py:92` and `cortex/genome.py:199`.
- `observed`: raw invariant `results` still preserved the humane and
  adapter-facing evidence and remained untouched by this slice.

## 4. First-Principles Framing

- `observed`: humane and adapter-facing invariant explanation should project
  from canonical kernel state and repo configuration rather than ride as a
  second nested post-run transport layer.
- `inferred`: the smallest honest cut was to strip configured paths from the
  returned nested report after stop-state assembly and derive the outward field
  from canonical invariant configuration at the boundary.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_37.md`
  - `docs/KERNEL_MATH_SLICE_C_S_37_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive removed:
  - post-run `InvariantReport.configured_paths` transport through the returned
    stop object
- `observed`: strongest exact reason:
  - configured paths no longer carried unique post-run kernel truth once stop
    state had been assembled and could be supplied from canonical invariant
    configuration at the boundary.

## 6. Implementation

- `observed`: `cortex/stop_runtime.py` now sanitizes the returned invariant
  report to `configured_paths=[]` after pre-return stop-state assembly.
- `observed`: `_derived_invariant_report_configured_paths(...)` and
  `_serialize_invariant_report(...)` now derive outward configured paths from
  explicit boundary input instead of nested post-run state.
- `observed`: `cortex/core.py` now threads canonical genome invariant paths
  into both closeout metadata serialization and response payload construction.
- `observed`: focused proof was added in `tests/test_stop_runtime.py` for both
  the stripped post-run field and preserved outward serialization.

## 7. Hardening Review

- `observed`: the slice removed one nested explanatory transport without
  widening into invariant raw-results redesign.
- `observed`: adapter-facing invariant payload shape stayed intact because
  `_serialize_invariant_report(...)` still emits the same `configured_paths`
  field through derived boundary input.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: no live exact implementation artifact remains yet.
- `inferred`: the next Phase C move should be a fresh clean-boundary candidate
  comparison, not another implementation slice by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py -k "invariant or stop_runtime_context or objective_gap or requirement_audit or truth_claims"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive invariant paths at the boundary"`

## 10. Final Verdict

- `observed`: Slice `C-S-37` removed post-run
  `InvariantReport.configured_paths` transport from the returned stop object.
- `observed`: outward `invariant_report["configured_paths"]` remained intact
  through boundary derivation from canonical invariant configuration.
- `inferred`: this is a valid bounded compression of the returned kernel object
  and keeps the branch moving toward a decently small formal core.
