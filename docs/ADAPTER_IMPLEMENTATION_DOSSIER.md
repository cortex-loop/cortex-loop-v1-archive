# Adapter Implementation Dossier

This dossier is the implementation map for the current shipped adapter layer.
It does not replace [ADAPTERS.md](ADAPTERS.md), [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md), or [CORTEX_REALIZATION_MODEL.md](CORTEX_REALIZATION_MODEL.md), which remain the active status and realization authority surfaces.

This repo copy is the active, current replacement for the older critique-support packet. It keeps the useful structure of that packet, but it does not inline full source snapshots or preserve stale branch-specific claims. Live code and active authority docs win if any wording here drifts.

## Quick Navigation

- Need the shortest current read: see Sections 3, 5, 9, and 10.
- Need exact Claude reality: see Section 6.
- Need exact OpenAI reality: see Section 8.
- Need the implementation inventory first: see Section 4.
- Need to know what is still the real product problem rather than an adapter myth: see Section 9.

## 0. Evidence Window

- Claude: local `claude-code 2.1.76`, shipped profile `claude`, current live proof under [../tests/fixtures/adapter_validation/claude/](../tests/fixtures/adapter_validation/claude/)
- Gemini: local `gemini-cli 0.32.0`, shipped profile `gemini`, current live proof under [../tests/fixtures/adapter_validation/gemini/](../tests/fixtures/adapter_validation/gemini/)
- OpenAI native and assisted: local `codex-cli 0.111.0`, shipped profiles `openai` and `openai-assisted`, current live proof under [../tests/fixtures/adapter_validation/openai/](../tests/fixtures/adapter_validation/openai/)

## 1. Scope

This dossier covers the current implementation boundary for:

- Anthropic Claude Code native
- Google Gemini CLI native
- OpenAI Codex App Server native
- OpenAI Codex App Server assisted

The adapter layer in scope includes:

- event normalization in [../cortex/adapters.py](../cortex/adapters.py)
- Claude hook bridge in [../cortex/hooks/](../cortex/hooks/)
- Gemini hook bridge in [../cortex_ops_cli/gemini_hooks.py](../cortex_ops_cli/gemini_hooks.py)
- OpenAI App Server bridge in [../cortex_ops_cli/openai_app_server_bridge.py](../cortex_ops_cli/openai_app_server_bridge.py)
- OpenAI App Server protocol client in [../cortex_ops_cli/_openai_bridge_protocol.py](../cortex_ops_cli/_openai_bridge_protocol.py)
- runtime profile installers and templates in [../cortex_ops_cli/_runtime_profiles.py](../cortex_ops_cli/_runtime_profiles.py) and [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)

It does not treat tests, raw fixture transcripts, or kernel internals as part of the adapter implementation boundary, even when those surfaces are necessary evidence.

## 2. Adapter Boundary In Product Terms

Shared rule:

- The kernel owns completion meaning, stop stages, challenge coverage, requirement audit, truth claims, and final acceptance.
- Runtime adapters normalize host payloads into canonical kernel inputs.
- Runtime hook or bridge layers render kernel-owned meaning natively on each host surface.
- No shipped adapter should invent planner doctrine, extra approval policy, or a second completion contract.

The practical ownership split is:

- kernel-owned:
  - stop policy
  - challenge / invariant / requirement / truth evaluation
  - objective-gap state
  - completion acceptance
- adapter-owned:
  - normalize vendor events into canonical kernel events
  - normalize vendor payloads into canonical payload fields
- bridge-owned:
  - map kernel outputs into host-native allow / deny / continue / stop forms
  - shape bounded startup or corrective support only where the host surface truly requires it
- host-owned:
  - what lifecycle events exist
  - what approval surfaces exist
  - whether startup hooks are available
  - whether the runtime can cleanly halt after a blocked stop

## 3. Runtime Roster And Current Repo Status

