# Kernel Math Slice C-F-3 Audit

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
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_contract.py`,
  `cortex/requirements.py`, and `cortex_ops_cli/gemini_hooks.py`

## 3. Current Grounded Reality

- `observed`: after `C-B-5`, the branch returned to a clean slice boundary but
  still required a fresh decision artifact before more implementation.
- `observed`: the winning evidence-side truth seam is now closed, so the next
  strongest nearby comparison is between a stop-object provenance field and a
  remaining outward compatibility field.
- `observed`: `StopPathOutcome.required_requirement_ids_source` is stored
  internally in `cortex/stop_runtime.py:59`, assembled in
  `cortex/stop_runtime.py:185-190` and `cortex/stop_runtime.py:350-359`, and
  only emitted outward in close-session metadata at
  `cortex/stop_runtime.py:416-417`.
- `observed`: outward truth-claim `gap_entries` now sit on the compatibility side
  only after internal typing landed in `cortex/requirements.py:28-33`,
  `cortex/requirements.py:98-243`, and `cortex/stop_signals.py:272-282`.

## 4. First-Principles Framing

- `observed`: the ideal formalism still defines irreducible stop-time state as
  `X_t = (B_t, D_t, M_t)` in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:246-267`.
- `observed`: the formalism also says later slices should delete broad mixed
  outcome transport and overlapping projections where possible in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-350`.
- `observed`: the hard verdict law remains in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set remains in `cortex/stop_policy.py:106-118`.
- `inferred`: after `C-B-5`, the strongest remaining small move is now more
  likely to come from stop-object compression than from outward compatibility
  drift.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md`
  - `docs/KERNEL_MATH_SLICE_C-F-3_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: compared candidates:
  - internal `StopPathOutcome.required_requirement_ids_source` transport removal
  - outward `truth_claims_report["gap_entries"]` compatibility removal
- `observed`: selected winner:
  - `Slice C-S-11 — internal StopPathOutcome.required_requirement_ids_source transport removal`
- `observed`: exact primitive expected to disappear if the selected slice is
  real:
  - internal `StopPathOutcome.required_requirement_ids_source`
- `observed`: invariants that could not move:
  - outward metadata `required_requirement_ids_source` compatibility
  - requirement id set semantics
  - hard verdict law
  - bounded action set
  - no requirement-contract redesign
  - no outward stop-response drift
- `observed`: strongest nearby alternative that lost:
  - outward `truth_claims_report["gap_entries"]`, because it is now mainly
    runtime-facing compatibility drift rather than internal kernel compression.

## 6. Hardening Review

- `observed`: no runtime code moved in this slice.
- `observed`: the new decision note points at a state/object-model seam rather
  than continuing evidence work by momentum from `C-B-5`.
- `inferred`: this is a real hardening slice because it restores an exact next
  implementation target grounded in the post-`C-B-5` code state instead of
  leaving the branch without a selected next primitive.

## 7. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md` is now the live
  next-slice artifact and is not consumed yet.
- `observed`: no realization-model score change is justified by this docs-only
  decision slice.
- `inferred`: the next implementation prompt should start from
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_11.md` unless the live code changes
  first.

## 8. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next stop object slice"`

## 9. Final Verdict

- `observed`: the repo now has one explicit next implementation target again:
  `C-S-11`.
- `inferred`: this keeps Phase C disciplined by forcing the next move to remove
  one stop-object provenance field or fail honestly, rather than continuing by
  convenience.
