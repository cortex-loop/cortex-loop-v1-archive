# Adapter Validation Contract

This file owns the shared `0.1` adapter release contract, shared harness contract,
scenario matrix, evidence schema, classification rules, and final readiness table.
It does not replace [ADAPTERS.md](ADAPTERS.md), which remains the user-facing
runtime status and caveat reference.

Adapters are not the product. Cortex is a completion-boundary enforcement kernel.
This contract exists only to prove that shipped runtime surfaces preserve the
kernel's truthful stop behavior in a fresh project.

## Shared Release Contract

An adapter is only release-ready for `0.1` if all of the following are true:

- it installs into a clean virtual environment and clean project
- `cortex init` succeeds
- `cortex runtime install --profile <adapter>` succeeds
- `cortex check` validates the installed runtime and reports only expected caveats
- the real runtime surface can be invoked, not just Python internals
- the runtime drives the refactored kernel through one passing task
- the runtime fails truthfully on one malformed or unsupported stop case
- the runtime fails truthfully on one evidence or truth-gap case
- the run leaves replayable, sanitized, machine-readable evidence

## Shared Harness Contract

Every live track should use the same harness:

- one tiny deterministic Python project
- one real, fixable bug
- one target test command
- one strict validation profile

Required harness patch after `cortex init`:

- `project.trust_profile = "trusted"`
- `invariants.execution_mode = "host"`
- `repomap.enabled = true`
- `repomap.prefer_ast_graph = false`
- `hooks.mode = "strict"`
- `hooks.fail_on_missing_challenge_coverage = true`
- `hooks.require_requirement_audit = true`
- `hooks.fail_on_requirement_audit_gap = true`
- `hooks.require_evidence_for_passed_requirement = true`
- `hooks.require_structured_stop_payload = true`
- `hooks.allow_message_stop_fallback = false`

The committed harness template also carries a baseline heuristic repo-map artifact
at `.cortex/artifacts/repomap/latest.json` so `cortex check` does not emit an
unrelated repo-map warning during adapter validation.

For live validation, prefer trusted/host execution so adapter readiness measures
runtime truth behavior rather than container availability.

## Shared Scenario Matrix

| Scenario | What it proves | Pass condition |
| --- | --- | --- |
| `install_bootstrap` | clean venv and clean project install path | `pip install`, `cortex init`, strict harness patch, and `cortex runtime install --profile <adapter>` all succeed; expected files exist |
| `check_wiring` | shipped validator sees the installed runtime honestly | `cortex check --json --write-status` succeeds and reports only the shared trusted/host warning plus explicit adapter-specific caveats for that adapter |
| `pass_minimal` | real runtime can drive the kernel through a true pass | target bug is fixed, target test passes, structured stop is present, session evidence shows truthful pass |
| `structured_gap` | malformed or omitted structured stop is blocked truthfully | runtime denies, blocks, or halts and evidence records `structured_stop_violation` or equivalent |
| `truth_gap` | unsupported completion claim is blocked truthfully | runtime refuses close and evidence records requirements or truth gap, or a truthful `stuck` outcome |
| `adapter_caveat` | runtime-specific watchlist is proven or remains caveated | adapter-specific lane below is satisfied with evidence |

Here, `install_bootstrap` is shared harness bootstrap proof. It is not the
public packaging recommendation; public install posture lives in
[INSTALL.md](INSTALL.md).

Adapter-specific caveat lanes:

- Claude: `SessionStart` may be absent; that lands as a runtime caveat while `PreToolUse`, `PostToolUse`, and `Stop` still prove the boundary.
- OpenAI: `probe-model`, `probe-approval-blocking`, and `probe_terminality` are mandatory evidence lanes. `probe_terminality` is a native precondition gate: it proves whether the App Server can reach a usable terminal bridge response before the shared `pass_minimal` semantic lane is retried.
- Gemini: retry-path and watchlist behavior must be re-proven through the current shipped bridge path.

Runtime-specific stop rendering rules:

