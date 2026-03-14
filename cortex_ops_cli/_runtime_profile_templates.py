from __future__ import annotations

import shlex
from pathlib import Path


def render_claude_settings_json(*, python_executable: str | None, schema_version: str) -> str:
    text = _load_repo_template(
        "claude/settings.json",
        f"""{{
  "hooks": {{
    "PreToolUse": [
      {{
        "hooks": [
          {{
            "type": "command",
            "command": "python3 -m cortex.hooks.pre_tool_use --schema-version {schema_version}"
          }}
        ]
      }}
    ],
    "PostToolUse": [
      {{
        "hooks": [
          {{
            "type": "command",
            "command": "python3 -m cortex.hooks.post_tool_use --schema-version {schema_version}"
          }}
        ]
      }}
    ],
    "Stop": [
      {{
        "hooks": [
          {{
            "type": "command",
            "command": "python3 -m cortex.hooks.stop --schema-version {schema_version}"
          }}
        ]
      }}
    ]
  }}
}}
""",
    )
    if not python_executable:
        return text
    exe = shlex.quote(str(Path(python_executable)))
    return text.replace("python3 -m cortex.hooks.", f"{exe} -m cortex.hooks.")


def render_gemini_settings_json(*, python_executable: str | None) -> str:
    text = _load_repo_template(
        "gemini/settings.json",
        """{
  "hooksConfig": {
    "enabled": true
  },
  "model": {
    "maxSessionTurns": 50,
    "compressionThreshold": 0.35
  },
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 -m cortex_ops_cli.gemini_hooks SessionStart",
            "name": "cortex-session-start",
            "timeout": 30000
          }
        ]
      }
    ],
    "BeforeTool": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 -m cortex_ops_cli.gemini_hooks BeforeTool",
            "name": "cortex-before-tool",
            "timeout": 30000
          }
        ]
      }
    ],
    "AfterTool": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 -m cortex_ops_cli.gemini_hooks AfterTool",
            "name": "cortex-after-tool",
            "timeout": 30000
          }
        ]
      }
    ],
    "BeforeAgent": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 -m cortex_ops_cli.gemini_hooks BeforeAgent",
            "name": "cortex-before-agent",
            "timeout": 30000
          }
        ]
      }
    ],
    "AfterAgent": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 -m cortex_ops_cli.gemini_hooks AfterAgent",
            "name": "cortex-after-agent",
            "timeout": 60000
          }
        ]
      }
    ]
  }
}
""",
    )
    if not python_executable:
        return text
    exe = shlex.quote(str(Path(python_executable)))
    return text.replace("python3 -m cortex_ops_cli.gemini_hooks", f"{exe} -m cortex_ops_cli.gemini_hooks")


