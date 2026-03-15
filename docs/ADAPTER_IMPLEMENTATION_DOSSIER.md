# Adapter Implementation Dossier

This dossier is the implementation map for the current shipped adapter layer.
It does not replace [ADAPTERS.md](ADAPTERS.md), [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md), or [CORTEX_REALIZATION_MODEL.md](CORTEX_REALIZATION_MODEL.md), which remain the active status and realization authority surfaces.

## Evidence Window

- Claude: local `claude-code 2.1.76`, current shipped profile `claude`, current live proof under [../tests/fixtures/adapter_validation/claude/](../tests/fixtures/adapter_validation/claude/)
- OpenAI: local `codex-cli 0.111.0`, current shipped profiles `openai` and `openai-assisted`, current live proof under [../tests/fixtures/adapter_validation/openai/](../tests/fixtures/adapter_validation/openai/)

## Shared Adapter Boundary

Shared rule:

- The kernel owns completion meaning, stop stages, challenge coverage, requirement audit, truth claims, and final acceptance.
- Runtime adapters normalize host payloads into canonical kernel inputs.
- Runtime hook or bridge layers render kernel-owned meaning natively on each host surface.
- No shipped adapter should invent planner doctrine, extra approval policy, or a second completion contract.

Current implementation inventory:

- Shared event normalization: [../cortex/adapters.py](../cortex/adapters.py)
- Claude native hook formatting: [../cortex/hooks/_shared.py](../cortex/hooks/_shared.py)
- Claude hook entrypoints: [../cortex/hooks/session_start.py](../cortex/hooks/session_start.py), [../cortex/hooks/pre_tool_use.py](../cortex/hooks/pre_tool_use.py), [../cortex/hooks/post_tool_use.py](../cortex/hooks/post_tool_use.py), [../cortex/hooks/post_tool_use_failure.py](../cortex/hooks/post_tool_use_failure.py), [../cortex/hooks/stop.py](../cortex/hooks/stop.py), [../cortex/hooks/instructions_loaded.py](../cortex/hooks/instructions_loaded.py)
- Runtime install and profile validation: [../cortex_ops_cli/_runtime_profiles.py](../cortex_ops_cli/_runtime_profiles.py)
- Packaged runtime-doc and settings templates: [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)
- OpenAI App Server bridge: [../cortex_ops_cli/openai_app_server_bridge.py](../cortex_ops_cli/openai_app_server_bridge.py)

## Claude Adapter

### Code Present

Installed Claude profile files:

- [../claude/settings.json](../claude/settings.json)
- [../claude/CLAUDE.md](../claude/CLAUDE.md)

Required shipped Claude hooks:

- `SessionStart`
- `PreToolUse`
- `PostToolUse`
- `PostToolUseFailure`
- `Stop`

Optional shipped Claude hook:

- `InstructionsLoaded` telemetry only

Implementation-bearing code:

- [../cortex/adapters.py](../cortex/adapters.py)
- [../cortex/hooks/_shared.py](../cortex/hooks/_shared.py)
- [../cortex_ops_cli/_runtime_profiles.py](../cortex_ops_cli/_runtime_profiles.py)
- [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)

### Current Implementation Map

Current Claude normalization and rendering behavior:

- `SessionStart` is normalized with `runtime_mode = "native_preview"` and `stop_trailer_marker = "STOP_FIELDS_JSON"` so the native startup preview flows through the shipped hook surface.
- `PostToolUseFailure` is normalized into the canonical `post_tool_use` path with failure status preserved, rather than creating Claude-only retry logic.
- Claude file-edit payloads normalize `tool_input.file_path` into canonical `target_files` and `planned_files`.
- `last_assistant_message` and one-line `STOP_FIELDS_JSON` are normalized into canonical `stop_fields` before strict stop evaluation.
- Native Claude output branches exist for `SessionStart`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, and `Stop`.
- `SessionStart` now sends only the short kernel-owned `completion_preview`, not the older heavier startup context that pushed Claude toward generic completion ritual.
- Blocked repairable Claude `Stop` can carry a short kernel-derived `Repair focus:` brief through `systemMessage`, but the decision remains a kernel-owned block.
- `InstructionsLoaded` is fail-open telemetry only: when the host emits it with a session id, Cortex records the raw payload in session events and returns `{}`.

### Current Reality

What the current repo truth supports:

