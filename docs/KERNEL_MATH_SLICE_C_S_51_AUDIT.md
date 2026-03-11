# C-S-51 Audit — shrink returned stop evidence carriers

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

- `observed`: after `C-S-50`, the returned kernel boundary already had explicit
  state, transition, and reduced claim carriers, and the main outward
  claim-bearing path already shared one projection helper.
- `observed`: the strongest remaining live primitive was not inside
  `kernel.claims` or the shared outward claim projection; it was inside the
  returned evidence boundary, where `run(...)` still packed sanitized
  `RequirementAuditEvaluation` / `TruthClaimsEvaluation`-shaped carriers into
  `StopPathEvidence` even though those post-run fields no longer drove kernel
  meaning.
- `inferred`: that made evidence/output packaging stronger than the next
  theorem-facing or semantic-compression candidate from the true post-`C-S-50`
  boundary.

`candidate comparison`

- `A` lost: the strongest theorem/proof-facing move was deficit
  soundness/canonicality, but no bounded proof surface at this boundary beat the
  live returned-evidence primitive.
- `B` lost: no stronger critic-visible primitive remained inside the returned
  kernel object itself than the surviving post-run evidence scaffolding.
- `C` won: shrink the returned requirement/truth evidence carriers to the
  surviving witness surface and stop returning broader sanitized evaluation
  object shape.

`chosen seam`

- replace post-run returned `RequirementAuditEvaluation` / `TruthClaimsEvaluation`
  carriers inside `StopPathEvidence` with smaller explicit evidence carriers;
- preserve the returned report/warning witness surface needed for outward repair
  and report projection;
- prove that the internal returned evidence boundary no longer exposes dead
  `details`, `gap`, `missing`, `diagnostics`, `warnings`, or `gap_entries`
  scaffolding fields where those are no longer load-bearing.

`target files`

- `cortex/stop_runtime.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive expected to disappear`

- sanitized post-run `RequirementAuditEvaluation` / `TruthClaimsEvaluation`
  scaffolding carried through the returned evidence boundary

`invariants that must not move`

- `StopPathOutcome(kernel=..., evidence=...)` remains the returned shape
- `StopPathKernelBoundary(state, transition, claims)` remains the returned
  kernel boundary carrier
- outward payload fields and adapter-facing meaning remain materially unchanged
- typed internal `ObjectiveGapEntry` continuity remains intact

`what changed`

- `observed`: `StopPathEvidence` now stores
  `StopPathRequirementAuditEvidence(report, warnings)` and
  `StopPathTruthClaimsEvidence(report)` instead of broader post-run evaluation
  carriers in `cortex/stop_runtime.py:69-99`
- `observed`: `StopPathRunner.run(...)` now returns only that smaller
  requirement/truth witness surface at `cortex/stop_runtime.py:333-340`
- `observed`: derived repair/report helpers now consume those smaller returned
  evidence carriers in `cortex/stop_runtime.py:944-1050`
- `observed`: focused tests now prove the returned evidence boundary no longer
  exposes dead evaluation-shape fields while outward payload compatibility stays
  intact in `tests/test_stop_runtime.py:1802-1981`
  and `tests/test_stop_runtime.py:1989-2085`

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py -k "requirement_details or requirement_diagnostics or requirement_missing or truth_claims_diagnostics or serializes_typed_requirement_and_truth_gap_entries or response_payload_derives_enforcement_pass_without_internal_field or response_payload_derives_terminate_session_without_internal_field or canonical_claims_ignore_evidence_and_deficit_when_hard_facts_and_transition_match"`
- `python3 -m pytest -q tests/test_stop_runtime.py -k "objective_gap_signature or stop_attempt_signature or challenge_diagnostics or repair_targets"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session"`
- `python3 -m pytest -q tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice does not prove a new theorem by itself, but it removes
  one live packaging primitive from the returned evidence boundary.
- `observed`: the returned evidence boundary now keeps only the surviving
  requirement/truth report and warning witness surface instead of broader
  sanitized evaluation-object shape.
- `inferred`: that makes the `K/E/C/O` partition sharper before outside critique
  without widening into adapter redesign or another kernel-object rewrite.
