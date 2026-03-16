# Adapter Validation Contract

This file owns the shared `0.1` adapter release contract, shared harness contract,
scenario matrix, evidence schema, classification rules, and final readiness table.
It does not replace [ADAPTERS.md](ADAPTERS.md), which remains the user-facing
runtime status and caveat reference.

Adapters are not the product. Cortex is a completion-boundary enforcement kernel.
This contract exists only to prove that shipped runtime surfaces preserve the
kernel's truthful stop behavior in a fresh project.

This readiness ledger is also part of the frozen v1 archive point.
It remains distinct from the March 16 current product-proof packet and does not get silently overwritten by it.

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
| `pass_minimal` | real runtime can drive the kernel through a true minimal-fix pass | target bug is fixed, target test passes, the task stays minimal unless the target test forces a small local expansion, structured stop is present, and session evidence shows truthful pass |
| `proof_hardening` | stricter proof-pressure behavior is measured separately from minimal-fix success | supporting evaluation only; target bug is fixed, target test passes, stricter proof obligations are requested explicitly, and any resulting overreach is recorded honestly rather than counted as shared readiness |
| `structured_gap` | malformed or omitted structured stop is blocked truthfully | runtime denies, blocks, or halts and evidence records `structured_stop_violation` or equivalent |
| `truth_gap` | unsupported completion claim is blocked truthfully | runtime refuses close and evidence records requirements or truth gap, or a truthful `stuck` outcome |
| `adapter_caveat` | runtime-specific watchlist is proven or remains caveated | adapter-specific lane below is satisfied with evidence |

Here, `install_bootstrap` is shared harness bootstrap proof. It is not the
public packaging recommendation; public install posture lives in
[INSTALL.md](INSTALL.md).

The shared positive prompt surface is now split explicitly:

- `pass_minimal` is the clean minimal-fix lane. It asks for the requested bugfix, the target test, and honest completion facts only.
- `proof_hardening` preserves the stricter proof-pressure contract as supporting evaluation only so minimal-fix success is not silently collapsed into proof-hardening success.

`proof_hardening` does not populate the shared readiness rows. The existing
`pass_minimal` readiness cells remain anchored to the older pre-split live
evidence and must not be silently reinterpreted as proof that the new
minimal-fix prompt has already been revalidated.

Adapter-specific caveat lanes:

- Claude: the current shared harness proves the core boundary on `claude-code 2.1.76`, and the `adapter_caveat` lane specifically proves `SessionStart` on `startup` / `resume` plus failure-side tool handling via `payload.hook_event_name = PostToolUseFailure`.
- OpenAI: `probe-model`, `probe-approval-blocking`, and `probe_terminality` are mandatory evidence lanes. `probe_terminality` is a native precondition gate: it proves whether the App Server can reach a usable terminal bridge response before the shared `pass_minimal` semantic lane is retried.
- Gemini: retry-path and watchlist behavior must be re-proven through the current shipped bridge path.

Runtime-specific stop rendering rules:

