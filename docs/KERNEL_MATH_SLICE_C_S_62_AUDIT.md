# C-S-62 Audit — shrink returned challenge evidence to witness surface

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded Gap-3 packaging slice under the active kernel-first pre-critique
  program

`repo/workflow state`

- `observed`: current branch at slice start was
  `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was
  `14a7e820420d47ef6704809881fe6ffd239d8f79`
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
  - `observed`: returned challenge evidence still crossed the boundary with
    derived post-run summary fields (`missing_categories`,
    `unverified_categories`, `uncheckable_categories`, `ok`) even though the
    surviving challenge witness surface already carried `results`,
    `diagnostics`, and `config_warnings`, and `hard_facts.challenge_ok` already
    carried the gate result
- irreducible requirement:
  - the returned evidence boundary should keep surviving challenge witness
    state, while outward compatibility summaries remain projection-only
- strongest alternative that lost:
  - broader `StopPathEvidence` composition work lost because the strongest live
    packaging primitive was already local to the returned challenge carrier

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
  - `docs/KERNEL_MATH_SLICE_C_S_62_AUDIT.md`
- exact seam changed:
  - removed `missing_categories`, `unverified_categories`,
    `uncheckable_categories`, and `ok` from `StopPathChallengeEvidence`
  - derived those outward compatibility fields from surviving `results` plus
    `hard_facts.challenge_ok` at warning/metadata/response projection time

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py -k "challenge_report or repair_targets or close_session_metadata or response_payload_derives_challenge_diagnostics"`
- `python3 -m pytest -q tests/test_core.py -k "challenge_report or challenge_unverified_categories or stop"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_stop_signals.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- strongest proof:
  - the returned challenge evidence carrier no longer exposes
    `missing_categories`, `unverified_categories`, `uncheckable_categories`, or
    `ok`, while outward `challenge_report` and close-session metadata still
    preserve those compatibility summaries from surviving challenge results plus
    `hard_facts.challenge_ok`
- primitive removed:
  - derived challenge summary transport inside the returned evidence boundary
- residual defects:
  - `StopPathEvidence` is still broad beside the returned kernel boundary
  - later Gap-3 work should be judged from the new post-`C-S-62` boundary