| Company / runtime | Current Cortex surface | Repo status | What Cortex really implements now | Primary live limit |
| --- | --- | --- | --- | --- |
| Anthropic Claude Code native | native hook bridge | `Shipped` | startup preview, pre-tool deny, post-tool handling, failure-side post-tool context, truthful stop, structured stop extraction from final message, telemetry-only `InstructionsLoaded` | boundedness is still mixed under proof pressure because the current product issue is below the adapter |
| Google Gemini CLI native | native hook bridge | `Shipped with watchlist` | startup preview, before-agent anchor, pre/post tool handling, structured stop parse, bounded repair focus, truthful halt/stuck | malformed-stop retry can still leave Gemini CLI resident after truthful closure |
| OpenAI Codex App Server native | App Server bridge | `Experimental` | approval mapping, command-complete mapping, turn-complete stop, post-hoc stop summary, terminality proof | semantic positive strict-close remains unresolved |
| OpenAI Codex App Server assisted | App Server bridge plus bounded assist layer | `Experimental` | startup preview, evidence expectation, explicit requirement ids when known, one bounded correction pass, four terminal states | still bridge-shaped and supplemental to the native validation ledger |

Current status authority:

- [ADAPTERS.md](ADAPTERS.md)
- [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md)
- [CORTEX_REALIZATION_MODEL.md](CORTEX_REALIZATION_MODEL.md)

## 4. Core Adapter Files And Their Jobs

### 4.1 Shared normalization boundary

- [../cortex/adapters.py](../cortex/adapters.py)

Defines:

- `NormalizedEvent`
- `GenericAdapter`
- `ClaudeAdapter`
- `GeminiAdapter`
- `OpenAIAdapter`

Current job:

- map vendor-shaped events into canonical kernel events such as `session_start`, `pre_tool_use`, `post_tool_use`, and `stop`
- normalize vendor payloads into canonical fields like `stop_fields`, `last_assistant_message`, `target_files`, and `planned_files`

### 4.2 Claude-native hook bridge

- [../cortex/hooks/_shared.py](../cortex/hooks/_shared.py)
- [../cortex/hooks/session_start.py](../cortex/hooks/session_start.py)
- [../cortex/hooks/pre_tool_use.py](../cortex/hooks/pre_tool_use.py)
- [../cortex/hooks/post_tool_use.py](../cortex/hooks/post_tool_use.py)
- [../cortex/hooks/post_tool_use_failure.py](../cortex/hooks/post_tool_use_failure.py)
- [../cortex/hooks/stop.py](../cortex/hooks/stop.py)
- [../cortex/hooks/instructions_loaded.py](../cortex/hooks/instructions_loaded.py)

Current job:

- map kernel results into Claude-native hook shapes such as `permissionDecision`, `decision`, `continue`, `hookSpecificOutput.additionalContext`, and `systemMessage`

### 4.3 Gemini-native hook bridge

- [../cortex_ops_cli/gemini_hooks.py](../cortex_ops_cli/gemini_hooks.py)

Current job:

- map Gemini lifecycle hooks into kernel calls
- render startup preview, before-agent anchor, stop-time repair focus, and truthful halt or stuck behavior on the native Gemini surface

### 4.4 OpenAI App Server bridge

- [../cortex_ops_cli/openai_app_server_bridge.py](../cortex_ops_cli/openai_app_server_bridge.py)

Current job:

- reconstruct a Cortex event lifecycle from App Server events
- support both native and assisted OpenAI realization paths

### 4.5 OpenAI App Server protocol client

- [../cortex_ops_cli/_openai_bridge_protocol.py](../cortex_ops_cli/_openai_bridge_protocol.py)

Current job:

- JSON-RPC transport
- session and thread creation
- approval-policy fallback
- event streaming
- approval request handling
- turn completion detection

### 4.6 Runtime profile installers and packaged runtime docs

- [../cortex_ops_cli/_runtime_profiles.py](../cortex_ops_cli/_runtime_profiles.py)
- [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)
- [../claude/CLAUDE.md](../claude/CLAUDE.md)
- [../gemini/GEMINI.md](../gemini/GEMINI.md)
- [../openai/OPENAI.md](../openai/OPENAI.md)

