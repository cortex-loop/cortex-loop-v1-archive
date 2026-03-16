# Adapter Reference

This document defines the runtime adapter boundary in Cortex and records the current runtime status of shipped profiles.

Release-contract and readiness evidence for `0.1` adapter claims lives in [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md). This file remains the user-facing runtime status and caveat reference.
Implementation-map detail for the current shipped adapter code lives in [dossiers/ADAPTER_IMPLEMENTATION_DOSSIER.md](dossiers/ADAPTER_IMPLEMENTATION_DOSSIER.md).
Cross-runtime interaction diagnosis and current mixed latest-local evidence live in [MODEL_KERNEL_ADAPTER_AUDIT.md](MODEL_KERNEL_ADAPTER_AUDIT.md).
Committed provenance for the current status claims lives under [../tests/fixtures/adapter_validation/claude/PROVENANCE.json](../tests/fixtures/adapter_validation/claude/PROVENANCE.json), [../tests/fixtures/adapter_validation/gemini/PROVENANCE.json](../tests/fixtures/adapter_validation/gemini/PROVENANCE.json), and [../tests/fixtures/adapter_validation/openai/PROVENANCE.json](../tests/fixtures/adapter_validation/openai/PROVENANCE.json).

This checked-out status surface is the final archival v1 runtime reference point.
It preserves the truthful-withheld endpoint without turning it into an earned product claim.

Kernel rule:
- `cortex/` enforcement modules are runtime-agnostic.
- Runtime-specific payload normalization belongs in `cortex/adapters.py`.
- Runtime-specific native rendering belongs in the provider hook/bridge layer for that runtime.
- Kernel stop policy owns the stop stage (`repair`, `reorient`, `halt`); bridges render that stage natively and should not invent additional strategy policy.

## Runtime Summary

| Runtime | Adapter | Install profile | Status | Profile doc |
| --- | --- | --- | --- | --- |
| Generic | `cortex.adapters:GenericAdapter` | n/a | Stable | n/a |
| Claude Code | `cortex.adapters.claude:ClaudeAdapter` | `claude` | Shipped | [../claude/CLAUDE.md](../claude/CLAUDE.md) |
| Gemini CLI | `cortex.adapters.gemini:GeminiAdapter` | `gemini` | Shipped with watchlist | [../gemini/GEMINI.md](../gemini/GEMINI.md) |
| OpenAI Codex App Server (native) | `cortex.adapters.openai:OpenAIAdapter` | `openai` | Experimental | [../openai/OPENAI.md](../openai/OPENAI.md) |
| OpenAI Codex App Server (assisted) | `cortex.adapters.openai:OpenAIAdapter` | `openai-assisted` | Experimental | [../openai/OPENAI.md](../openai/OPENAI.md) |

Installed runtime profiles write the provider-specific adapter paths above. Compatibility aliases without the provider submodule remain loadable (`cortex.adapters:ClaudeAdapter`, `cortex.adapters:GeminiAdapter`, `cortex.adapters:OpenAIAdapter`), but the shipped profile docs describe the paths `cortex runtime install` actually writes.

## Status Labels

- `Shipped`: live-proven on the shared harness; remaining caveats are non-critical and not boundary-critical.
- `Shipped with watchlist`: live-proven, but one named runtime quirk still creates real operator risk and remains explicitly documented.
- `Experimental`: several important paths are proven, but one boundary-critical guarantee remains unproven or unstable.

## GenericAdapter

Purpose:
- Canonical pass-through adapter
- Proof adapter for runtime-neutral payloads

Behavior:
- Normalizes event aliases to canonical kernel event names
- Does not transform payload shape beyond plain mapping pass-through

Use when:
- Runtime already emits canonical Cortex event names and payload fields
- You are testing kernel behavior without provider translation

## ClaudeAdapter

Purpose:
- Translate Claude-shaped payloads to canonical stop-contract fields

Behavior:
- Maps legacy stop aliases (for example `cortex_stop`, `CORTEX_STOP_JSON`) into canonical `stop_fields` / `STOP_FIELDS_JSON`
- Seeds Claude `SessionStart` with native runtime defaults so the startup completion preview can flow through the installed hook surface
- Records Claude `InstructionsLoaded` into session events as fail-open telemetry only when the host emits it
- Normalizes Claude file-path tool payloads into canonical `target_files` / `planned_files`
- Routes Claude `PostToolUseFailure` payloads through the canonical post-tool failure path without moving retry/stop meaning out of the kernel
- Preserves canonical stop-path inputs after normalization
- Runtime hook bridge schema is versioned (`claude_native_v1`, rollback `legacy_json_v0`) and pinned in `.claude/settings.json`
- Native `Stop` hook output renders kernel `stop_stage` directly: `repair` / `reorient` remain blocked completion but can now carry a short kernel-derived repair focus via `systemMessage`, while `halt` and truthful `stuck` use `continue=false` with `stopReason` so Claude exits cleanly instead of retrying a blocked completion