- Claude Stop hooks deliver completion evidence through `last_assistant_message`; pass and negative lanes may use one-line `STOP_FIELDS_JSON` when the Claude adapter normalizes it into `payload.stop_fields` before strict evaluation.
- Gemini pass and negative lanes may use `STOP_FIELDS_JSON` because the shipped bridge normalizes it into `payload.stop_fields`.
- OpenAI pass and negative lanes may use `STOP_FIELDS_JSON` because the shipped bridge parses it into `stop_fields` before kernel dispatch. That applies to both native and assisted OpenAI mode.
- OpenAI assisted mode is product-real and now has committed supplemental live proof under `tests/fixtures/adapter_validation/openai/assisted_preview.*`. The current `0.114.0` capture uses the H2 objective-gap taxonomy (`objective_gap_state = "substituted"`), so it proves the assisted surface and bounded corrective-pass behavior on the current label vocabulary. A fresh rerun in the six-issue `0.114.0` investigation did not finish in a useful bounded interval, so the last successful committed `assisted_preview.*` capture remains the supplemental proof surface. Assisted still does not populate the shared readiness rows.
- OpenAI native terminality now has supplemental live proof under `tests/fixtures/adapter_validation/openai/probe_terminality.*`. The current `0.114.0` proof reaches terminal bridge JSON, a usable session id, a Stop event, and `payload.stop_fields`, but still records `turn_completed_missing_used_task_complete_fallback`, so it remains a native precondition gate rather than a readiness-row result by itself.
- Support-only user-flow comparisons now also live in [OPENAI_0_114_USER_FLOW_COMPARISON.md](OPENAI_0_114_USER_FLOW_COMPARISON.md). They do not replace the shared harness rows, but they do strengthen the practical OpenAI classification: raw/native/assisted tie on trivial bugfixes, native/assisted only modestly beat raw on lighter evidence formatting, and raw/native/assisted all fail an under-specified canonical `STOP_FIELDS_JSON` task on the installed runtime path.

## Evidence Schema and Hygiene

Repo artifact path pattern:

- `tests/fixtures/adapter_validation/<adapter>/<scenario>.json`
- `tests/fixtures/adapter_validation/<adapter>/<scenario>.session_events.json`
- `tests/fixtures/adapter_validation/<adapter>/<scenario>.status.json`
- `tests/fixtures/adapter_validation/<adapter>/PROVENANCE.json`

Local-only raw evidence path pattern:

- `.cortex/adapter_validation/<adapter>/<run_id>/...`

Raw transcripts are local operator evidence and are not committed by default.
Sanitized fixtures, exported session events, provenance metadata, and summarized
readiness rows are the repo artifacts.

Required top-level fields:

- `schema_version`
- `adapter`
- `scenario`
- `result`
- `runtime`
- `environment`
- `commands`
- `observed`
- `artifacts`
- `provenance`

Required nested evidence fields:

- `runtime.profile`
- `runtime.surface`
- `runtime.adapter_path`
- `runtime.runtime_version`
- `runtime.schema_pin`
- `runtime.model`
- `environment.os`
- `environment.python_version`
- `environment.cortex_version`
- `environment.execution_mode`
- `environment.fresh_venv`
- `environment.git_initialized`
- `environment.project_label`
- `commands.install`
- `commands.init`
- `commands.runtime_install`
- `commands.check`
- `commands.invoke`
- `commands.test`
- `observed.exit_codes`
- `observed.session_id_label`
- `observed.hook_sequence`
- `observed.session_status`
- `observed.enforcement_pass`
- `observed.proceed`
- `observed.stop_fields_source`
- `observed.stop_fields_parse_error`
- `observed.structured_stop_violation`
- `observed.challenge_coverage_missing`
- `observed.requirement_audit_gap`
- `observed.truth_claims_gap`
- `observed.requirements_gate_gap`
- `observed.coverage_gaps`
- `observed.warnings`
- `artifacts.session_events`
- `artifacts.status_artifact`
- `artifacts.prompt_template`
- `artifacts.raw_capture_sha256`
- `provenance.source`
- `provenance.captured_at_utc`
- `provenance.captured_with.cli`
- `provenance.captured_with.model`
- `provenance.sanitized_fields`
- `provenance.operator_notes`

Required readiness-row fields:

- `adapter`
- the six scenario result cells
- `classification`
- `caveats`
- `evidence_refs`
- `last_validated_utc`

## Repo-Contained Proof Already Present

Current repo proof already covers part of the contract. This section is
supporting proof only. It does not populate the readiness table and it is not
release evidence.

- [../tests/test_cli.py](../tests/test_cli.py) covers `cortex init`, runtime install, `cortex check`, session event export, and status artifact surfaces.
- [../tests/test_adapters.py](../tests/test_adapters.py), [../tests/test_hooks.py](../tests/test_hooks.py), [../tests/test_gemini_hooks_bridge.py](../tests/test_gemini_hooks_bridge.py), and [../tests/test_openai_app_server_bridge.py](../tests/test_openai_app_server_bridge.py) cover normalization and shipped hook or bridge semantics, including malformed stop handling and truthful gap propagation.
- [../tests/test_preflight_openai_probe_v121.py](../tests/test_preflight_openai_probe_v121.py) and [../tests/test_runtime_latency_regression.py](../tests/test_runtime_latency_regression.py) cover current OpenAI probe behavior and runtime latency envelopes.
- Gemini fixture provenance and hygiene are already covered in [../tests/test_gemini_fixture_provenance.py](../tests/test_gemini_fixture_provenance.py) and [../tests/test_gemini_fixture_hygiene.py](../tests/test_gemini_fixture_hygiene.py).

What is still missing before a real `0.1` claim:

