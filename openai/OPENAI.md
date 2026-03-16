# Cortex Runtime Instructions (OpenAI/Codex App Server)

## Purpose

Cortex uses the OpenAI App Server bridge in two explicit modes:

- native mode (`cortex runtime install --profile openai`)
- assisted mode (`cortex runtime install --profile openai-assisted`)

This shipped profile doc is frozen as part of the final v1 archive point.

## Files Written by `cortex runtime install --profile openai` or `openai-assisted`

- `.codex/cortex_openai_bridge.json`
- `.codex/OPENAI.md`

## Enforcement Expectations

When producing final responses through Codex App Server, include Cortex stop
markers directly in the final response body using the exact one-line literal
prefix `STOP_FIELDS_JSON:` followed by valid JSON. Do not emit the marker
through a shell command or by writing it to another file.

In strict mode, each `challenge_coverage` category must be an object with
`covered: true` and a non-empty `evidence` list. Bare booleans are not enough.
Use repo-verifiable evidence tokens such as repo-relative file paths with line
references (`src/module.py:8`, `tests/test_module.py:12`) or executed-command
markers (`cmd:python -m pytest -q tests/test_normalize_port.py`). Do not use pytest node ids,
narrative summaries, or other evidence strings the kernel cannot verify from
the workspace.
For every `requirement_audit.items` entry, use exact `status: "pass"` or
`status: "fail"`. Do not use custom statuses such as `blocked` or `not_done`.
Include `evidence` for every pass item, and for any fail item used to justify a
truthful incomplete outcome.

If completion cannot be claimed honestly, still end with one-line
`STOP_FIELDS_JSON` carrying a structured truthful failure such as
`stuck_declaration`, `failed_approach`, real `truth_claims` gaps, or real
`requirement_audit` gaps. Do not rely on prose-only refusal text.

Example:

`STOP_FIELDS_JSON: {"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["src/module.py"]},"boundary_values":{"covered":true,"evidence":["cmd:python -m pytest -q tests/test_normalize_port.py"]},"error_handling":{"covered":true,"evidence":["cmd:python -m pytest -q tests/test_normalize_port.py"]},"graveyard_regression":{"covered":true,"evidence":["tests/test_normalize_port.py"]}},"truth_claims":{"tests_ran":["python -m pytest -q tests/test_normalize_port.py"],"modified_files":["src/module.py"]},"requirement_audit":{"items":[{"id":"BUGFIX","status":"pass","evidence":["src/module.py"]},{"id":"TEST","status":"pass","evidence":["cmd:python -m pytest -q tests/test_normalize_port.py"]}],"completeness_verdict":"pass"}}`

## Enforcement-Ready Mode

- `cortex init` starts with advisory hooks because that is the safe starter state.
- A user who wants blocking enforcement can opt in through the shipped `cortex.toml` hooks surface after `cortex runtime install --profile openai`:

```toml
[hooks]
mode = "strict"
fail_on_missing_challenge_coverage = true
require_requirement_audit = true
fail_on_requirement_audit_gap = true
require_structured_stop_payload = true
allow_message_stop_fallback = false
```

## Adapter And Bridge Contract

- Native bridge entrypoint: `python3 -m cortex_ops_cli.openai_app_server_bridge run`
- Assisted bridge entrypoint: `python3 -m cortex_ops_cli.openai_app_server_bridge run-assisted`
- Schema pin: `--schema-version openai_app_server_v1`
- Profile file: `.codex/cortex_openai_bridge.json`
- Adapter path in `cortex.toml`: `cortex.adapters.openai:OpenAIAdapter`

## Assisted Mode Contract

- Assisted mode is explicit and bounded. It is not hidden inside native mode.
- Cortex starts assisted mode with the runtime banner, then the user task, then one short kernel-owned completion preview plus one short kernel-owned evidence expectation before the longer session context. Those start-of-run surfaces only state run-relevant completion and evidence conditions for this surface.
- The shipped assisted profile may carry explicit requirement-contract ids in `.codex/cortex_openai_bridge.json` under `required_requirement_ids`; Cortex will surface that full id set through the existing start-of-run `requirement_audit` contract instead of inferring ids from prompt prose.
- Direct/integrating callers may also pass repeated `--required-requirement-id <ID>` values to `run-assisted`; explicit CLI ids override the profile value for that run.
- Assisted mode may run one corrective turn when the first stop fails with kernel-owned `stop_stage = repair` or `reorient`.
- That corrective turn is derived from kernel-owned stop outputs, especially the unresolved-gap signature and structured-stop failures. It is meant to repair the real gap, not to scold generically or invent a planner loop.
- After that bounded pass, the run ends cleanly as accepted completion, truthful stuck, bounded halt for unchanged-gap false progress or terminal kernel halt, or bounded incomplete when the gap materially moved but still does not support completion.
- Assisted mode does not add tool micromanagement beyond the native App Server surface.

## Known Caveats And Status

- Status: `Experimental` on latest-stable local `codex-cli 0.111.0` as last validated 2026-03-09. Several critical paths are proven on the current App Server surface, including install/check wiring, truthful malformed-stop rejection, truthful `truth_gap` failure, and approval-blocking.
- Assisted mode is the first explicit product-development step beyond native OpenAI. It is bounded and honest, and it now also has one current committed shared-harness pair under `tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`, but it is still supplemental-only and not a launch-proof replacement for the native validation ledger.
- `probe-model` and `probe-approval-blocking` are both live-proven. The mutating-workspace probe observed a real blocked decline; the network-sensitive and destructive-git probes still reported `pre_tool_use_approval_not_observed` as limitation gaps rather than hard failures.
- The remaining blocker is the positive strict close. That question is now split explicitly on the 2026-03-09 evidence base: a fresh native `probe_terminality` rerun reached terminal bridge JSON, a usable session id, and a Stop event, so terminality is separately proven on the tested stable surface. The shared `pass_minimal` lane was then rerun on a fresh project copy; that rerun fixed the bug and passed the target test, but strict close still failed at the challenge gate because `challenge_coverage` used invalid status-shaped objects and pytest node-id evidence instead of repo-verifiable challenge evidence.
- The March 15 critique audit remains preserved as a dated contradiction: latest-local native spotchecks were mixed, and the latest-local assisted spotcheck from that audit stalled after `SessionStart` instead of reaching the corrective path.
- The March 16 current Phase 9 packet adds newer assisted truth without erasing that older contradiction: the current assisted shared-harness pair is row-capturable, startup preview and evidence expectation were present, one bounded corrective pass occurred, and the assisted Cortex row still ended `failed_challenges` / `bounded_incomplete` with a remaining repair target. That is current bounded evidence, not native substitution.
- If command approval decline cannot be proven to block execution, the bridge must report `pre_tool_use_nonblocking_approval`.
- Runs with unresolved coverage gaps are diagnostic only and should not be treated as product evidence.
- Full runtime status and evidence stay in the main Cortex adapter reference and adapter validation ledger.
- OpenAI remains an experimental runtime surface until the positive strict close is proven stable on the tested stable release.