Current job:

- define what `cortex runtime install --profile ...` actually writes
- define what each shipped runtime tells the model before or around the stop boundary

## 5. Cross-Runtime Capability Matrix

| Capability | Claude native | Gemini native | OpenAI native | OpenAI assisted |
| --- | --- | --- | --- | --- |
| Startup hook used by shipped profile | yes | yes | no | synthetic via bridge |
| Startup completion preview | yes, short only | yes | no | yes |
| Startup evidence expectation | no | no | no | yes |
| Explicit requirement ids at startup | no | no | no | yes when configured |
| Native pre-tool gate | yes | yes | only if approval request is emitted | same host limit |
| Native post-tool feed | yes | yes | reconstructed from command completion | same |
| Native failure-side post-tool context | yes | yes through normal path | reconstructed | same |
| Native stop callback | yes | yes | reconstructed from `turn/completed` | same |
| Short repair focus after failed stop | yes, blocked-stop brief only | yes | no | yes |
| Bounded correction pass | no | no | no | yes, one pass only |
| Truthful stuck clean exit | yes | yes | partial and post-hoc | yes |
| Current repo status | `Shipped` | `Shipped with watchlist` | `Experimental` | `Experimental` |

The shortest honest product read is:

- Claude is the strongest truthful stop boundary.
- Gemini is the strongest native humane-support runtime.
- OpenAI native is still largely post-hoc.
- OpenAI assisted is the strongest humane-support realization overall, but only through a bridge-shaped assisted path.

## 6. Anthropic / Claude Code

### 6.1 What Cortex currently wires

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

### 6.2 What the shipped Claude adapter actually implements now

Current Claude normalization and rendering behavior:

- `SessionStart` is normalized with `runtime_mode = "native_preview"` and `stop_trailer_marker = "STOP_FIELDS_JSON"` so the startup preview flows through the shipped hook surface.
- `PostToolUseFailure` is normalized into the canonical `post_tool_use` path with failure status preserved, rather than creating Claude-only retry logic.
- Claude file-edit payloads normalize `tool_input.file_path` into canonical `target_files` and `planned_files`.
- `last_assistant_message` and one-line `STOP_FIELDS_JSON` are normalized into canonical `stop_fields` before strict stop evaluation.
- Native Claude output branches exist for `SessionStart`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, and `Stop`.
- `SessionStart` now sends only the short kernel-owned `completion_preview`, not the older heavier startup context that pushed Claude toward generic completion ritual.
- Blocked repairable Claude `Stop` can carry a short kernel-derived `Repair focus:` brief through `systemMessage`, but the decision remains a kernel-owned block.
- `InstructionsLoaded` is fail-open telemetry only: when the host emits it with a session id, Cortex records the raw payload in session events and returns `{}`.

### 6.3 Current repo reality

What the current repo truth supports:

- Claude is the strongest current truthful stop boundary and remains `Shipped`.
- The shipped Claude profile now fully includes the earned Phase A and Phase C seams: `SessionStart`, `PostToolUseFailure`, Claude file-target normalization, blocked-stop repair brief rendering, and telemetry-only `InstructionsLoaded`.
- The current official Claude hooks surface is broader than the shipped profile, but the non-shipped seams are intentionally classified in [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md) as `probe-only`, `docs/telemetry only`, or `reject for now`. That includes `PermissionRequest`, `PreCompact`, `PostCompact`, prompt hooks, agent hooks, elicitation hooks, and multi-agent hooks.
- The current surviving Claude boundedness issue is no longer primarily a missing adapter seam. The historical failure was adapter pressure, but the current remaining problem is that proof-pressure tasks can still let Claude+Cortex widen scope and close `completed` because the kernel or validation contract does not yet encode minimal task boundedness strongly enough. See [CLAUDE_BOUNDEDNESS_POSTMORTEM.md](CLAUDE_BOUNDEDNESS_POSTMORTEM.md).
- There is no current repo-evidenced case that a new Claude-specific bounded-correction wrapper is the right next adapter move.

