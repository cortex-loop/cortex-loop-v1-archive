# Agent Event Schema

Cortex core consumes provider-neutral normalized events:

- `session_start`
- `session_marker`
- `pre_tool_use`
- `post_tool_use`
- `stop`

Normalized payload conventions:
- `session_id` (string)
- `tool_name` (string, for tool events)
- provider-specific fields preserved as pass-through
- `session_marker` requires both `session_id` and `label`

## Adapter boundary

Providers are mapped at `cortex/adapters.py`.

Current adapters:
- `GenericAdapter` (canonical payload pass-through)
- `ClaudeAdapter` (Claude payload translation to canonical contract)
- `GeminiAdapter` (Gemini CLI hook payload translation to canonical contract)
- `OpenAIAdapter` (OpenAI App Server payload translation to canonical contract)

Adapter-specific behavior and runtime status:
- [ADAPTERS.md](ADAPTERS.md)

Core routing (`CortexKernel.dispatch`) only accepts normalized event names.
Provider alias handling belongs in the adapter layer, not kernel logic.

Runtime bridge notes:
- Gemini hook bridge (`cortex_ops_cli.gemini_hooks`) maps non-blocking kernel warnings to `systemMessage` and blocking outcomes to `decision=deny` with `reason`.
- OpenAI App Server bridge (`cortex_ops_cli.openai_app_server_bridge`) maps approval requests to `pre_tool_use`, command completion to `post_tool_use`, and `turn/completed` to `stop`.

## Executive Context Injection

- SessionStart response can include `context_blocks` in this order:
1. Optional identity preamble (when `[executive].inject_identity_preamble = true`)
2. Layer 1 Part A (always)
3. Layer 2 learned patterns (when above threshold)
4. Graveyard context (when matches exist)
- Gemini `BeforeAgent` emits Layer 1 Part B through `hookSpecificOutput.additionalContext`.
- Full `SOUL.md` is not injected at runtime; only the short identity preamble is used when enabled.

## Executive Memory Recording

- Layer 2 auto-recording is deterministic and stop-failure-only.
- Recording triggers when stop evaluation has unresolved failures:
1. `structured_stop_violation`
2. requirements or truth evidence gap
3. challenge coverage gap
4. invariant failure
- Duplicate recording is suppressed when the same session repeats the same stop-failure signature.

Read-only session timeline surface:
- `cortex session-events --root <path> --session-id <id> --json`

Example normalized payload:

```json
{
  "session_id": "sess-123",
  "tool_name": "Write",
  "target_files": ["src/app.ts"]
}
```

## Why this matters

- decouples hook payload quirks from enforcement logic
- reduces regressions when provider payload shapes evolve
- keeps contract tests provider-agnostic