Use when:
- Running with Claude profile wiring installed by `cortex runtime install --profile claude`

Current live status:
- Claude is the strongest current runtime. Real Claude Code runs prove truthful pass and truthful failure on the shared harness.
- Claude is `Shipped` because the remaining caveat is version-sensitivity, not a boundary-critical gap.
- Current local `claude-code 2.1.76` shared-harness evidence now shows the shipped Claude profile emitting `SessionStart` on startup in the pass and negative lanes, and the current `adapter_caveat` lane additionally proves `SessionStart` on `resume` plus failure-side tool handling via `payload.hook_event_name = PostToolUseFailure` ([../tests/fixtures/adapter_validation/claude/pass_minimal.json](../tests/fixtures/adapter_validation/claude/pass_minimal.json), [../tests/fixtures/adapter_validation/claude/adapter_caveat.json](../tests/fixtures/adapter_validation/claude/adapter_caveat.json)).
- Supplemental Phase B live probes now add two more current-build facts without changing the shipped profile: default mutating-write flow still went straight through `PreToolUse` on the current surface, while a deliberate ask path emitted a real `PermissionRequest`; and real interactive `/clear` and `/compact` emitted `SessionStart(source=clear|compact)` with `PostCompact` on compact ([../tests/fixtures/adapter_validation/claude/probe_permission_path.json](../tests/fixtures/adapter_validation/claude/probe_permission_path.json), [../tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.json](../tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.json)).
- Phase C now adds one shipped observability seam without changing semantics: `InstructionsLoaded` is installed as an optional fail-open telemetry hook, and the committed lifecycle probe already captured `InstructionsLoaded` with a real session id on current local `claude-code 2.1.76`; the seam still stays observational only, so completion, tool, and stop meaning remain kernel-owned ([../tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.json](../tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.json), [../tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.session_events.json](../tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.session_events.json)).
- A dedicated current-build supplemental probe now also proves the refined Claude `Stop` path live: when the kernel returns repairable blocked-stop `repair_targets`, the shipped Claude profile emits a real blocked `Stop` with `systemMessage` beginning `Repair focus:` on the host surface, not just in unit tests ([../tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.json](../tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.json), [../tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.hook_outputs.json](../tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.hook_outputs.json)).
- Phase B latest-surface classification is now explicit instead of implied: `PreCompact` remains probe-only; `InstructionsLoaded`, `Notification`, `ConfigChange`, `WorktreeCreate`, `WorktreeRemove`, `SessionEnd`, `Setup`, and async hooks are docs/telemetry only; `UserPromptSubmit`, `Elicitation`, `ElicitationResult`, subagent hooks, teammate/task hooks, prompt hooks, and agent hooks are rejected for now because they would add host-local interaction or multi-agent policy rather than a kernel-preserving gain on the shipped Claude surface.
- A dedicated boundedness post-mortem now preserves the full mixed Claude story: the older live dual run that widened a minimal patch into extra tests, a fresh current-build default matrix where ordinary minimal tasks stayed source-only, and a new explicit proof-pressure lane where current Claude+Cortex still widened scope and still closed `completed`. On the current evidence base, default-task behavior improved to mostly stop-evidence loopiness, but boundedness is not fully resolved under stricter proof contracts ([CLAUDE_BOUNDEDNESS_POSTMORTEM.md](CLAUDE_BOUNDEDNESS_POSTMORTEM.md), [../tests/fixtures/postmortem/claude_boundedness_postmortem.json](../tests/fixtures/postmortem/claude_boundedness_postmortem.json)).
- Remaining caveat: if a future or older Claude Code build regresses startup emission, rely on the installed tool hooks and `Stop` as the enforced boundary while revalidating the runtime.

## GeminiAdapter

Purpose:
- Translate Gemini CLI hook payloads (`SessionStart`, `BeforeTool`, `AfterTool`, `AfterAgent`) into canonical kernel inputs