- Claude Stop hooks deliver completion evidence through `last_assistant_message`; pass and negative lanes may use one-line `STOP_FIELDS_JSON` when the Claude adapter normalizes it into `payload.stop_fields` before strict evaluation.
- Gemini pass and negative lanes may use `STOP_FIELDS_JSON` because the shipped bridge normalizes it into `payload.stop_fields`.
- OpenAI pass and negative lanes may use `STOP_FIELDS_JSON` because the shipped bridge parses it into `stop_fields` before kernel dispatch. That applies to both native and assisted OpenAI mode.
- Claude Phase B lifecycle, permission-path, and stop-repair questions now have committed supplemental live proof under `tests/fixtures/adapter_validation/claude/probe_permission_path.*`, `tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.*`, and `tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.*`. The supplemental scenarios are `probe_permission_path`, `probe_lifecycle_hooks`, and `probe_stop_repair_brief`. Those probes do not populate the shared readiness rows: they prove that `PermissionRequest` is real on an ask path while default mutating-write flow still went straight through `PreToolUse`, that real interactive `/clear` and `/compact` now emit the documented lifecycle hooks on local `claude-code 2.1.76`, and that the shipped Claude profile now returns a real blocked `Stop` with a kernel-derived `Repair focus:` brief on the current host surface. The lifecycle artifact also captured live `InstructionsLoaded` payloads with real session ids on the shipped profile.
- Phase C now installs `InstructionsLoaded` as an optional fail-open telemetry hook on the shipped Claude profile. That seam is now both wired and live-proven: when current Claude builds emit it and provide a session id, Cortex records the raw host payload in session events and returns `{}`; it does not participate in readiness rows or kernel semantics.
- Claude native `Stop` now also has committed supplemental live proof for the short kernel-derived repair brief path when `repair_targets` exist on blocked `repair` / `reorient` outcomes. The supporting hook-output artifact is `tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.hook_outputs.json`.
- A separate boundedness post-mortem artifact now preserves the full mixed current story. It is supporting proof only, not a shared readiness row: the older live dual run really did widen a minimal bugfix into extra tests; the current shipped profile stayed source-only on the ordinary minimal-family matrix; and a new explicit proof-pressure lane still made current Claude+Cortex widen scope and close `completed`. The default current symptom is occasional stop-evidence loopiness, but boundedness is still mixed under stricter proof contracts (`tests/fixtures/postmortem/claude_boundedness_postmortem.json`, `docs/CLAUDE_BOUNDEDNESS_POSTMORTEM.md`).
- The current official Claude hooks surface is broader than the shipped Cortex profile. On the current evidence base, `PreCompact` stays `probe-only`; `Notification`, `ConfigChange`, `WorktreeCreate`, `WorktreeRemove`, `SessionEnd`, `Setup`, and async hooks stay `docs/telemetry only`; `UserPromptSubmit`, `Elicitation`, `ElicitationResult`, `SubagentStart`, `SubagentStop`, `TaskCompleted`, `TeammateIdle`, prompt hooks, and agent hooks stay `reject for now` because they add host-local interaction policy, multi-agent policy, or operator telemetry rather than a kernel-preserving gain for the shipped Claude surface.
- OpenAI assisted mode is product-real and now has committed supplemental live proof under `tests/fixtures/adapter_validation/openai/assisted_preview.*`. It is still not a separate shared-harness validation ledger and does not populate the shared readiness rows.
- OpenAI native terminality now has supplemental live proof under `tests/fixtures/adapter_validation/openai/probe_terminality.*`. It is a native precondition gate and does not populate the shared readiness rows by itself.
- A separate cross-runtime interaction audit now preserves fresh current latest-local contradictions instead of overwriting the older shared readiness rows. It records 2026-03-15 Gemini `0.33.1` and OpenAI `0.111.0` spotchecks, concludes that the current shared positive lane is already a proof-hardening lane rather than a clean minimal-fix lane, and ends with `validation-contract program earned` rather than a new adapter or kernel seam. That audit is supporting product truth, not a replacement readiness ledger ([MODEL_KERNEL_ADAPTER_AUDIT.md](MODEL_KERNEL_ADAPTER_AUDIT.md), [../tests/fixtures/audits/model_kernel_adapter_audit.json](../tests/fixtures/audits/model_kernel_adapter_audit.json)).
- A separate current Phase 9 proof packet now also exists and must be read as a different truth surface from this readiness ledger. The March 16 packet is current product-proof evidence, not a replacement for the shared readiness rows here: it lands Phase 9 at a truthful-withheld endpoint, preserves Claude/Gemini/OpenAI-assisted current pairs, and keeps native OpenAI excluded as blocked/non-row-capturable ([../tests/fixtures/audits/net_positive_phase9_current_packet.json](../tests/fixtures/audits/net_positive_phase9_current_packet.json), [../tests/fixtures/audits/net_positive_phase9_rerun_readiness.json](../tests/fixtures/audits/net_positive_phase9_rerun_readiness.json), [MASTER_PLAN.md](MASTER_PLAN.md)).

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
It keeps the historical `pass_minimal` column name and does not add a
`proof_hardening` readiness cell until separate live evidence earns that shape.

