# Kernel Math Slice C-S-10 Audit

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
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_10.md`
- live code in `cortex/stop_runtime.py`, `cortex_ops_cli/gemini_hooks.py`, and
  `cortex_ops_cli/openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: `StopPathOutcome` still carried `repair_targets` as an internal
  stored field in `cortex/stop_runtime.py:49-72`, even though the data was
  already derived from current stop evidence via `_build_repair_targets(...)` in
  `cortex/stop_runtime.py:561-837`.
- `observed`: runtime construction computed and stored that field in
  `cortex/stop_runtime.py:351-385`.
- `observed`: after construction, internal enforcement did not consume
  `outcome.repair_targets`; the field was only forwarded outward in
  `cortex/stop_runtime.py:455-457` and `cortex/stop_runtime.py:509-511`.
- `observed`: outward assisted consumers depended on the emitted `repair_targets`
  field, not on internal `StopPathOutcome` storage, in
  `cortex_ops_cli/gemini_hooks.py:269-296` and
  `cortex_ops_cli/openai_app_server_bridge.py:541-545`.

## 4. First-Principles Framing

- `observed`: the ideal formalism says later slices should delete fields outside
  explicit `B_t`, `D_t`, and `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:248-340`).
- `observed`: the hard verdict law remains in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains in `cortex/stop_policy.py:106-118`.
- `inferred`: internal `repair_targets` storage was a derived transport surface,
  not irreducible kernel state, so the smallest honest move was to remove that
  field and derive the outward field at the boundary.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_10.md`
  - `docs/KERNEL_MATH_SLICE_C_S_10_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive to disappear:
  - internal `StopPathOutcome.repair_targets`
- `observed`: invariants that could not move:
  - outward `repair_targets` compatibility
  - repair-target taxonomy and wording
  - hard verdict law
  - bounded action set
  - no evidence algebra redesign
- `observed`: strongest nearby alternative that lost:
  - widening into repair-target taxonomy redesign or broader stop-object
    compression beyond this one field.

## 6. Implementation

- `observed`: `StopPathOutcome` no longer stores `repair_targets` in
  `cortex/stop_runtime.py:49-71`.
- `observed`: stop runtime no longer computes and stores the field during `run`
  in `cortex/stop_runtime.py:350-372`.
- `observed`: new `_derived_repair_targets(...)` centralizes outward derivation
  from the surviving stop evidence/state fields in
  `cortex/stop_runtime.py:549-561`.
- `observed`: close-session metadata now derives outward `repair_targets` at the
  boundary in `cortex/stop_runtime.py:375-448`.
- `observed`: stop response payload now derives outward `repair_targets` at the
  boundary in `cortex/stop_runtime.py:451-506`.
- `observed`: proof now asserts the internal field is gone while outward repair
  targets still derive correctly in `tests/test_stop_runtime.py:127-159`,
  `tests/test_stop_runtime.py:169-198`,
  `tests/test_stop_runtime.py:220-277`.

## 7. Hardening Review

- `observed`: live runtime behavior stayed bounded because outward
  `repair_targets` still come from the same `_build_repair_targets(...)`
  function.
- `observed`: the targeted proofs passed for stop runtime, kernel stop outputs,
  and the two assisted consumers:
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - `tests/test_gemini_hooks_bridge.py`
  - `tests/test_openai_app_server_bridge.py`
- `observed`: one test fixture had previously embedded a partial hand-stored
  `repair_targets` list inconsistent with the full derived output; the proof was
  corrected to match live derivation rather than preserve that partial transport.
- `inferred`: this is a real state/object-model compression slice because one
  stored derived field is gone and outward behavior is still preserved.

## 8. Closure Review

- `observed`: the branch is back at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_10.md` is now consumed
  decision provenance rather than an unimplemented next-step note.
- `observed`: no realization-model score change is justified by this slice,
  because user-visible runtime behavior did not materially change.
- `inferred`: fresh candidate comparison should reopen before any further Phase C
  implementation rather than assuming the next seam by momentum.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_stop_runtime.py tests/test_core.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: derive repair targets at the boundary"`

## 10. Final Verdict

- `observed`: Slice C-S-10 removed internal `StopPathOutcome.repair_targets`
  transport and preserved outward repair-target compatibility.
- `inferred`: this is the exact bounded compression the decision artifact asked
  for, and it moves the live stop object closer to the explicit `B_t` / `D_t` /
  `M_t` target.