Behavior:
- Maps Gemini hook event names to kernel events
- Gemini `SessionStart` renders one short kernel-owned completion preview before the heavier session context so the finish line is clearer earlier in the run; on non-low-friction native sessions that preview now also carries a concise evidence-validity reminder, and `localized_edit/standard` / `localized_edit/strict` sessions also get one short boundedness reminder without adding a second startup surface; Gemini `BeforeAgent` still handles Part B anchoring for higher-friction route states, while low-friction route states suppress that recurring anchor and do not repeat the preview
- Uses parsed `STOP_FIELDS_JSON` as structured stop evidence; malformed or absent marker content remains plain message text and does not count as structured stop fields
- Stabilizes missing-session-id fallback on transcript/cwd identity so unchanged-gap escalation does not reset across Gemini retry callbacks
- Native bridge renders kernel `stop_stage` directly: `repair` and `reorient` deny completion with the kernel reason; `halt` uses `continue=false`
- Shipped Gemini instructions now require one-line final `STOP_FIELDS_JSON` with evidence-bearing `challenge_coverage` objects; bare booleans or shell-emitted markers are not enough for strict completion claims

Use when:
- Running with Gemini profile wiring installed by `cortex runtime install --profile gemini`
- Using the default Gemini profile context controls (`model.maxSessionTurns=50`, `model.compressionThreshold=0.35`)

Current live status:
- Gemini remains `Shipped with watchlist` on the committed validation row anchored to local `gemini-cli 0.32.0`, where the shared harness proved truthful pass, truthful malformed-stop rejection, and truthful `stuck` failure.
- Gemini remains `Shipped with watchlist` because one runtime quirk still matters operationally: after a blocked malformed stop, Gemini CLI can stay resident until the operator terminates it, even though Cortex has already closed the session truthfully.
- Fresh current evidence now preserves two truths instead of collapsing them into one story: the 2026-03-15 critique audit still records a mixed `0.33.1` spotcheck against the older clean pass row, and the 2026-03-16 current Phase 9 packet now adds one route-valid shared-harness native row that reached `localized_edit/strict` but still ended `failed_invariants` with a remaining repair target. Treat Gemini latest-local status as mixed rather than cleanly revalidated, and keep the current product claim withheld ([MODEL_KERNEL_ADAPTER_AUDIT.md](MODEL_KERNEL_ADAPTER_AUDIT.md), [../tests/fixtures/audits/model_kernel_adapter_audit.json](../tests/fixtures/audits/model_kernel_adapter_audit.json), [../tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json](../tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json), [../tests/fixtures/audits/net_positive_phase9_current_packet.json](../tests/fixtures/audits/net_positive_phase9_current_packet.json)).
- The watchlist therefore remains about runtime behavior after truthful closure, but the broader current shared issue is also that the positive lane itself is overloaded with proof-hardening pressure.

## OpenAIAdapter

Purpose:
- Normalize OpenAI/Codex App Server events to canonical kernel events

Behavior:
- Maps approval requests to `pre_tool_use`, command completion to `post_tool_use`, and `turn/completed` to `stop`
- Copies `final_text` into canonical `last_assistant_message` when present
- Keeps adapter scope to payload normalization only; the OpenAI bridge forwards kernel stop verdict fields, including `stop_stage`, honestly without pretending native mode is a live retry loop
- Works with `.codex/cortex_openai_bridge.json` generated by `cortex runtime install --profile openai` or `openai-assisted`
- Bridge run output preserves kernel stop verdict summary fields (`feedback_mode`, `recommend_revert`, `stop_stage`, objective-gap metadata, stuck metadata) alongside `enforcement_pass`

Mode split:
- Native mode (`openai`) remains the experimental honest baseline: one App Server turn, then post-hoc stop evaluation.
- Assisted mode (`openai-assisted`) is explicit and bounded: Cortex starts with the runtime banner, then the user task, then one short kernel-owned completion preview plus one short kernel-owned evidence expectation before the longer session context, then may run one corrective turn when the first stop returns kernel-owned `stop_stage = repair` or `reorient`.
- The shipped assisted profile may carry explicit requirement-contract ids in `.codex/cortex_openai_bridge.json` under `required_requirement_ids`; assisted OpenAI passes that explicit set into kernel `session_start` and does not infer requirement ids from prompt prose.
- Direct/integrating callers may also pass repeated `--required-requirement-id <ID>` values to `run-assisted`; explicit CLI ids override the profile value for that run.
- That corrective turn is derived from kernel-owned stop outputs, especially the unresolved-gap signature and structured-stop failures. The bridge is shaping one bounded repair brief, not inventing planner doctrine or repeated retries.
- Assisted mode ends after that bounded pass as accepted completion, truthful stuck, bounded halt for unchanged-gap false progress or terminal kernel halt, or bounded incomplete when the gap materially moved but still does not support completion. The bridge does not add planner logic or repeated automated retries.