- clean-venv fresh-project proof for each adapter
- one shared validation project reused across all adapters
- live provider invocation for each adapter
- generalized provenance and hygiene tests across all adapter-validation fixtures
- one adapter-specific caveat lane per runtime

## Shared Classification Rules

Use one decision table for all adapters:

- `Shipped`
  - clean install path proven
  - real invocation proven
  - pass and negative lanes proven
  - no unresolved boundary-critical gap
  - any remaining caveats are non-critical and do not create real enforcement or operator-risk pressure

- `Shipped with watchlist`
  - real invocation proven
  - enforcement works
  - one known runtime quirk still creates real enforcement or operator-risk pressure
  - the guard or caveat is explicitly documented and tested

- `Experimental`
  - install path and some runtime behavior work
  - but one boundary-critical guarantee is still unproven or unstable

- `Paused`
  - technically may work, but is intentionally outside `0.1` product support

Do not pre-classify an adapter optimistically. The shared contract decides the class.

## Final Readiness Table

This table starts at `Unvalidated` and only changes when live evidence exists.

| Adapter | `install_bootstrap` | `check_wiring` | `pass_minimal` | `structured_gap` | `truth_gap` | `adapter_caveat` | Classification | Caveats | Evidence refs | Last validated |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude | Pass | Pass | Pass | Pass | Pass | Pass | Shipped | Local `claude-code 2.1.63`: the shipped adapter preserves truthful pass and truthful failure through real Claude Code runs. `SessionStart` remains runtime-optional on some builds, but `PreToolUse`, `PostToolUse`, and `Stop` remain sufficient to preserve the truthful boundary. | [claude fixtures](../tests/fixtures/adapter_validation/claude/) | 2026-03-06 |
| OpenAI | Pass | Pass | Fail | Pass | Fail | Pass | Experimental | Latest validated `codex-cli 0.114.0`: clean install, real App Server invocation, truthful malformed-stop rejection, approval-blocking, and native terminality are proven on the current App Server surface. `probe-model` is proven on `gpt-5.3-codex`, dedicated file-change approval blocking is freshly proven, and live `0.114.0` captures exercised command approvals with proposed exec-policy amendments. Current App Server docs expose command approvals, file-change approvals, and command-scoped `additionalPermissions`; no standalone permissions approval request is currently documented or observed. The shared native semantic lanes are now uniformly unclosed rather than cleanly split: repeated `gpt-5.3-codex` positive-lane reruns no longer timed out, but they ended as `missing_challenge_coverage` because `challenge_coverage` was shaped as a list instead of the required category object, while repeated `gpt-5.3-codex` `truth_gap` reruns and confirmatory `gpt-5.2-codex` reruns still collapsed into `failed_stop_contract`. `turn_completed_missing_used_task_complete_fallback` remains observed on `0.114.0`, so the legacy `task_complete` fallback stays live. Assisted preview remains supplemental proof only: the last successful committed `assisted_preview.*` capture still proves the bounded assisted surface on the current H2 taxonomy, but the fresh six-issue rerun produced no new bounded artifact. Support-only user-flow comparisons on the same `0.114.0` window now strengthen the experimental classification further: raw/native/assisted tie on trivial bugfixes, native/assisted only modestly beat raw on lighter evidence formatting, and raw/native/assisted all fail an under-specified canonical `STOP_FIELDS_JSON` task on the installed runtime path. Detailed issue closure lives in [OPENAI_0_114_SIX_ISSUE_MATRIX.md](OPENAI_0_114_SIX_ISSUE_MATRIX.md) and [OPENAI_0_114_USER_FLOW_COMPARISON.md](OPENAI_0_114_USER_FLOW_COMPARISON.md). | [openai fixtures](../tests/fixtures/adapter_validation/openai/) | 2026-03-14 |
| Gemini | Pass | Pass | Pass | Pass | Pass | Pass | Shipped with watchlist | Current validated Gemini evidence remains pinned to local `gemini-cli 0.32.0`: the shipped Gemini adapter preserves truthful pass and truthful failure through real Gemini CLI runs after the installed Gemini stop guidance was tightened to require one-line final `STOP_FIELDS_JSON` with evidence-bearing challenge coverage objects. Remaining watchlist: malformed-stop retry sessions can still leave the Gemini CLI resident until operator termination after Cortex closes the session truthfully. Latest upstream stable is `0.33.1`; the latest docs review did not reveal a new Gemini hook family Cortex needs to adopt, but a 2026-03-14 `0.33.1` rerun attempt hit repeated `MODEL_CAPACITY_EXHAUSTED` `429` failures on `gemini-2.5-flash` before a shared-harness lane could complete, so the validated packet remains `0.32.0`. See [GEMINI_0_33_REVALIDATION_NOTE.md](GEMINI_0_33_REVALIDATION_NOTE.md). | [gemini fixtures](../tests/fixtures/adapter_validation/gemini/) | 2026-03-06 |