- Claude is the strongest current truthful stop boundary and remains `Shipped` in [ADAPTERS.md](ADAPTERS.md) and [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md).
- The shipped Claude profile now fully includes the earned Phase A and Phase C seams: `SessionStart`, `PostToolUseFailure`, Claude file-target normalization, blocked-stop repair brief rendering, and telemetry-only `InstructionsLoaded`.
- The current official Claude hooks surface is broader than the shipped profile, but the non-shipped seams are intentionally classified in [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md) as `probe-only`, `docs/telemetry only`, or `reject for now`. That includes `PermissionRequest`, `PreCompact`, `PostCompact`, prompt hooks, agent hooks, elicitation hooks, and multi-agent hooks.
- The current surviving Claude boundedness issue is no longer primarily a missing adapter seam. The historical failure was adapter pressure, but the current remaining problem is that proof-pressure tasks can still let Claude+Cortex widen scope and close `completed` because the kernel or validation contract does not yet encode minimal task boundedness strongly enough. See [CLAUDE_BOUNDEDNESS_POSTMORTEM.md](CLAUDE_BOUNDEDNESS_POSTMORTEM.md).
- There is no current repo-evidenced case that a new Claude-specific bounded-correction wrapper is the right next adapter move.

### Non-Goals That Stay Correct

- Do not ship `PermissionRequest` as a second approval layer by default.
- Do not add Claude prompt-hook or agent-hook policy.
- Do not add a Claude-specific retry loop above kernel `Stop`.
- Do not claim Claude boundedness is solved; current repo truth is mixed under proof pressure, not clean.

## OpenAI Adapter

### Code Present

Installed OpenAI profile files:

- [../openai/OPENAI.md](../openai/OPENAI.md)
- `.codex/cortex_openai_bridge.json` as generated from [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)

Shipped OpenAI profiles:

- `openai` native
- `openai-assisted`

Implementation-bearing code:

- [../cortex/adapters.py](../cortex/adapters.py)
- [../cortex_ops_cli/openai_app_server_bridge.py](../cortex_ops_cli/openai_app_server_bridge.py)
- [../cortex_ops_cli/_runtime_profiles.py](../cortex_ops_cli/_runtime_profiles.py)
- [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)

### Current Implementation Map

Current OpenAI normalization and bridge behavior:

- OpenAI App Server approval requests normalize into `pre_tool_use`, command completion into `post_tool_use`, and `turn/completed` into `stop`.
- `final_text` is copied into canonical `last_assistant_message` when present.
- Native mode is honest and post-hoc: one App Server turn, then kernel stop evaluation.
- Assisted mode is explicit and bounded: kernel `session_start` runs up front, one short kernel-owned completion preview plus one short kernel-owned evidence expectation are surfaced before the longer session context, and one corrective turn may run only when the first stop returns kernel-owned `stop_stage = repair` or `reorient`.
- Assisted mode can carry explicit requirement ids through `.codex/cortex_openai_bridge.json` or repeated CLI `--required-requirement-id` arguments; it does not infer ids from prompt prose.
- OpenAI bridge stop summaries preserve kernel-owned fields such as `stop_stage`, `objective_gap_state`, `repair_targets`, `stuck_declaration`, and `enforcement_pass`.

### Current Reality

What the current repo truth supports:

- OpenAI native and assisted both remain `Experimental` in [ADAPTERS.md](ADAPTERS.md) and [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md).
- Native OpenAI no longer has a terminality blocker on the current evidence window. The repo now has separate live terminality proof.
- The main remaining native blocker is semantic strict close, not missing bridge plumbing. On the latest stable surface, the shared positive lane still fails because `challenge_coverage` shape and evidence content are not yet good enough for strict completion acceptance.
- Assisted mode is product-real and bounded, but it is still a supplemental runtime path rather than a replacement for the native validation ledger.
- The strongest current OpenAI improvement opportunity is still semantic strict-close help around the challenge gate, not more adapter availability probing.

### Non-Goals That Stay Correct

- Do not blur native and assisted into one status story.
- Do not overclaim assisted proof as launch-proof readiness.
- Do not redesign the kernel around OpenAI approval UX details.
- Do not treat a terminality pass as the same thing as a semantic strict-close pass.

## End-Product Reality

This dossier is not just about code presence. It records the current end-product truth the adapter layer actually supports.

Current product reality:

- The adapter evidence proves that Claude and OpenAI surfaces can preserve kernel-owned completion-boundary semantics to the degree recorded in [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md) and [CORTEX_REALIZATION_MODEL.md](CORTEX_REALIZATION_MODEL.md).
- The adapter evidence does not yet prove that Cortex as a product beats the raw model on artifact quality.
- The strongest committed negative example remains the Claude boundedness anchor case: raw Claude produced the better minimal patch, while Claude+Cortex produced the better proof and worse boundedness under proof pressure. That is a product-quality issue, not a missing `SessionStart` or `PostToolUseFailure` code path.
- The main remaining product issue is therefore below the current Claude adapter: proof pressure and kernel or validation-contract acceptance can still permit truthful but over-broad completion on some tasks.

## Current Sweep Verdict

After checking the current code, runtime docs, validation ledger, realization ledger, and boundedness post-mortem:

- The shipped Claude adapter code required by the current roadmap is present.
- The shipped OpenAI native and assisted bridge code required by the current roadmap is present.
- The missing artifact was the implementation dossier itself, not an unlanded Claude or OpenAI code seam.
- Future adapter work should reopen only when a current repo-evidenced, kernel-preserving gain appears.
