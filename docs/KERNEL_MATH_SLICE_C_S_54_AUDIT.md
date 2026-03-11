# C-S-54 Audit — remove returned challenge gap-entry transport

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

- `observed`: after `C-S-53`, no stronger theorem-facing seam still beat the
  broadest surviving returned evidence primitive.
- `observed`: the strongest remaining packaging primitive was
  `evidence.challenge_report.gap_entries`, which still crossed the returned
  boundary even though canonical challenge deficits already lived in
  `kernel.state.objective_gap_signature`.
- `inferred`: that made packaging pressure stronger than the next
  deficit-canonicality note and stronger than another returned-kernel
  compression trim from the true post-`C-S-53` boundary.

`candidate comparison`

- `A` lost: deficit soundness / canonicality remained the strongest theorem
  family, but no remaining theorem seam beat the live duplicate challenge
  deficit transport on the returned `K/E` boundary.
- `B` lost: `stop_stage` and `recommend_revert` remain irreducible claim-core
  fields, and no stronger critic-visible primitive remained inside the returned
  kernel object itself.
- `C` won: returned challenge `gap_entries` were still duplicating canonical
  deficits across `D_t` and post-run evidence transport.

`chosen seam`

- replace returned post-run `ChallengeReport` transport with a narrower
  `StopPathChallengeEvidence` carrier;
- keep only the surviving challenge witness surface in returned evidence;
- derive outward `challenge_report.gap_entries` compatibility from canonical
  challenge deficits only at the projection edge.

`target files`

- `cortex/stop_runtime.py`
- `cortex/core.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive expected to disappear`

- post-run returned challenge `gap_entries` duplication across
  `kernel.state.objective_gap_signature` and `evidence.challenge_report`

`invariants that must not move`

- canonical challenge deficits remain in `kernel.state.objective_gap_signature`
- returned challenge diagnostics remain typed in the internal evidence carrier
- outward `challenge_report` compatibility stays materially unchanged
- adapter-facing stop meaning remains materially unchanged

`what changed`

- `observed`: `StopPathEvidence.challenge_report` is now a narrower
  `StopPathChallengeEvidence` carrier without `gap_entries` transport in
  `cortex/stop_runtime.py`
- `observed`: outward `challenge_report.gap_entries` compatibility is now
  serialized only from canonical challenge deficits in
  `kernel.state.objective_gap_signature`
- `observed`: focused tests now prove the returned challenge evidence no longer
  exposes `gap_entries` while outward payload compatibility remains intact

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or challenge_report or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice removes one real returned-evidence primitive without
  widening the kernel object model or adapter surface.
- `observed`: canonical challenge deficits now stay only in `D_t`; post-run
  evidence carries only the surviving challenge witness surface.
- `inferred`: that gives the live kernel a sharper `K/E/C/O` partition an
  outside critic can inspect directly in code, tests, and outward behavior.
