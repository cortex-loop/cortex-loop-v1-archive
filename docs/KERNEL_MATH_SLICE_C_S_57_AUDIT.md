# C-S-57 Audit — prove contract and invariant deficit canonicality

Date: 2026-03-11

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded theorem/proof slice under the active kernel-first pre-critique program

`repo / workflow state`

- `observed`: branch `codex/kernel-math-method-hardening`
- `observed`: explicit non-session manual branch
- `observed`: local `main` still differs from `origin/main`
- `observed`: release remains parked and subordinate
- `observed`: the true current boundary at session start matched post-`C-S-56`
  rather than the stale post-`C-S-55` handoff

`authority surfaces read`

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

`theorem target selection`

- `observed`: challenge-side canonicality had already been tightened in `C-S-53`
- `observed`: requirement/truth-side canonicality had already been tightened in
  `C-S-55`
- `observed`: the strongest remaining theorem-facing gap from the true
  post-`C-S-56` boundary was the still-unearned proof surface for contract-side
  and invariant-side deficit canonicality
- `inferred`: that beat the next packaging and compression candidates because it
  directly tests whether `alpha_c(E)` is still honest in the remaining
  namespaces without widening the returned boundary model

`formal target`

- contract deficits are a function only of typed structured-stop facts:
  `structured_stop_violation`, `strict_message_fallback_violation`,
  `stop_fields_fallback_used`, and `stop_source`
- warnings prose and diagnostic prose do not affect canonical contract deficits
- invariant deficits are a function only of typed invariant witness state
- invariant result statuses map canonically as:
  - `fail -> failed`
  - `error -> execution_failed`
  - `missing -> missing_path`
- diagnostics prose alone does not induce canonical invariant deficits

`target files`

- `tests/test_stop_signals.py`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive or proof surface tightened`

- contract/invariant deficit canonicality was tightened as a focused proof
  surface; runtime extraction logic already satisfied the theorem boundary, so
  this slice did not require a runtime edit

`invariants that must not move`

- no outward payload shape changes
- no adapter-facing meaning changes
- no prose reconstruction of canonical contract or invariant deficits
- no widening of `StopPathKernelBoundary` or `StopPathEvidence`

`what changed`

- `observed`: focused tests now prove `_contract_gap_entries(...)` follows only
  typed structured-stop facts across the strict fallback, trailer fallback, and
  missing-structured-fields cases
- `observed`: focused tests now prove unrelated warning/diagnostic prose changes
  do not affect the canonical contract slice of `alpha_c(E)`
- `observed`: focused tests now prove `_invariant_gap_entries(...)` maps typed
  invariant result state canonically as `fail -> failed`,
  `error -> execution_failed`, and `missing -> missing_path`
- `observed`: focused tests now prove `pass` induces no invariant deficit and
  diagnostics-only invariant surfaces induce no canonical invariant deficit
- `observed`: active kernel-math docs now record that the bounded proof surface
  for deficit soundness / canonicality includes contract and invariant
  extraction, not only challenge and requirement/truth tightening

`commands and proof`

- `python3 -m pytest -q tests/test_stop_signals.py -k "contract or invariant"`
- `python3 -m pytest -q tests/test_stop_signals.py`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice materially tightens one theorem surface in
  code/spec/tests without widening the runtime model
- `observed`: contract canonical deficits are now audit-grade proven to depend
  only on typed structured-stop facts
- `observed`: invariant canonical deficits are now audit-grade proven to depend
  only on typed invariant result state and not diagnostics prose
- `inferred`: this gives the live kernel a stronger bounded `alpha_c(E)` proof
  surface that an outside critic can inspect directly in code, tests, and active
  authority

