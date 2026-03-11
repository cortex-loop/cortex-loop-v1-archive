# C-S-63 Audit — omit empty requirement/truth evidence shells

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded Gap-3 packaging slice under the active kernel-first pre-critique
  program

`repo/workflow state`

- `observed`: current branch at slice start was
  `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was
  `86c47f44cde2789201ad0d4f0a3f0832b79361b6`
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
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_61.md`

`first-principles framing`

- problem being solved:
  - `observed`: `StopPathEvidence` still always crossed the boundary with
    `requirement_audit` and `truth_claims` shell carriers even when no report
    or warning witness surface survived
- irreducible requirement:
  - empty requirement/truth shells should not cross the returned evidence
    boundary; outward `requirement_audit_report` / `truth_claims_report`
    compatibility can stay `None` at projection time instead
- strongest alternative that lost:
  - remaining returned evidence carriers lost because the strongest live
    primitive was the broader composition rule that still forced empty shells
    into `StopPathEvidence`
- strongest blocker that lost:
  - blocker / stop boundary lost because the narrower optional-carrier move was
    clean and did not require theorem, compression, or adapter changes

`implementation trace`

- exact files changed:
  - `cortex/stop_runtime.py`
  - `cortex/core.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
  - `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
  - `docs/KERNEL_MATH_SLICE_C_S_63_AUDIT.md`
- exact seam changed:
  - `StopPathEvidence.requirement_audit` and `.truth_claims` are now optional
  - `run(...)` now omits those carriers when no report or warning witness
    surface survives
  - warning/metadata/response helpers now treat `None` as “no carrier crossed
    the boundary”
- primitive expected to disappear:
  - empty post-run requirement/truth shell carriers in `StopPathEvidence`

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py -k "requirement_audit or truth_claims or challenge_report or repair_targets"`
- `python3 -m pytest -q tests/test_core.py -k "requirement_audit_report or truth_claims_report or challenge_report or stop"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_stop_signals.py tests/test_requirements.py`
- `python3 -m pytest -q tests/test_stop_signals.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_core.py -k "challenge_report or challenge_unverified_categories or stop"`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- strongest proof:
  - when no requirement/truth witness surface survives, the returned evidence
    boundary now omits those carriers entirely while outward
    `requirement_audit_report` / `truth_claims_report` compatibility remains
    `None` and the derived diagnostics/gap fields remain empty/false
- residual defects:
  - `StopPathEvidence` is still broad beside the returned kernel boundary
  - later Gap-3 work should be judged from this new post-`C-S-63` boundary
