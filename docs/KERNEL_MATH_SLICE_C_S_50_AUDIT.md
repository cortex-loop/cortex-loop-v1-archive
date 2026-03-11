# C-S-50 Audit — share post-transition verdict derivation

Date: 2026-03-11

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded implementation slice under the active kernel-first pre-critique
  program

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

- `observed`: after `C-S-49`, the returned kernel boundary was already smaller,
  and the strongest remaining live defect was no longer overlapping claim-carrier
  summaries.
- `observed`: the live theorem surface still had one bounded weakness:
  `run(...)` and `canonical_claims(...)` each derived the post-transition stop
  verdict independently from the same hard facts plus transition law.
- `inferred`: that duplicated derivation path made the hard-fact sufficiency
  story weaker than it needed to be before outside critique, even though the
  code already had an explicit hard-fact carrier and explicit transition
  carrier.

`candidate comparison`

- `A` won: the strongest theorem/proof-facing move was hard-fact sufficiency in
  the strongest bounded form the live code currently supports, namely
  post-transition verdict/claim determinacy from explicit hard facts plus
  explicit transition residue.
- `B` lost: no stronger critic-visible primitive remained inside the returned
  kernel object than the duplicated post-transition verdict derivation path.
- `C` lost: broad evidence/output packaging still remains, but no packaging seam
  beat this theorem-facing move from the true post-`C-S-49` boundary.

`chosen seam`

- add one shared `StopPathRunner.final_verdict(...)` helper for the
  post-transition verdict law;
- route both `run(...)` and `canonical_claims(...)` through that helper;
- add focused tests proving changed evidence and changed deficit bundles do not
  change canonical claims when explicit hard facts and explicit transition
  residue match.

`target files`

- `cortex/stop_runtime.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive expected to disappear`

- duplicated post-transition stop-verdict derivation paths across `run(...)` and
  `canonical_claims(...)`

`invariants that must not move`

- `StopPathOutcome(kernel=..., evidence=...)` remains the returned shape
- `StopPathKernelBoundary(state, transition, claims)` remains the returned
  kernel boundary carrier
- outward payload fields and adapter-facing meaning remain materially unchanged
- typed internal `ObjectiveGapEntry` continuity remains intact

`what changed`

- `observed`: `run(...)` now computes its final post-transition verdict through
  `StopPathRunner.final_verdict(...)` at
  `cortex/stop_runtime.py:314`
- `observed`: `canonical_claims(...)` now uses that same helper at
  `cortex/stop_runtime.py:587`
- `observed`: `final_verdict(...)` now concentrates the explicit post-transition
  verdict law over `StopPathHardFacts`, `StopPathTransition`, and bounded
  mode/gate flags at
  `cortex/stop_runtime.py:598`
- `observed`: focused tests now prove canonical claims are invariant under
  changed evidence and deficit bundles when those kernel inputs match at
  `tests/test_stop_runtime.py:243`
  and `tests/test_stop_runtime.py:363`

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py -k "canonical_claims_ignore_evidence_and_deficit_when_hard_facts_and_transition_match or final_verdict_reads_only_hard_facts_and_transition or canonical_claims_embody_explicit_stop_claim_surface or response_payload_reads_stored_claim_surface_even_when_runtime_flags_would_disagree or response_payload_and_close_session_metadata_share_claim_projection_surface"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session"`
- `python3 -m pytest -q tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice does not prove full `nu(H)` sufficiency in the ideal
  mathematical sense, because the live final claim surface still depends on
  bounded transition residue.
- `observed`: it does land a real bounded proof surface an outside critic can
  inspect: once explicit hard facts and explicit transition residue are fixed,
  changed evidence and changed deficit bundles no longer perturb canonical stop
  claims.
- `inferred`: that makes the live kernel more mathematically honest before
  critique without reopening a broader structural rewrite.