### 6.4 Non-goals that still hold

- Do not ship `PermissionRequest` as a second approval layer by default.
- Do not add Claude prompt-hook or agent-hook policy.
- Do not add a Claude-specific retry loop above kernel `Stop`.
- Do not claim Claude boundedness is solved; current repo truth is mixed under proof pressure, not clean.

## 7. Google / Gemini CLI

### 7.1 What Cortex currently wires

Installed Gemini profile files:

- [../gemini/settings.json](../gemini/settings.json)
- [../gemini/GEMINI.md](../gemini/GEMINI.md)

Required shipped Gemini hooks:

- `SessionStart`
- `BeforeTool`
- `AfterTool`
- `AfterAgent`

Optional shipped Gemini hook:

- `BeforeAgent`

Implementation-bearing code:

- [../cortex/adapters.py](../cortex/adapters.py)
- [../cortex_ops_cli/gemini_hooks.py](../cortex_ops_cli/gemini_hooks.py)
- [../cortex_ops_cli/_runtime_profiles.py](../cortex_ops_cli/_runtime_profiles.py)
- [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)

### 7.2 What the shipped Gemini adapter actually implements now

Current Gemini behavior:

- `SessionStart` renders one short kernel-owned completion preview before heavier session context.
- `BeforeAgent` supplies the recurring Part B anchor without repeating the startup preview.
- `AfterAgent` enforces strict stop parsing from final `STOP_FIELDS_JSON`.
- Repairable failed stops can surface a short bounded repair focus from kernel `repair_targets`.
- Gemini bridge maintains fallback session identity and retry-state handling when the host is inconsistent on callback identity.

### 7.3 Current repo reality

What the current repo truth supports:

- Gemini remains `Shipped with watchlist`.
- Gemini is still the strongest native humane-support runtime in the repo.
- The main remaining Gemini issue is operational rather than semantic: malformed-stop retry flows can still leave the Gemini process resident even after Cortex closes the session truthfully.
- Gemini does not currently need the same dossier work as Claude or OpenAI because its main caveat is already crisply represented in the watchlist and validation artifacts.

## 8. OpenAI / Codex App Server

### 8.1 What Cortex currently wires

Installed OpenAI profile files:

- [../openai/OPENAI.md](../openai/OPENAI.md)
- `.codex/cortex_openai_bridge.json` as generated from [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)

Shipped OpenAI profiles:

- `openai` native
- `openai-assisted`

Implementation-bearing code:

- [../cortex/adapters.py](../cortex/adapters.py)
- [../cortex_ops_cli/openai_app_server_bridge.py](../cortex_ops_cli/openai_app_server_bridge.py)
- [../cortex_ops_cli/_openai_bridge_protocol.py](../cortex_ops_cli/_openai_bridge_protocol.py)
- [../cortex_ops_cli/_runtime_profiles.py](../cortex_ops_cli/_runtime_profiles.py)
- [../cortex_ops_cli/_runtime_profile_templates.py](../cortex_ops_cli/_runtime_profile_templates.py)

### 8.2 What the shipped OpenAI adapter actually implements now

Current OpenAI normalization and bridge behavior:

- OpenAI App Server approval requests normalize into `pre_tool_use`, command completion into `post_tool_use`, and `turn/completed` into `stop`.
- `final_text` is copied into canonical `last_assistant_message` when present.
- Native mode is honest and post-hoc: one App Server turn, then kernel stop evaluation.
- Assisted mode is explicit and bounded: kernel `session_start` runs up front, one short kernel-owned completion preview plus one short kernel-owned evidence expectation are surfaced before the longer session context, and one corrective turn may run only when the first stop returns kernel-owned `stop_stage = repair` or `reorient`.
- Assisted mode can carry explicit requirement ids through `.codex/cortex_openai_bridge.json` or repeated CLI `--required-requirement-id` arguments; it does not infer ids from prompt prose.
- OpenAI bridge stop summaries preserve kernel-owned fields such as `stop_stage`, `objective_gap_state`, `repair_targets`, `stuck_declaration`, and `enforcement_pass`.

