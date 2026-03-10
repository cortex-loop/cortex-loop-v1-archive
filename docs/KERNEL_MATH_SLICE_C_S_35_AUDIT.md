# Kernel Math Slice C-S-35 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass began from a clean tree after `C-F-63`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_35.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: the returned stop object still carried post-run
  `InvariantReport.recommend_revert` in `cortex/stop_runtime.py:314-317`.
- `observed`: outward invariant payloads and stop response `recommend_revert`
  already had the information needed to re-derive that truth from invariant
  results plus the existing hook policy flag in `cortex/invariants.py:64-72`
  and `cortex/genome.py:90-99`.
- `observed`: adapter-facing bridge tests still consume outward response fields,
  not the internal nested post-run transport.

## 4. First-Principles Framing

- `observed`: humane and adapter-facing explanation should increasingly become
  a boundary projection from canonical kernel state rather than a second hidden
  post-run state layer.
- `inferred`: `InvariantReport.recommend_revert` is now a bounded post-run
  policy consequence, not irreducible stop-time state.
- `inferred`: the smallest honest repair is to derive that consequence at the
  boundary from invariant results and the existing hook flag, not to widen into
  invariant-report redesign.

## 5. Exact Seam

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_35.md`
  - `docs/KERNEL_MATH_SLICE_C_S_35_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: primitive expected to disappear:
  - post-run `InvariantReport.recommend_revert` transport through the returned
    stop object

## 6. Implementation

- `observed`: `run(...)` now sanitizes returned `InvariantReport` to
  `recommend_revert=False` after stop-state assembly in
  `cortex/stop_runtime.py:314-317`.
- `observed`: `_derived_invariant_report_recommend_revert(...)` and
  `_serialize_invariant_report(...)` now re-derive outward invariant
  `recommend_revert` from invariant results plus the existing hook flag in
  `cortex/stop_runtime.py:805-832`.
- `observed`: `response_payload(...)` now emits outward `invariant_report` from
  that derived serializer in `cortex/stop_runtime.py:523-527`.
- `observed`: `_derived_recommend_revert(...)` now consumes the derived
  invariant recommendation rather than the stored post-run field in
  `cortex/stop_runtime.py:890-918`.
- `observed`: `core.on_stop(...)` now uses the same derived invariant payload
  for executive record closeout in `cortex/core.py:409-421`.

## 7. Hardening Review

- `observed`: the returned nested invariant object no longer transports a live
  post-run policy consequence.
- `observed`: outward invariant serialization and outward stop response
  `recommend_revert` remain unchanged under focused stop/core/bridge proof.
- `inferred`: this makes the stop object smaller without weakening adapter
  behavior or humane stop explanation.

## 8. Commands and Proof

- `python3 -m pytest -q tests/test_stop_runtime.py -k "invariant or recommend_revert or stop_runtime_context"`
- `python3 -m pytest -q tests/test_core.py -k "recommend_revert or invariant_report or truth_claims or requirement_audit or stop_runtime_context or objective_gap"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive invariant revert at the boundary"`

Strongest focused proof:

- `tests/test_stop_runtime.py` now proves the returned outcome carries
  `invariant_report.recommend_revert == False` while
  `StopPathRunner.invariant_report_payload(...)["recommend_revert"]` remains
  `True` from the same invariant result surface.

## 9. Final Verdict

- `observed`: Slice `C-S-35` removed post-run
  `InvariantReport.recommend_revert` transport from the returned stop object.
- `observed`: outward invariant payloads and stop response `recommend_revert`
  remain stable through derived serialization and derived verdict replay.
- `observed`: the branch is back at a clean slice boundary with no live next
  exact implementation artifact selected yet.
