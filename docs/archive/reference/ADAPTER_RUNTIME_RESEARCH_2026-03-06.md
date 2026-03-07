# Adapter Runtime Research (2026-03-06)

This note is Phase 2 public-runtime research only.
It is not a runtime contract, not a release claim, and not a status authority.
Release contract and readiness evidence stay in [../../ADAPTER_VALIDATION.md](../../ADAPTER_VALIDATION.md).
User-facing runtime posture stays in [../../ADAPTERS.md](../../ADAPTERS.md).

## Scope

Question:
- What do the current public runtime surfaces for Claude, OpenAI/Codex, and Gemini look like as of 2026-03-06, and which current upstream caveats matter to Cortex's completion-boundary validation work?

Method:
- official docs
- official release pages and changelogs
- official issues and pull requests
- official discussions when they add signal
- only repeated or high-signal operator complaints when they point to a real runtime boundary problem

Cross-runtime implication:
- All three providers are moving quickly enough that Phase 4 evidence must record exact runtime versions, not just profile names.
- In the deeper sweep for this note, official issue and pull-request clusters were more informative than official discussions for the target questions.

## Claude Code

### Release line examined

- Latest GitHub release examined: [`v2.1.70`](https://github.com/anthropics/claude-code/releases/tag/v2.1.70), published 2026-03-06.
- Install surface in the official repo now prefers the install script or Homebrew. NPM is still documented but explicitly deprecated in the README.

### Current documented runtime contract

Primary sources:
- [Claude Code README](https://github.com/anthropics/claude-code)
- [Hooks reference](https://docs.claude.com/en/docs/claude-code/hooks)
- [Settings](https://docs.claude.com/en/docs/claude-code/settings)

Current public contract:
- Hooks are no longer just local shell commands. The official hooks reference now documents shell-command hooks, HTTP hooks, prompt hooks, and MCP tool hooks.
- The documented lifecycle includes `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `SubagentStop`, and `Stop`.
- Hook input is JSON. Command hooks return control through exit codes plus JSON on `stdout`; HTTP hooks use the same JSON contract over POST responses.
- `SessionStart` is advisory in practice. The docs describe it as a context-loading hook, and startup is not a blockable gate in the same way as tool or stop hooks.
- Hook settings live in layered settings scopes, including shared project settings, local project settings, and managed settings that can override local intent.
- The docs also note that Claude snapshots project settings at startup. Wiring changes are not guaranteed to take effect mid-session.

### Known caveats and recurring pain points

Current official signals cluster into a few repeat categories:
- Context-delivery failures on lifecycle hooks, especially `SessionStart` and `UserPromptSubmit`: [`#12151`](https://github.com/anthropics/claude-code/issues/12151) reports plugin hooks executing but their output never reaching agent context; [`#10373`](https://github.com/anthropics/claude-code/issues/10373) reports `SessionStart` output not being injected for brand-new conversations; [`#11519`](https://github.com/anthropics/claude-code/issues/11519) shows trust-state gating could also block `SessionStart` in practice.
- Tool-hook execution gaps on specific invocation surfaces: [`#6305`](https://github.com/anthropics/claude-code/issues/6305) reports `PreToolUse` and `PostToolUse` not firing while other hook types do; [`#24858`](https://github.com/anthropics/claude-code/issues/24858) reports slash-command skill invocation bypassing tool hooks; [`#30143`](https://github.com/anthropics/claude-code/issues/30143) was a recent non-interactive `-p` tool-hook gap that was closed quickly, which still shows active surface churn.
- Mid-turn prompt lifecycle regression: [`#31114`](https://github.com/anthropics/claude-code/issues/31114) reports `UserPromptSubmit` hooks skipped when the user interrupts during generation.
- Hook output and transcript handling are still moving targets: [`#23491`](https://github.com/anthropics/claude-code/issues/23491) reports `SessionStart` stderr handling problems, and [`#30202`](https://github.com/anthropics/claude-code/issues/30202) shows active demand for richer hook payload state across surfaces.

Cortex-relevant read:
- The strongest Claude path for Cortex remains `PreToolUse`, `PostToolUse`, and `Stop`.
- `SessionStart` should be treated as best-effort runtime context loading, not as a kernel-critical enforcement dependency.
- The deeper sweep suggests the key risk is not one hook event being broken in isolation. The risk is that hook behavior can vary by invocation surface: new conversation vs resume, plugin vs direct settings, slash command vs model-driven tool call, interactive vs non-interactive, and idle-turn vs interrupt-turn.

### Repo assumptions that now look stale

Inference from the sources above:
- Treating NPM as the primary operator install path is stale. Fresh-project install validation should prefer the install script or Homebrew because that is now the documented path.
- Treating Claude hooks as command-only is stale. The runtime surface is broader now, even if Cortex intentionally uses only the command-hook subset.
- Treating `SessionStart` as a stable enforcement anchor is unsafe. The current docs and issue traffic both point to it as a weaker lifecycle surface than `PreToolUse` and `Stop`.

### Upstream limitations Cortex should not optimize around

- Do not widen the kernel to chase Claude-specific hook types such as prompt hooks or MCP hook variants.
- Do not design the stop contract around `SessionStart` behavior or transcript formatting quirks.
- Do not add Claude-only contract exceptions just because the surrounding hook system is broader than what Cortex needs.

### Phase 4 implications

- Validate the real runtime through `PreToolUse`, `PostToolUse`, and `Stop`.
- Record `SessionStart` only as an auxiliary caveat lane.
- Capture the exact Claude Code version because the release cadence is rapid and hook behavior is still moving.

## OpenAI Codex / App Server

### Release line examined

- Latest GitHub release examined: [`rust-v0.111.0`](https://github.com/openai/codex/releases/tag/rust-v0.111.0), published 2026-03-05.
- Install surfaces documented in the official README: npm, Homebrew, and platform binaries from GitHub releases.

### Current documented runtime contract

Primary sources:
- [Codex README](https://github.com/openai/codex)
- [Codex security docs](https://developers.openai.com/codex/security/)
- [Codex config reference](https://developers.openai.com/codex/config-reference/)
- [Codex app-server docs](https://developers.openai.com/codex/app-server/)

Current public contract:
- Sandbox and approval policy are first-class runtime controls. Official docs describe `read-only`, `workspace-write`, and `danger-full-access` sandbox modes plus approval policies layered on top.
- `workspace-write` keeps network access off by default unless explicitly enabled.
- The app-server contract is explicit about approval flows. The server can emit structured approval requests for command execution, file changes, and side-effectful app or MCP tool calls.
- The current release line is still actively evolving the app-server surface. `0.111.0` adds structured MCP elicitation in app-server v2, and an open PR is migrating more CLI surfaces onto an in-process app-server path.

Relevant app-server churn:
- [`#13636`](https://github.com/openai/codex/pull/13636): open migration of CLI surfaces to in-process app-server semantics.
- [`#12758`](https://github.com/openai/codex/pull/12758): recent approval-request payload refinement.
- [`#12560`](https://github.com/openai/codex/pull/12560): recent replay of pending approval requests on `thread/resume`.

### Known caveats and recurring pain points

Current official signals cluster into a few repeat categories:
- Network entitlement mismatches on `workspace-write`: [`#9298`](https://github.com/openai/codex/issues/9298) reports repeated network escalations despite `network_access = true`; [`#10390`](https://github.com/openai/codex/issues/10390) reports macOS seatbelt ignoring that setting; [`#12996`](https://github.com/openai/codex/issues/12996) reports Codex App injecting a later restricted-network block.
- "`never` still prompts" on some client or tool surfaces: [`#13476`](https://github.com/openai/codex/issues/13476) reports repeated approval prompts for Playwright MCP despite `approval_policy = "never"`; older issues [`#2179`](https://github.com/openai/codex/issues/2179), [`#5038`](https://github.com/openai/codex/issues/5038), and [`#5041`](https://github.com/openai/codex/issues/5041) show the same class of problem on Windows and the VS Code extension.
- Sandbox or write semantics still diverging by platform: [`#5824`](https://github.com/openai/codex/issues/5824) reports `workspace-write` plus `never` still failing to write files; [`#9062`](https://github.com/openai/codex/issues/9062) and [`#10601`](https://github.com/openai/codex/issues/10601) show Windows sandbox setup and approval behavior still producing inconsistent command execution results.
- Approval protocol and client sync are still actively changing: [`#11672`](https://github.com/openai/codex/pull/11672) added structured network approval plumbing, [`#12087`](https://github.com/openai/codex/pull/12087) added granular auto-rejection controls, [`#12560`](https://github.com/openai/codex/pull/12560) changed replay behavior for pending approval requests on resume, [`#12758`](https://github.com/openai/codex/pull/12758) changed command-approval payload shape, and [`#13636`](https://github.com/openai/codex/pull/13636) is still migrating CLI surfaces toward in-process app-server semantics.

Cortex-relevant read:
- Approval semantics are real runtime risk here, not kernel semantics. The kernel bridge can be correct while the client runtime still leaks through non-blocking or inconsistent approvals.
- Phase 4 must treat approval-blocking as evidence-bearing, not as a doc claim.
- The deeper sweep suggests the risk is cross-surface divergence more than one single bug: CLI, app, VS Code, MCP/tool approvals, resume flows, and OS-specific sandbox layers can all distort the same nominal config.

### Repo assumptions that now look stale

Inference from the sources above:
- Treating `approval_policy = "never"` as equivalent to "no prompts anywhere" is stale. Official docs and recent issue traffic show exceptions around app or MCP tool calls and some client surfaces.
- Treating profile config as uniformly honored across macOS seatbelt, desktop app, CLI, and app-server surfaces is stale.
- Treating the app-server payload shape as settled is unsafe. The protocol is still being refined and replay semantics changed recently.

### Upstream limitations Cortex should not optimize around

- Do not redesign the kernel around OpenAI client-specific approval UI details or app-specific network overlays.
- Do not let the release contract depend on one OpenAI client surface being cleaner than another. Use the shared harness and explicit approval probes instead.
- Do not infer blocking behavior from docs or bridge internals alone. Keep `probe-model` and `probe-approval-blocking` as live-track gates.

### Phase 4 implications

- Capture exact CLI and app-server protocol versions in evidence.
- Run the shared harness through the shipped bridge, then run `probe-model` and `probe-approval-blocking` as mandatory evidence lanes.
- Treat unresolved approval ambiguity as a runtime caveat or blocker, not as a kernel bug.

## Gemini CLI

### Release line examined

- Latest GitHub release examined: [`v0.32.1`](https://github.com/google-gemini/gemini-cli/releases/tag/v0.32.1), published 2026-03-04.
- Official release docs describe a weekly stable and preview cadence plus nightly builds. Phase 4 should stay on the stable line, not preview or nightly.

### Current documented runtime contract

Primary sources:
- [Gemini CLI README](https://github.com/google-gemini/gemini-cli)
- [Hooks reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/hooks/reference.md)
- [Configuration reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md)
- [Settings guide](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/settings.md)
- [Release policy](https://github.com/google-gemini/gemini-cli/blob/main/docs/releases.md)

Current public contract:
- Hooks are configured in `settings.json` and communicate with JSON on `stdin` and `stdout`.
- Exit code `0` is normal hook success, exit code `2` is a system block, and other nonzero codes are non-fatal warnings.
- The documented lifecycle includes `BeforeTool`, `AfterTool`, `BeforeAgent`, `AfterAgent`, `BeforeModel`, `BeforeToolSelection`, `AfterModel`, `SessionStart`, and `SessionEnd`.
- `AfterAgent` is explicitly the retry-capable completion hook. It can deny the response to force a retry or set `continue = false` to stop the session.
- `hooksConfig.enabled` is the canonical enablement flag and the settings docs now show it enabled by default.
- Configuration precedence is layered across system defaults, user settings, project settings, system overrides, environment variables, and CLI flags.

### Known caveats and recurring pain points

Current official signals:
- [`#13155`](https://github.com/google-gemini/gemini-cli/issues/13155): hooks silently not working due to stale or invalid settings shape.
- [`#18063`](https://github.com/google-gemini/gemini-cli/issues/18063): open issue where `AfterAgent` does not fire after a retry from a rejected response.
- [`#20426`](https://github.com/google-gemini/gemini-cli/issues/20426): open issue where `stop_hook_active` stays false and can create endless retry loops.
- [`#20439`](https://github.com/google-gemini/gemini-cli/pull/20439): open fix that explicitly propagates `stop_hook_active` on the retry path.

Cortex-relevant read:
- The existing Cortex Gemini watchlist is still aligned with upstream reality. Retry-path truthfulness remains the adapter-specific risk surface.
- Hook misconfiguration is still a real operator problem, which justifies keeping `cortex check` defensive about `.gemini/settings.json` wiring.

### Repo assumptions that now look stale

Inference from the sources above:
- Any assumption that hooks are disabled by default is stale. Current settings docs show `hooksConfig.enabled = true` by default.
- Any assumption that the legacy `tools.enableHooks` switch is still the right knob is stale. Current runtime docs and recent merged changes point to `hooksConfig.enabled` as the canonical control.
- Any assumption that retry-path `AfterAgent` behavior is already stable is stale. The upstream fix is still open as of 2026-03-06.

### Upstream limitations Cortex should not optimize around

- Do not weaken the shared stop contract just because Gemini retry callbacks are still settling.
- Do not optimize the kernel around preview or nightly behavior.
- Do not remove the current Gemini retry/watchlist guard until upstream release state and local live evidence both say it is safe.

### Phase 4 implications

- Stay on the stable `v0.32.x` line for live validation.
- Re-run the shared `structured_gap`, `truth_gap`, and adapter-specific retry lane against the current bridge.
- Keep the current Gemini watchlist active until the retry-path fix is both released and revalidated locally.

## Smallest Phase 2 conclusion

- Claude is broadening its hook surface, but Cortex should continue to validate only the narrow command-hook path it actually ships.
- OpenAI/Codex is the most approval-sensitive runtime surface. Live proof must show that approval-blocking is real, not just documented.
- Gemini still has the clearest runtime-specific retry watchlist. The current local guard posture remains justified by current upstream signals.
- The deeper official sweep increased confidence in the risk model: the main Claude and OpenAI caveats are clustered and recurring across multiple official reports, not just isolated one-off complaints.