### 8.3 Current repo reality

What the current repo truth supports:

- OpenAI native and assisted both remain `Experimental`.
- Native OpenAI no longer has a terminality blocker on the current evidence window. The repo now has separate live terminality proof.
- The main remaining native blocker is semantic strict close, not missing bridge plumbing. On the latest stable surface, the shared positive lane still fails because `challenge_coverage` shape and evidence content are not yet good enough for strict completion acceptance.
- Assisted mode is product-real and bounded, but it is still a supplemental runtime path rather than a replacement for the native validation ledger.
- The strongest current OpenAI improvement opportunity is still semantic strict-close help around the challenge gate, not more adapter availability probing.

### 8.4 Non-goals that still hold

- Do not blur native and assisted into one status story.
- Do not overclaim assisted proof as launch-proof readiness.
- Do not redesign the kernel around OpenAI approval UX details.
- Do not treat a terminality pass as the same thing as a semantic strict-close pass.

## 9. What Is Already Integrated Into Product Truth, And What Is Not

Already strongly integrated:

- adapter normalization into canonical kernel events
- bridge rendering of kernel `stop_stage`, stuck, and halt semantics
- live runtime status and watchlist tracking in [ADAPTERS.md](ADAPTERS.md) and [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md)
- current realized startup and failure-side Claude seams
- current realized assisted OpenAI startup and bounded correction path

Only partly integrated:

- product-boundedness preservation under proof pressure
- cross-runtime comparison of actual artifact quality versus raw model baselines
- clean product proof that Cortex beats the raw model, rather than only producing stronger completion evidence

Not the current adapter problem:

- missing Claude `SessionStart`
- missing Claude `PostToolUseFailure`
- missing OpenAI assisted startup or corrective path

Current product-level truth:

- the adapter evidence proves that Claude, Gemini, and OpenAI surfaces can preserve kernel-owned completion-boundary semantics to the degree recorded in [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md) and [CORTEX_REALIZATION_MODEL.md](CORTEX_REALIZATION_MODEL.md)
- the adapter evidence does not yet prove that Cortex as a product beats the raw model on artifact quality
- the strongest committed negative example remains the Claude boundedness anchor case: raw Claude produced the better minimal patch, while Claude+Cortex produced the better proof and worse boundedness under proof pressure
- the main remaining product issue is therefore below the current Claude adapter: proof pressure and kernel or validation-contract acceptance can still permit truthful but over-broad completion on some tasks

## 10. What Another Researcher Should Critique First

If another strong researcher critiques the current adapter layer, the right questions are:

1. Is any current bridge still carrying kernel-foreign meaning?
2. Are any non-shipped Claude surfaces now actually earned, or are they still hook tourism?
3. Is OpenAI native still blocked primarily by semantics rather than missing bridge plumbing?
4. Does the current product still overweight proof completion relative to minimal task boundedness?
5. Is the next honest gain in the adapter, or below it in the kernel or validation contract?

Current honest answers on the repo evidence base:

- the shipped adapter boundary is currently narrow and mostly honest
- Claude’s missing product win is not another obvious shipped seam
- OpenAI native is still semantically blocked
- the current surviving boundedness failure is below the current Claude adapter

## Current Sweep Verdict

After checking the current code, runtime docs, validation ledger, realization ledger, boundedness post-mortem, and the older external packet this dossier replaces:

- the shipped Claude adapter code required by the current roadmap is present
- the shipped Gemini adapter code required by the current roadmap is present
- the shipped OpenAI native and assisted bridge code required by the current roadmap is present
- the missing artifact was the updated implementation dossier itself, not an unlanded Claude or OpenAI code seam
- future adapter work should reopen only when a current repo-evidenced, kernel-preserving gain appears