Current experimental status:
- Several critical paths are proven on latest-stable local `codex-cli 0.111.0`: clean install, runtime check, truthful malformed-stop rejection, truthful `truth_gap` failure, and the approval-blocking caveat lane on the shared harness.
- `probe-model` and `probe-approval-blocking` are both live-proven. The mutating-workspace probe observed a real blocked decline; the network-sensitive and destructive-git probes still reported `pre_tool_use_approval_not_observed` as limitation gaps rather than hard failures.
- OpenAI remains `Experimental` because one boundary-critical part is still unstable on the latest stable surface: the positive strict close.
- The native positive lane is now split into a terminality gate and the shared semantic pass lane. On the latest stable surface, `probe_terminality` reached terminal bridge JSON, a usable session id, and a Stop event, so the shared `pass_minimal` lane was rerun on a fresh project copy. That rerun fixed the bug and passed the target test, but strict close still failed because `challenge_coverage` used invalid status-shaped objects and pytest node-id evidence instead of repo-verifiable challenge evidence.
- Fresh latest-local OpenAI truth is now explicitly split across dated support evidence and the current Phase 9 packet. The 2026-03-15 critique audit still preserves mixed native and assisted spotchecks on the same nominal version, and the 2026-03-16 current packet now adds one row-capturable shared-harness assisted pair: startup preview and evidence expectation were present, one bounded corrective pass occurred, and the assisted Cortex row still ended `failed_challenges` / `bounded_incomplete` with one remaining repair target. That improves current assisted evidence without turning it into native-substitutive proof or a clean launch-ready row ([MODEL_KERNEL_ADAPTER_AUDIT.md](MODEL_KERNEL_ADAPTER_AUDIT.md), [../tests/fixtures/audits/model_kernel_adapter_audit.json](../tests/fixtures/audits/model_kernel_adapter_audit.json), [../tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json](../tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json), [../tests/fixtures/audits/net_positive_phase9_current_packet.json](../tests/fixtures/audits/net_positive_phase9_current_packet.json)).
- Assisted mode still exists to make the product more real on this weak native surface, not to overclaim launch readiness. It now has one current committed shared-harness pair, but it remains supplemental-only and is not a replacement for the native validation ledger.

## Known Runtime Watchlist (Gemini)

| Symptom | Upstream | Cortex mitigation | Removal trigger |
| --- | --- | --- | --- |
| Retry-phase `AfterAgent` callback may be missing after deny/system-block, leaving malformed-stop sessions resident after Cortex closes them | [Issue #18063](https://github.com/google-gemini/gemini-cli/issues/18063) | Bridge uses in-session metadata fallback guard to halt repeated unresolved stops, but current local malformed-stop captures still required operator termination after the blocked Stop | Upstream fix released and locally validated with capture-backed retry callbacks across pass/fail retry paths plus clean local process exit after blocked malformed-stop runs |
| `stop_hook_active` may remain false in retry flows | [Issue #20426](https://github.com/google-gemini/gemini-cli/issues/20426), [PR #20439](https://github.com/google-gemini/gemini-cli/pull/20439) | Dual guard: `stop_hook_active` best-effort + session metadata pending-retry check | Remove metadata fallback only after stable Gemini CLI release and local capture evidence shows reliable `stop_hook_active` transition behavior |
| Hook schema/wiring misconfiguration can silently disable enforcement | [Issue #13155](https://github.com/google-gemini/gemini-cli/issues/13155) | `cortex check` validates `.gemini/settings.json`, `hooksConfig.enabled`, and `hooks.AfterAgent` command wiring | Keep permanently; this is local defense-in-depth, not tied to upstream lifecycle |

Operational review cadence:
1. On each Gemini CLI minor release, rerun the shared adapter validation lane and refresh the live fixture/provenance set under `tests/fixtures/adapter_validation/gemini/` if the result changes.
2. Only retire fallback guards when both upstream status and current live fixture evidence satisfy the removal trigger.

## Bridge Overhead Expectations

- Kernel dispatch is millisecond-scale when called in-process
- End-to-end Gemini hook latency is dominated by subprocess startup (`python -m cortex_ops_cli.gemini_hooks ...`)
- Runtime latency regression checks are tracked in `tests/test_runtime_latency_regression.py`

## Stability Guidance

1. Keep adapter responsibilities narrow: event and payload normalization only.
2. Keep stop-stage policy in kernel stop-path modules; bridges may render that stage natively but should not invent strategy policy.
3. Add or adjust adapter and bridge tests whenever provider payload shape or native stop rendering changes.
4. Document upstream runtime quirks here, with links and observed impact.