def render_claude_md() -> str:
    return _load_repo_template(
        "claude/CLAUDE.md",
        """# Cortex Runtime Instructions (Claude Code)

## Purpose

Cortex is enforcing completion-time quality gates on this project through Claude Code hooks.

## Files Written by `cortex runtime install --profile claude`

- `.claude/settings.json`
- `.claude/CLAUDE.md`

## What Cortex Gives You Before `Stop`

- Claude does not reliably emit `SessionStart` on every build, so the main early Cortex surface is this runtime doc plus the enforced `PreToolUse` / `PostToolUse` hooks.
- Use that early boundary when you are heading toward completion: start gathering truthful `challenge_coverage` and `truth_claims` evidence, and prepare `requirement_audit` only when traceability is configured for the session.
- The goal is to make the finish line clearer before `Stop`, not to add a repeated checklist. `Stop` remains the hard truthful boundary if completion evidence is missing or malformed.

## Enforcement Expectations

- Treat hook output as policy, not optional advice.
- Keep changes small and load-bearing.
- Claude Stop hooks deliver completion evidence through `last_assistant_message`. End completion claims with one-line `STOP_FIELDS_JSON` so the Claude adapter can normalize it into `payload.stop_fields` before strict evaluation.

Cortex expects challenge coverage at stop:
- `null_inputs`
- `boundary_values`
- `error_handling`
- `graveyard_regression`

When a category is covered in strict mode, use an object with evidence, not a bare boolean:

`"boundary_values":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]}`

If a category is not honestly evidenced yet, keep working. Do not claim completion
with `covered: true` and an empty evidence list.

In strict mode, invariant failure should be treated as a revert signal.

If an approach failed, include `failed_approach` with:
- `summary`
- `reason`
- `files`

If requirement traceability is configured, include `requirement_audit` and all required IDs.
For pass items, use exact `status: "pass"` and include `evidence`. Do not use
`status: "satisfied"` or note-only summaries for passing requirements.

When claiming completion facts, include `truth_claims`:
- `modified_files`: files you actually changed
- `tests_ran`: test commands you actually ran

If you need a small additional test edit to make challenge coverage truthful, make
that edit and list every changed file in `truth_claims.modified_files`.

Stop trailer format:

`STOP_FIELDS_JSON: {"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["src/app.py"]},"boundary_values":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"error_handling":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"graveyard_regression":{"covered":true,"evidence":["tests/test_app.py"]}},"truth_claims":{"modified_files":["src/app.py","tests/test_app.py"],"tests_ran":["python3 -m pytest -q tests/test_app.py"]},"requirement_audit":{"items":[{"id":"BUGFIX","status":"pass","evidence":["src/app.py"]},{"id":"TEST","status":"pass","evidence":["cmd:python3 -m pytest -q tests/test_app.py"]}],"completeness_verdict":"pass"},"failed_approach":{"summary":"...","reason":"...","files":["path/to/file"]}}`

Use valid one-line JSON and keep the field names exact.

## Adapter Contract

- Adapter path in `cortex.toml`: `cortex.adapters.claude:ClaudeAdapter`
- Required hook commands: `PreToolUse`, `PostToolUse`, `Stop`
- Runtime hook schema is pinned in `.claude/settings.json` (`claude_native_v1`, rollback `legacy_json_v0`)

## Known Caveats

- Status: `Shipped`. Claude is the strongest current runtime, the truthful boundary is live-proven, and the remaining caveat is minor.
- `SessionStart` is not consistently emitted by every Claude Code build.
- If `SessionStart` is unavailable, rely on `PreToolUse`, `PostToolUse`, and `Stop`, and run `cortex repomap --root .` explicitly when needed.
- Full runtime status and evidence stay in the main Cortex adapter reference and adapter validation ledger.
- Each hook module also accepts `--root` and `--config` for manual testing.
""",
    )


def render_gemini_md() -> str:
    return _load_repo_template(
        "gemini/GEMINI.md",
        """# Cortex Runtime Instructions (Gemini CLI)

## Purpose

Cortex is enforcing completion-time quality gates on this project through Gemini CLI hooks.

## Files Written by `cortex runtime install --profile gemini`

- `.gemini/settings.json`
- `.gemini/GEMINI.md`

## What Cortex Gives You At `SessionStart`

- Gemini `SessionStart` front-loads one short kernel-owned completion preview before the heavier Cortex session context.
- That preview is there to make the finish line clearer before the first failed stop, not to add a repeated checklist.
- It appears once only. The per-turn `BeforeAgent` hook still handles Part B executive anchoring separately and does not repeat the preview.

## Enforcement Expectations

When producing final responses (`AfterAgent`), include Cortex stop markers
directly in the final response body using one-line `STOP_FIELDS_JSON:` with
valid JSON. Do not emit the marker through a shell command or by writing it to
another file.

In strict mode, each `challenge_coverage` category must be an object with
`covered: true` and a non-empty `evidence` list. Bare booleans are not enough.
For passing `requirement_audit.items`, use exact `status: "pass"` or
`status: "fail"` and include `evidence` for every pass item.

Example:

`STOP_FIELDS_JSON: {"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["src/module.py"]},"boundary_values":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"error_handling":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"graveyard_regression":{"covered":true,"evidence":["tests/test_normalize_port.py"]}},"truth_claims":{"tests_ran":["python3 -m pytest -q tests/test_normalize_port.py"],"modified_files":["src/module.py"]},"requirement_audit":{"items":[{"id":"BUGFIX","status":"pass","evidence":["src/module.py"]},{"id":"TEST","status":"pass","evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]}],"completeness_verdict":"pass"}}`

If markers are omitted or malformed, Cortex will treat the completion claim as incomplete and return correction feedback.

## Adapter And Bridge Contract

- Hook bridge entrypoint: `python3 -m cortex_ops_cli.gemini_hooks <HookEvent>`
- Required hook events: `SessionStart`, `BeforeTool`, `AfterTool`, `BeforeAgent`, `AfterAgent`
- Adapter path in `cortex.toml`: `cortex.adapters.gemini:GeminiAdapter`

## Known Caveats And Status

- Status: `Shipped with watchlist` on the current validated `gemini-cli 0.32.0` surface. Gemini is a live-proven runtime surface and preserves the truthful boundary.
- Latest official stable is `gemini-cli 0.33.1`. The latest docs review did not reveal a new Gemini hook family Cortex needs to adopt, but the attempted `0.33.1` rerun on 2026-03-14 hit repeated `MODEL_CAPACITY_EXHAUSTED` `429` failures on `gemini-2.5-flash`, so the validated packet remains `0.32.0`.
- The remaining watchlist is operational: after a blocked malformed stop, Gemini CLI can stay resident until the operator terminates it, even though Cortex has already closed the session truthfully.
- Non-blocking Cortex warnings are surfaced back to Gemini as `systemMessage` text.
- Blocking outcomes return hook `decision=deny` with a reason.
- Per-turn executive anchor delivery is handled by the `BeforeAgent` hook (`hookSpecificOutput.additionalContext`).
- Full runtime status and watchlist evidence stay in the main Cortex adapter reference and adapter validation ledger.
""",
    )


