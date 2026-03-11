# C-S-56 Audit — derive stop stage from returned claims plus transition

Date: 2026-03-11

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded implementation slice under the active kernel-first pre-critique program

`repo / workflow state`

- `observed`: branch `codex/kernel-math-method-hardening`
- `observed`: explicit non-session manual branch
- `observed`: local `main` still differs from `origin/main`
- `observed`: release remains parked and subordinate

`authority surfaces read`

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

`clean-boundary read`

- `observed`: after `C-S-55`, no stronger returned evidence primitive still beat
  the strongest returned-kernel compression candidate.
- `observed`: the strongest remaining critic-visible primitive inside the
  returned kernel object was stored `stop_stage` transport inside
  `kernel.claims`.
- `inferred`: that made semantic-compression pressure stronger than the next
  theorem-facing candidate and stronger than the next packaging candidate from
  the true post-`C-S-55` boundary.

`candidate comparison`

- `A` lost: the strongest theorem-facing move was broader deficit
  soundness/canonicality pressure, but no remaining implementation-backed proof
  seam beat the stored `stop_stage` primitive inside the returned claim carrier.
- `B` won: `stop_stage` was still derivable from returned `session_status` plus
  explicit `kernel.transition.objective_gap_state`, so keeping it stored inside
  `kernel.claims` no longer looked irreducible.
- `C` lost: no surviving returned evidence carrier still crossed the boundary
  with a stronger dead post-run scaffold than stored `stop_stage` transport.

`chosen seam`

- reduce `StopPathClaims` to `session_status` and `recommend_revert`;
- derive outward `stop_stage` from returned `session_status` plus explicit
  transition state inside the shared stop-claim projection helper;
- keep outward `stop_stage` compatibility unchanged.

`target files`

- `cortex/stop_runtime.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive expected to disappear`

- stored `stop_stage` transport inside `kernel.claims`

`invariants that must not move`

- outward stop payload and close-session metadata still expose `stop_stage`
- `recommend_revert` remains stored claim-core state
- no adapter-facing or bridge-facing stop meaning changes

`what changed`

- `observed`: `StopPathClaims` now stores only `session_status` and
  `recommend_revert`;
- `observed`: `_project_stop_claim_surface(...)` now derives `stop_stage` from
  returned `session_status` plus `objective_gap_state`;
- `observed`: `response_payload(...)` and `close_session_metadata(...)` now use
  that derived `stop_stage` for outward compatibility and repair-target gating.

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py -k "canonical_claims or response_payload_reads_stored_claim_surface_even_when_runtime_flags_would_disagree or close_session_metadata_reads_explicit_canonical_claims_without_local_rederivation or response_payload_reads_explicit_canonical_claims_without_local_rederivation or response_payload_and_close_session_metadata_share_claim_projection_surface or response_warnings_reads_explicit_canonical_claims_without_local_rederivation"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_stop_signals.py tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice removes one live primitive from the returned kernel
  object without widening the boundary model.
- `observed`: stored `stop_stage` no longer crosses the returned claim boundary;
  outward `stop_stage` remains a projection from returned claim core plus
  explicit transition state.
- `inferred`: that gives the live kernel a smaller returned claim carrier an
  outside critic can inspect directly in code, tests, and active authority.
