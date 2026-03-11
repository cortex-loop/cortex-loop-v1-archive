# C-S-55 Audit — preserve canonical requirement and truth deficits from typed report witnesses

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

- `observed`: after `C-S-54`, no stronger returned evidence primitive still beat
  the strongest theorem-facing candidate.
- `observed`: the strongest remaining theorem seam was requirement/truth-side
  deficit soundness / canonicality, where typed internal report witnesses could
  still disappear from `alpha_c(E)` if the parallel helper field was absent.
- `inferred`: that made theorem/proof pressure stronger than the next returned
  kernel compression trim and stronger than the next packaging candidate from
  the true post-`C-S-54` boundary.

`candidate comparison`

- `A` won: requirement/truth-side canonicality had a clean implementation-backed
  seam in `build_objective_gap_signature(...)` and removed a real canonicality
  hole instead of only renaming theorem targets.
- `B` lost: `stop_stage` and `recommend_revert` remain irreducible claim-core
  fields, and no stronger critic-visible primitive remained inside the returned
  kernel object itself.
- `C` lost: no surviving returned evidence carrier still crossed the boundary
  with a stronger dead post-run scaffold than the requirement/truth canonicality
  hole.

`chosen seam`

- requirement-side canonical deficits now fall back from `details.gap_entries`
  to typed internal `report.gap_entries`, and then to `missing_required_ids`,
  when helper transport is absent;
- truth-side canonical deficits now fall back from the parallel `gap_entries`
  helper field to typed internal `report.gap_entries` when helper transport is
  absent.

`target files`

- `cortex/stop_signals.py`
- `tests/test_stop_signals.py`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive expected to disappear`

- report-present requirement/truth deficit erasure when typed internal report
  entries survive but the parallel helper field does not

`invariants that must not move`

- challenge-side canonicality remains as landed in `C-S-53`
- no invalid-shape or prose reconstruction is introduced for truth claims
- outward payload and adapter-facing stop meaning remain materially unchanged

`what changed`

- `observed`: `_requirement_gap_entries(...)` now falls back to typed internal
  report `gap_entries`, and then to `missing_required_ids`, when `details` no
  longer carries the canonical entries;
- `observed`: `_truth_claims_gap_entries(...)` now falls back to typed internal
  report `gap_entries` when the parallel `gap_entries` helper field is absent;
- `observed`: focused tests now prove typed internal report witnesses still
  induce canonical requirement/truth entries in `alpha_c(E)`.

`commands and proof`

- `python3 -m pytest -q tests/test_stop_signals.py -k "requirement or truth_claim"`
- `python3 -m pytest -q tests/test_stop_signals.py`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice removes one real canonicality hole without widening the
  returned boundary model.
- `observed`: canonical requirement/truth deficits no longer disappear merely
  because a parallel helper field is absent while the typed internal report still
  witnesses the gap.
- `inferred`: that gives the live kernel a stronger bounded `alpha_c(E)` proof
  surface an outside critic can inspect directly in code, tests, and active
  authority.