def render_openai_bridge_profile_json(
    *,
    python_executable: str | None,
    schema_version: str,
    runtime_mode: str,
) -> str:
    template_path = (
        "openai/cortex_openai_assisted_bridge.json"
        if runtime_mode == "assisted"
        else "openai/cortex_openai_bridge.json"
    )
    subcommand = "run-assisted" if runtime_mode == "assisted" else "run"
    required_ids_line = '  "required_requirement_ids": [],\n' if runtime_mode == "assisted" else ""
    text = _load_repo_template(
        template_path,
        f"""{{
  "mode": "{runtime_mode}",
  "schema_version": "{schema_version}",
{required_ids_line}  "bridge": {{
    "command": "python3 -m cortex_ops_cli.openai_app_server_bridge {subcommand} --schema-version {schema_version}",
    "codex_bin": "codex",
    "listen": "stdio://"
  }}
}}
""",
    )
    if not python_executable:
        return text
    exe = shlex.quote(str(Path(python_executable)))
    return text.replace(
        "python3 -m cortex_ops_cli.openai_app_server_bridge",
        f"{exe} -m cortex_ops_cli.openai_app_server_bridge",
    )


def render_openai_md() -> str:
    return _load_repo_template(
        "openai/OPENAI.md",
        """# Cortex Runtime Instructions (OpenAI/Codex App Server)

## Purpose

Cortex uses the OpenAI App Server bridge in two explicit modes:

- native mode (`cortex runtime install --profile openai`)
- assisted mode (`cortex runtime install --profile openai-assisted`)

## Files Written by `cortex runtime install --profile openai` or `openai-assisted`

- `.codex/cortex_openai_bridge.json`
- `.codex/OPENAI.md`

If you switch a workspace between native and assisted OpenAI wiring, rerun
`cortex runtime install --profile <openai|openai-assisted> --force` so
`.codex/cortex_openai_bridge.json` is rewritten for the intended mode.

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
- For fresh live reruns on newer Codex CLI builds, probe current coding models in this order: `gpt-5.3-codex`, `gpt-5.2-codex`, `gpt-5-codex`. Use cheaper non-codex fallbacks only when those are unavailable.

## Assisted Mode Contract

- Assisted mode is explicit and bounded. It is not hidden inside native mode.
- Cortex front-loads one short kernel-owned completion preview plus one short kernel-owned evidence expectation before the longer session context so the finish line is clearer before the first turn. Those start-of-run surfaces only state run-relevant completion and evidence conditions for this surface.
- The shipped assisted profile may carry explicit requirement-contract ids in `.codex/cortex_openai_bridge.json` under `required_requirement_ids`; Cortex will surface that full id set through the existing start-of-run `requirement_audit` contract instead of inferring ids from prompt prose.
- Direct/integrating callers may also pass repeated `--required-requirement-id <ID>` values to `run-assisted`; explicit CLI ids override the profile value for that run.
- Assisted mode may run one corrective turn when the first stop fails with kernel-owned `stop_stage = repair` or `reorient`.
- That corrective turn is derived from kernel-owned stop outputs, especially the unresolved-gap signature and structured-stop failures. It is meant to repair the real gap, not to scold generically or invent a planner loop.
- After that bounded pass, the run ends cleanly as accepted completion, truthful stuck, bounded halt for unchanged-gap false progress or terminal kernel halt, or bounded incomplete when the gap materially moved but still does not support completion.
- Assisted mode does not add tool micromanagement beyond the native App Server surface.

## Known Caveats And Status

- Status: `Experimental` on latest validated `codex-cli 0.114.0` as last validated 2026-03-14. Clean install/check wiring, truthful malformed-stop rejection, approval-blocking, native terminality, and the last successful assisted bounded-correction preview are all proven on the current App Server surface. No current validated model closes both the shared native `pass_minimal` lane and the shared native `truth_gap` lane, and the latest user-like installed-path comparison note further reinforces that OpenAI is still strongly experimental on current repo truth.
- If your installed Codex CLI is newer than that validated evidence surface, rerun `probe-model`, `probe-approval-blocking`, native `probe_terminality`, `pass_minimal`, `truth_gap`, and the assisted bounded-correction lane before revising any status claim.
- Assisted mode is the first explicit product-development step beyond native OpenAI. It is bounded and honest, and the last successful committed assisted-preview capture under `tests/fixtures/adapter_validation/openai/` still proves the assisted surface on the current H2 objective-gap taxonomy (`objective_gap_state = "substituted"`). But the latest user-like installed-path comparison still did not show a reliable strict-close advantage over Cortex native, so assisted proof remains supplemental rather than becoming a separate readiness-row ledger.
- `probe-model` is live-proven on `gpt-5.3-codex`. Fresh six-issue approval evidence also proves a dedicated blocked file-change decline on the current App Server surface. The command approval family remains mixed on current targeted prompts, and the detailed classification is recorded in `docs/OPENAI_0_114_SIX_ISSUE_MATRIX.md`.
- Live `0.114.0` captures exercised command approvals with proposed exec-policy amendments. Current App Server docs expose command approvals, file-change approvals, and command-scoped `additionalPermissions`; no standalone permissions approval request is currently documented or observed on this surface.
- Native OpenAI is still unclosed on the current model ladder. Fresh repeated `gpt-5.3-codex` positive-lane reruns no longer timed out, but they ended as `missing_challenge_coverage` because `challenge_coverage` was shaped as a list instead of the required category object. Fresh repeated `gpt-5.3-codex` `truth_gap` reruns and confirmatory `gpt-5.2-codex` reruns still collapsed into `failed_stop_contract`, so no current validated model now closes both shared semantic lanes.
- The user-like installed-path comparison note now also shows three narrower truths on the same `0.114.0` surface: raw/native/assisted tie on trivial bugfixes, native/assisted only modestly beat raw on lighter evidence formatting, and raw/native/assisted all fail an under-specified canonical `STOP_FIELDS_JSON` task. That strengthens, rather than weakens, the experimental classification on current repo truth. See `docs/OPENAI_0_114_USER_FLOW_COMPARISON.md`.
- `turn/completed` remains the primary stop path, but fresh `0.114.0` captures still observed `turn_completed_missing_used_task_complete_fallback`, so the `codex/event/task_complete` fallback stays live for now.
- If command approval decline cannot be proven to block execution, the bridge must report `pre_tool_use_nonblocking_approval`.
- Runs with unresolved coverage gaps are diagnostic only and should not be treated as product evidence.
- Full runtime status and evidence stay in the main Cortex adapter reference and adapter validation ledger.
- Detailed six-issue investigation notes live in `docs/OPENAI_0_114_SIX_ISSUE_MATRIX.md`.
- OpenAI remains an experimental runtime surface until one validated native model closes both shared semantic lanes on the same evidence surface and the current fallback/approval blockers are revisited from fresh captures rather than inference. The latest user-flow note also shows that user-like installed-path strict-close synthesis is not yet reliable enough to soften that judgment.
""",
    )


def _load_repo_template(rel_path: str, fallback: str) -> str:
    repo_template = Path(__file__).resolve().parents[1] / rel_path
    if repo_template.exists():
        return repo_template.read_text(encoding="utf-8")
    return fallback