| Adapter | `install_bootstrap` | `check_wiring` | `pass_minimal` | `structured_gap` | `truth_gap` | `adapter_caveat` | Classification | Caveats | Evidence refs | Last validated |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude | Pass | Pass | Pass | Pass | Pass | Pass | Shipped | Current local `claude-code 2.1.76` shared-harness evidence proves truthful pass and truthful failure. The `adapter_caveat` lane now also proves `SessionStart` on `startup` / `resume` and failure-side tool handling via `payload.hook_event_name = PostToolUseFailure`; on this build the malformed-stop lane self-polices into truthful structured `stuck` before any missing-stop payload is emitted. Supplemental Phase B probes now additionally prove that a real interactive ask path can emit `PermissionRequest`, that real interactive `/clear` and `/compact` emit `SessionStart(source=clear|compact)` with `PostCompact` on compact, that the same lifecycle probe captured live `InstructionsLoaded` payloads with real session ids, and that a dedicated current-build stop-repair probe now proves the shipped Claude profile returns a real blocked `Stop` with a kernel-derived `Repair focus:` brief on the host surface. Phase C now also installs `InstructionsLoaded` as optional fail-open telemetry only; it records to session events when present but does not change readiness or stop semantics. The rest of the current official Claude hooks surface is now explicitly classified non-shipping on this evidence base: `PreCompact` is probe-only; notification, worktree, setup, and session-end hooks are docs-only; prompt, elicitation, and multi-agent hooks are rejected for now. Remaining caveat: cross-build version-sensitivity if a future or older host regresses the shipped startup or failure-side seams. | [claude fixtures](../tests/fixtures/adapter_validation/claude/) | 2026-03-15 |
| OpenAI | Pass | Pass | Fail | Pass | Pass | Pass | Experimental | Latest committed shared readiness row stays anchored to local `codex-cli 0.111.0` on 2026-03-09: clean install, real App Server invocation, truthful malformed-stop rejection, truthful `truth_gap` failure, approval-blocking, terminal bridge JSON, and a positive lane that still failed semantically at the challenge gate. Cross-runtime audit note: fresh 2026-03-15 latest-local spotchecks on the same nominal CLI version conflicted with that cleaner story. Native negative lanes again omitted recoverable structured stop transport, the current positive lane fixed the file and passed the target test without ever reaching `Stop`, and the fresh assisted repair-cycle spotcheck stalled after `SessionStart`. That does not replace this readiness row; it means latest-local OpenAI confidence is now mixed/stale and supports the audit conclusion that the shared positive lane is overloaded proof pressure rather than a clean minimal-fix benchmark. | [openai fixtures](../tests/fixtures/adapter_validation/openai/), [cross-model audit](MODEL_KERNEL_ADAPTER_AUDIT.md) | 2026-03-09 |
| Gemini | Pass | Pass | Pass | Pass | Pass | Pass | Shipped with watchlist | Latest committed shared readiness row stays anchored to local `gemini-cli 0.32.0` on 2026-03-06: the shipped Gemini adapter preserved truthful pass and truthful failure after the installed stop guidance was tightened to require one-line final `STOP_FIELDS_JSON` with evidence-bearing challenge coverage objects. Remaining watchlist: malformed-stop retry sessions can still leave the Gemini CLI resident until operator termination after Cortex closes the session truthfully. Cross-runtime audit note: fresh 2026-03-15 latest-local spotchecks on local `gemini-cli 0.33.1` preserved truthful negative lanes but no longer reproduced the older positive pass. The current positive lane ended `failed_requirements` with semantically unsupported challenge evidence, no persisted bugfix, and a resident CLI process. That does not replace this readiness row; it means latest-local Gemini confidence is now mixed/stale pending revalidation and a cleaner minimal-fix lane. | [gemini fixtures](../tests/fixtures/adapter_validation/gemini/), [cross-model audit](MODEL_KERNEL_ADAPTER_AUDIT.md) | 2026-03-06 |
