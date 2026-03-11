# C-S-59 Audit — prove requirement-gate completeness without post-alpha repair

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded implementation-backed theorem slice under the active kernel-first
  pre-critique program

`repo/workflow state`

- `observed`: current branch at slice start was
  `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was
  `1abfa5ba86641827e121589e5b4f71f1878aa4d7`
- `observed`: this remained the explicit non-session manual branch, so
  `finalize` was the correct closeout path and neither publish nor reconcile
  was opened

`authority surfaces read`

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

`first-principles framing`

- problem being solved:
  - `observed`: `C-S-58` removed the synthetic `unknown_stop_failure` branch and
    proved direct canonical deficits for current contract, challenge,
    requirement, and invariant failure producers
  - `observed`: the runtime completeness story for the current
    `failed_requirements` family was still only partial at the theorem surface
    because requirement-audit missing and truth-claims gap sub-producers were
    not yet proved to induce direct canonical deficits in runtime tests
- irreducible requirement:
  - all current live `failed_requirements` producer shapes should already induce
    direct canonical deficits from typed witnesses without any post-`alpha_c(E)`
    repair step
- strongest alternative that lost:
  - broader namespace-local canonicality tightening lost because the stronger
    remaining Gap-1 defect had moved to broader cross-namespace completeness for
    the requirement gate family rather than another extractor-local rule

`implementation trace`

- exact files changed:
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
  - `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
  - `docs/KERNEL_MATH_SLICE_C_S_59_AUDIT.md`
- exact seam changed:
  - added focused runtime proofs that the current `failed_requirements` family
    is complete at the live boundary:
    - requirement-audit gap
    - requirement-audit missing when required
    - truth-claims gap
  - runtime extraction logic was left unchanged because the tests proved the
    current live code already satisfied this bounded completeness theorem

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py -k "synthetic_unknown_failure or requirement-missing-gap-complete or truth-gap-complete or failed_requirements_keeps_truth_claim_deficit_without_synthetic_unknown_failure or missing_requirement_audit_keeps_canonical_requirement_deficit_without_synthetic_unknown_failure"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_stop_signals.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- strongest proof:
  - focused runtime tests now prove the current `failed_requirements` family is
    complete at the live boundary: requirement-audit gap, requirement-audit
    missing when required, and truth-claims gap each induce direct canonical
    deficits without synthetic post-`alpha_c(E)` repair
- primitive removed:
  - no runtime primitive disappeared; the slice tightened the theorem surface by
    proving an already-live completeness property
- residual defects:
  - broader deficit soundness/canonicality beyond the current live producer set,
    memory sufficiency, projection conservativity beyond the current seams, and
    adapter-preservation proof pressure remain open
