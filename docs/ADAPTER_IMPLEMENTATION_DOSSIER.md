# Adapter Implementation Dossier

Status: critique-support packet for the live adapter snapshot on
`codex/kernel-math-method-hardening` after Phase 8 closeout, the
host-invariant consistency follow-up, and the now-closed final-polish program

Documentation packaging note:

- the adapter source snapshot in this dossier is the live adapter boundary on
  `codex/kernel-math-method-hardening`
- the packet now reflects the landed bounded/local adapter theorem state for
  the current theorem-backed runtime set
- the later final-polish program is closed; it reduced the outward stop surface
  without changing the runtime set or realization truth, and no active
  follow-on implementation seam remains in this packet
- this dossier is for critique support, not new governing authority
- if this dossier disagrees with active authority or live code, the authority
  docs and code win and the disagreement itself is critique material
- public vendor roadmap signals in this dossier are evidence about likely host
  evolution, not guarantees that those companies will ship exactly those
  surfaces

Active adapter and runtime authority remains:

- `AGENTS.md`
- `docs/ADAPTERS.md`
- `docs/ADAPTER_VALIDATION.md`
- `docs/CORTEX_REALIZATION_MODEL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

Landed closed kernel-program provenance:

- `docs/KERNEL_COMPLETION_MASTER_GUIDE.md`
- `docs/POST_GUIDE_S_TIER_ELEGANCE_PROGRAM.md`
- `docs/S_TIER_FINAL_POLISH_PROGRAM.md`

This dossier exists so another agent can critique the adapter layer as it
currently is, without having to reconstruct:

- what each host actually exposes
- what Cortex currently wires
- what Cortex can really implement on each runtime
- what the official vendor docs suggest is coming next
- what the hard limits still are

## Quick Navigation For Models

If you are another model reading under token pressure, use this routing first.

- Need the shortest runtime-reality read:
  read Sections 3, 5, 10, 11, and 12.
- Need vendor-specific critique:
  read Section 6 for Claude, Section 7 for Gemini, or Section 8 for OpenAI.
- Need the kernel-to-adapter ownership split:
  read Sections 2, 9, 10, and 11.
- Need the theorem stack behind the adapters:
  read Sections 9-12 here, then cross-read
  `docs/KERNEL_MATH_STATUS_DOSSIER.md`, especially Sections 5 and 7.
- Need exact bridge or profile code:
  skip to Section 14 and use the appendix map below instead of scanning.

Appendix file map for Section 14:

- `cortex/adapters.py`
- `cortex/hooks/_shared.py`
- `cortex/hooks/session_start.py`
- `cortex/hooks/pre_tool_use.py`
- `cortex/hooks/post_tool_use.py`
- `cortex/hooks/stop.py`
- `cortex_ops_cli/gemini_hooks.py`
- `cortex_ops_cli/_openai_bridge_protocol.py`
- `cortex_ops_cli/_runtime_profiles.py`
- `cortex_ops_cli/_runtime_profile_templates.py`
- `cortex_ops_cli/openai_app_server_bridge.py`

Only those file headings are real appendix entries. Heading-like text inside the
inlined template source is code content, not a new dossier section.

## 0. How To Use This Dossier

Use this document in this order:

1. Read Sections 1-12 first. They explain the adapter boundary, runtime roster,
   current capabilities, current limits, and forward-looking vendor signals.
2. Read Section 13 if you want the critique checklist and likely next adapter
   questions.
3. Treat Section 14 as the exact live source appendix for the scoped adapter
   files.
4. Cross-read with:
   - `docs/KERNEL_IMPLEMENTATION_DOSSIER.md` for the kernel the adapters feed
   - `docs/KERNEL_MATH_STATUS_DOSSIER.md` for theorem status and remaining
     kernel debt
   - `docs/CORTEX_REALIZATION_MODEL.md` for the public runtime-realization
     ledger
5. Treat the completion guide and both follow-on programs as landed closed
   provenance, not as still-active implementation tracks.

Section map:

- 1-5: scope, ownership, runtime roster, core files, and cross-runtime matrix
- 6-8: vendor-by-vendor current surface, current implementation, roadmap, and limits
- 9-13: host-vs-Cortex hook comparison, integration status, critique targets, and checklist
- 14: full adapter source snapshot

## 1. Scope

This dossier covers three companies and four runtime surfaces:

- Anthropic Claude Code native
- Google Gemini CLI native
- OpenAI Codex App Server native
- OpenAI Codex App Server assisted

That split matters. The repo has three vendor families, but OpenAI currently has
two materially different realization surfaces:

- native mode: one App Server turn plus post-hoc stop evaluation
- assisted mode: startup support plus one bounded corrective pass on a weaker
  host surface

The adapter layer in this dossier includes:

- event normalization in `cortex/adapters.py`
- Claude hook bridge in `cortex/hooks/*`
- Gemini hook bridge in `cortex_ops_cli/gemini_hooks.py`
- OpenAI App Server bridge in `cortex_ops_cli/openai_app_server_bridge.py`
- OpenAI App Server protocol client in
  `cortex_ops_cli/_openai_bridge_protocol.py`
- runtime profile installers and templates in
  `cortex_ops_cli/_runtime_profiles.py` and
  `cortex_ops_cli/_runtime_profile_templates.py`

It excludes:

- the kernel itself
- vendor fixture transcripts
- adapter-validation test code

Those are adjacent truth surfaces, but not part of the adapter implementation
boundary.

## 2. Adapter Boundary In Product Terms

The repo's current adapter rule is:

- kernel meaning belongs in `cortex/`
- runtime-specific payload normalization belongs in `cortex/adapters.py`
- runtime-specific rendering or bridge logic belongs in the provider hook/bridge
  layer
- bridges should render kernel truth honestly, not invent planner doctrine or a
  second Cortex philosophy

The most useful ownership split for critique is:

- kernel-owned:
  - stop policy
  - challenge / invariant / requirement / truth evaluation
  - objective-gap state
  - claim-core meaning
- adapter-owned:
  - normalize vendor events into canonical kernel events
  - normalize vendor payloads into canonical payload fields
- bridge-owned:
  - map kernel outputs into host-native allow / deny / continue / stop forms
  - shape bounded startup or corrective support only where the host surface
    truly requires it
- host-owned:
  - what hook lifecycle exists
  - what approvals exist
  - whether startup hooks exist
  - whether the runtime can cleanly halt or retry after a blocked stop

## 3. Runtime Roster And Current Repo Status

| Company / runtime | Current Cortex surface | Repo status | What Cortex really implements now | Primary live limit |
| --- | --- | --- | --- | --- |
| Anthropic Claude Code native | native hook bridge | `Shipped` | pre-tool deny, post-tool block, truthful stop, structured stop extraction from final message | startup surface is thin because `SessionStart` is runtime-optional on current builds |
| Google Gemini CLI native | native hook bridge | `Shipped with watchlist` | startup preview, before-agent anchor, pre/post tool handling, structured stop parse, bounded repair focus, truthful halt/stuck | malformed-stop retry can leave Gemini CLI resident after truthful closure |
| OpenAI Codex App Server native | App Server bridge | `Experimental` | approval mapping, command-complete mapping, turn-complete stop with retained fallback, post-hoc stop summary | no native early hook lifecycle; no current validated `0.114.0` model closes both shared semantic lanes |
| OpenAI Codex App Server assisted | App Server bridge + bounded assist layer | `Experimental` | startup preview, evidence expectation, explicit requirement ids when known, one bounded correction pass, four terminal states | still bridge-shaped and dependent on a weak native host surface |

Current status authority:

- `docs/ADAPTERS.md`
- `docs/ADAPTER_VALIDATION.md`
- `docs/CORTEX_REALIZATION_MODEL.md`

Current closed theorem-backed runtime set on the active evidence base:

- Claude native
- Gemini native
- OpenAI assisted

Native OpenAI remains explicitly outside that closed set on the current
evidence base.

## 4. The Core Adapter Files And Their Jobs

### 4.1 `cortex/adapters.py`

This is the normalization boundary.

It defines:

- `NormalizedEvent`
- `GenericAdapter`
- `ClaudeAdapter`
- `GeminiAdapter`
- `OpenAIAdapter`

Its job is to turn vendor-shaped events into canonical kernel events such as:

- `session_start`
- `pre_tool_use`
- `post_tool_use`
- `stop`

It also normalizes payloads:

- Claude legacy trailer markers to `stop_fields`
- Gemini `prompt_response` to `stop_fields` plus parse errors
- OpenAI `final_text` to `last_assistant_message`

### 4.2 `cortex/hooks/*`

This is the Claude-native hook bridge.

The real logic is in `cortex/hooks/_shared.py`.
The small module files only expose hook entrypoints:

- `session_start.py`
- `pre_tool_use.py`
- `post_tool_use.py`
- `stop.py`

The shared bridge maps kernel results into Claude-native hook shapes:

- `permissionDecision = allow|deny`
- `decision = block`
- `continue = false`

### 4.3 `cortex_ops_cli/gemini_hooks.py`

This is the Gemini-native hook bridge.

It maps current Gemini hook events into kernel calls and host-native return
shapes:

- `SessionStart`
- `BeforeTool`
- `AfterTool`
- `BeforeAgent`
- `AfterAgent`

It is also where Cortex currently implements:

- startup completion preview
- before-agent executive anchor
- malformed-stop retry handling
- bounded repair focus
- Gemini-specific halt / deny / continue behavior

### 4.4 `cortex_ops_cli/openai_app_server_bridge.py`

This is the OpenAI realization layer.

It is not a hook bridge in the Claude/Gemini sense. It reconstructs a Cortex
event lifecycle from App Server events:

- approval requests -> `pre_tool_use`
- command execution completion -> `post_tool_use`
- `turn/completed` -> `stop` with retained `codex/event/task_complete` fallback

It contains both:

- native mode
- assisted mode

The assisted mode is explicit and bounded; it is not hidden inside native mode.

### 4.5 `cortex_ops_cli/_openai_bridge_protocol.py`

This is the low-level App Server client.

It defines the concrete OpenAI host surface we actually have:

- JSON-RPC transport
- session / thread creation
- policy fallback on approval mode
- event streaming
- approval request handling for the current documented command/file-change surface plus command-scoped approval context
- turn completion detection plus fallback accounting when `turn/completed` is absent

### 4.6 `cortex_ops_cli/_runtime_profiles.py` and `cortex_ops_cli/_runtime_profile_templates.py`

These files define what `cortex runtime install --profile ...` actually writes.

That matters because critique should judge the shipped profile truth, not just
the bridge code in the abstract. On the current supported host path, these
runtime/install surfaces now also share one host-invariant pytest-resolution
rule across `cortex check` preflight and actual host invariant execution.

## 5. Cross-Runtime Capability Matrix

| Capability | Claude native | Gemini native | OpenAI native | OpenAI assisted |
| --- | --- | --- | --- | --- |
| Native startup hook we actually use | no reliable one | yes | no | synthetic via bridge |
| Startup completion preview | docs-only / weak | yes | no | yes |
| Startup evidence expectation | docs-only / weak | no | no | yes |
| Explicit requirement ids at startup | no | no | no | yes when configured |
| Native pre-tool gate | yes | yes | only if approval request is emitted | same host limit |
| Native post-tool feed | yes | yes | reconstructed from command completion | same |
| Native stop callback | yes | yes | reconstructed from `turn/completed` | same |
| Exact repair focus after failed stop | no | yes | no | yes |
| Bounded correction pass | no | no | no | yes, one pass only |
| Truthful stuck clean exit | yes | yes | partial / post-hoc | yes |
| Current repo status | shipped | shipped with watchlist | experimental | experimental |

This is the shortest honest summary of what another agent should keep in mind:

- Claude is the cleanest truthful stop boundary, but thin at startup.
- Gemini is the strongest native humane-support surface.
- OpenAI native is mostly a post-hoc audit bridge.
- OpenAI assisted is the richest OpenAI-side humane-support surface, but only
  through an explicit bridge-shaped realization layer and still firmly
  experimental.

## 6. Company 1: Anthropic / Claude Code

### 6.1 Official current host surface

Official Anthropic docs currently expose a broader hook lifecycle than Cortex
currently uses:

- hook docs:
  [Claude Code hooks](https://docs.anthropic.com/en/docs/claude-code/hooks)
- settings docs:
  [Claude Code settings](https://docs.anthropic.com/en/docs/claude-code/settings)
- release notes:
  [Claude Code release notes](https://docs.anthropic.com/en/release-notes/claude-code)

Current official hook docs describe hook points such as:

- `PreToolUse`
- `PostToolUse`
- `Notification`
- `UserPromptSubmit`
- `Stop`
- `SubagentStop`
- `SessionStart`
- `SessionEnd`

Recent official release notes also show Anthropic expanding that surface with:

- `PermissionRequest`
- `PreCompact`
- `InstructionsLoaded`
- plugin system and plugin reload support

### 6.2 What Cortex currently wires

Cortex currently wires only:

- `PreToolUse`
- `PostToolUse`
- `Stop`

The installed profile is intentionally narrower than the full official host
surface because the repo's current shipped Claude truth is:

- strong truthful stop boundary
- thin and runtime-optional startup
- no reliance on startup hooks that current builds do not emit consistently

Live code surfaces:

- `cortex/hooks/_shared.py`
- `claude/CLAUDE.md`
- `.claude/settings.json` template via
  `cortex_ops_cli/_runtime_profile_templates.py`

### 6.3 What Cortex can actually implement today on Claude

Current real features:

- pre-tool allow / deny from kernel `pre_tool_use`
- post-tool block / continue from kernel `post_tool_use`
- truthful stop / stuck / halt rendering
- structured stop extraction from final assistant text
- strict stop-evidence enforcement
- bounded/local theorem-backed preservation of the current stop-hook control
  quotient on the shipped native surface

Current hard limit:

- no reliable dynamic `SessionStart` support in the shipped runtime truth

So Claude is currently a strong truthful-boundary runtime, not a strong early
executive-support runtime.

### 6.4 What official docs suggest is coming

Public Anthropic docs do not currently give a single explicit hook roadmap in
the same style as Gemini's roadmap issues. What they do show is continued
surface expansion in release notes:

- more hook events
- permission and compaction lifecycle hooks
- instructions lifecycle hooks
- plugin support

That is directionally important:

- Anthropic is broadening lifecycle surfaces
- but Cortex should not assume that every new hook is stable, universal, or
  better than the current narrow shipped bridge until the repo validates it

### 6.5 General limits to expect

- hook availability can vary by Claude build
- `SessionStart` remains less trustworthy than `PreToolUse` / `PostToolUse` /
  `Stop`
- the current Claude bridge still relies on structured stop markers in final
  assistant text
- richer official hook surfaces do not by themselves make Cortex more real; they
  only matter if they make the truthful boundary more explicit without adding
  bridge doctrine

## 7. Company 2: Google / Gemini CLI

### 7.1 Official current host surface

Official Gemini CLI docs:

- [Configuration](https://geminicli.com/docs/cli/configuration/)
- [Hooks configuration](https://geminicli.com/docs/cli/configuration/hooks)
- [GitHub roadmap issue: comprehensive hooks system](https://github.com/google-gemini/gemini-cli/issues/9070)
- [Current roadmap tracker](https://github.com/google-gemini/gemini-cli/issues/11703)

Current official Gemini docs describe a hook system with events including:

- `SessionStart`
- `SessionEnd`
- `BeforeAgent`
- `AfterAgent`
- `BeforeModel`
- `AfterModel`
- `BeforeToolSelection`
- `BeforeTool`
- `AfterTool`
- `PreCompress`
- `Notification`

The latest stable Gemini CLI reviewed for this packet is `0.33.1`. That review
did not reveal a new mandatory hook family beyond the current list above, so no
new Gemini adapter seam is earned from docs review alone.

The current docs also make two important limits explicit:

- hooks are currently `command` hooks
- they are synchronous and can block execution

### 7.2 What Cortex currently wires

Cortex currently wires:

- `SessionStart`
- `BeforeTool`
- `AfterTool`
- `BeforeAgent`
- `AfterAgent`

It does not currently use:

- `BeforeModel`
- `AfterModel`
- `BeforeToolSelection`
- `PreCompress`
- `Notification`
- `SessionEnd`

That is an intentional product choice, not an accidental omission. The current
Gemini bridge uses the subset that most directly supports the current kernel
contract:

- one startup preview
- tool boundaries
- one per-turn anchor
- stop-time enforcement

### 7.3 What Cortex can actually implement today on Gemini

Current real features in `cortex_ops_cli/gemini_hooks.py`:

- startup completion preview via `SessionStart`
- per-turn Part B executive anchor via `BeforeAgent`
- tool-event normalization and kernel dispatch
- structured stop parsing from final `STOP_FIELDS_JSON`
- bounded repair focus from kernel repair targets
- truthful halt / deny / continue return shapes
- fallback session identity when Gemini omits stable session ids
- bounded/local theorem-backed preservation on the current native bridge surface

This is why Gemini is the strongest native humane-support runtime in the repo.

### 7.4 What official docs suggest is coming

Gemini has the clearest public forward signal of the three vendors.

The current official docs and public roadmap together point toward:

- a richer hook lifecycle than the current Cortex subset uses
- plugin hooks beyond command-only hooks
- broader lifecycle management / visibility
- stronger configuration scoping and hook management
- migration / interoperability tooling

Important caution:

- Google is already shipping a broad hook surface today
- the roadmap still suggests the hook system is evolving
- the current shared validation packet is still pinned to `gemini-cli 0.32.0`
  because the attempted `0.33.1` rerun hit repeated
  `MODEL_CAPACITY_EXHAUSTED` `429` failures on `gemini-2.5-flash` before a
  shared-harness lane could complete
- so Cortex should expect Gemini to remain the fastest-moving and most unstable
  host surface in the adapter layer

### 7.5 General limits to expect

- hook changes can alter enforcement behavior quickly across CLI versions
- hooks are synchronous, so latency and failure handling matter more here than
  on Claude
- current repo watchlist remains real: malformed-stop retry can still leave the
  process resident after truthful closure
- command-only hooks mean richer integration ideas still require bridge logic or
  future vendor features

## 8. Company 3: OpenAI / Codex App Server

### 8.1 Official current host surface

Official OpenAI sources:

- [Codex CLI docs](https://developers.openai.com/codex/cli)
- [App Server docs](https://developers.openai.com/codex/app-server)
- [Models docs](https://developers.openai.com/api/docs/models)
- [OpenAI changelog](https://platform.openai.com/docs/changelog)

The crucial OpenAI fact is:

- OpenAI does not currently expose a Claude/Gemini-style hook lifecycle as the
  primary integration surface
- the primary surface is App Server JSON-RPC plus higher-level Codex clients

That means the current host primitives are things like:

- thread/session creation
- command approvals
- file-change approvals
- command-scoped `additionalPermissions`
- approval context such as `grantRoot` and `networkApprovalContext`
- item completion
- turn completion
- status updates

### 8.2 What Cortex currently wires

Cortex maps App Server surfaces to kernel events like this:

- command and file-change approval requests -> `pre_tool_use`
- command execution completion -> `post_tool_use`
- `turn/completed` -> `stop`, with retained `codex/event/task_complete` fallback

Native mode:

- one turn
- post-hoc stop evaluation
- bridge summary of kernel outputs
- enriched approval witness capture for the live App Server approval surface

Assisted mode:

- synthetic `session_start` support through the bridge
- startup completion preview
- startup evidence expectation
- explicit requirement ids when configured
- at most one bounded correction pass
- four clean terminal states

### 8.3 What Cortex can actually implement today on OpenAI

Native OpenAI:

- approval-blocking observation when the host actually emits it
- transport support for richer approval responses, including
  `acceptForSession`, exec-policy amendment responses, and network-policy
  amendment responses
- command-scoped approval witness capture for `additionalPermissions`,
  `grantRoot`, and related approval context when the host emits it
- command-complete observation
- truthful malformed-stop rejection
- native terminality proof on `codex-cli 0.114.0` / `gpt-5.3-codex`
- fresh file-change approval blocking proof on `codex-cli 0.114.0` /
  `gpt-5.3-codex`
- no current validated native model closes both the shared positive lane and
  the shared `truth_gap` lane on the latest validated surface
- post-hoc kernel summary with explicit caller-facing result classes,
  approval-request methods, and task-complete fallback accounting

Assisted OpenAI:

- startup preview
- startup evidence expectation
- optional explicit requirement ids
- bounded correction brief
- one corrective pass only
- terminal states:
  - completed
  - stuck
  - bounded_halt
  - bounded_incomplete
- current H2 objective-gap taxonomy proof (`objective_gap_state = "substituted"`)
  on the committed `0.114.0` assisted preview
- bounded/local theorem-backed preservation on the current assisted bridge
  surface
- primary repair targets plus source-labeled residual stop findings in the
  bounded corrective pass

This is why the repo treats OpenAI assisted as the richest OpenAI-side humane
support surface while still keeping both OpenAI modes firmly experimental, and
why OpenAI native remains the weakest runtime surface.

### 8.4 What official docs suggest is coming

OpenAI's public direction is different from Anthropic and Google.

The public docs do not currently promise a Claude/Gemini-style native hook
lifecycle.

What they do say:

- App Server is the first-class integration surface moving forward
- the TUI is planned to be refactored to use App Server as well
- the SDK footprint is expanding
- Codex app and automation surfaces are broadening
- App Server docs now expose command approvals, file-change approvals, and
  richer command-scoped approval context such as `additionalPermissions`,
  `grantRoot`, and `networkApprovalContext`
- the generated `codex-cli 0.114.0` App Server schema is useful wire-truth for
  `turn/completed`, but the richer approval request names still have to be read
  from the official docs and live captures rather than that schema alone

So the official direction is:

- richer app / server / agent platform surfaces
- not necessarily richer native local hook points

That distinction matters for Cortex. OpenAI may continue to reward bridge-shaped
realization more than hook-native realization.

### 8.5 General limits to expect

- native OpenAI remains post-hoc by default unless the host adds richer early
  lifecycle events
- bridge logic will stay heavier here than on Claude or Gemini
- `0.114.0` improved protocol parity, and file-change approval blocking is now
  proven, but the current command approval family is still only partially
  observed on targeted prompts
- no standalone permissions approval request is currently documented or observed
  on the validated host surface
- `turn/completed` fallback is still observed on `0.114.0`, so the bridge still
  needs legacy completion fallback support
- native semantic lanes are not closed on any currently validated model surface
- the remaining assisted/openai polish is no longer broad bridge work; it is
  mostly exhausted apart from future proof-row or host/model changes
- App Server and Codex product surfaces are moving quickly, so version-specific
  revalidation remains mandatory

## 9. Current Hooks / Events By Vendor: Official vs Cortex-Used

| Vendor | Official current lifecycle we can point to | Cortex currently uses | Current deliberate non-use |
| --- | --- | --- | --- |
| Anthropic | `SessionStart`, `SessionEnd`, `PreToolUse`, `PostToolUse`, `Stop`, `SubagentStop`, `Notification`, `UserPromptSubmit` plus newer release-note events | `PreToolUse`, `PostToolUse`, `Stop` | startup/session-end/subagent/plugin surfaces |
| Gemini | `SessionStart`, `SessionEnd`, `BeforeAgent`, `AfterAgent`, `BeforeModel`, `AfterModel`, `BeforeToolSelection`, `BeforeTool`, `AfterTool`, `PreCompress`, `Notification` | `SessionStart`, `BeforeTool`, `AfterTool`, `BeforeAgent`, `AfterAgent` | model-selection, model-level, compression, notification, session-end |
| OpenAI | App Server requests/events rather than hook lifecycle | approval requests, command-complete, `turn/completed` with retained fallback, plus synthetic assisted `session_start` | no native startup hook, no native before-agent hook, no native after-agent hook |

## 10. What Is Already Integrated Into Kernel Truth, And What Is Not

Already strongly integrated:

- adapter normalization into canonical kernel events
- bridge rendering of kernel `stop_stage` / stuck / halt semantics
- bounded Gemini adapter-preservation theorem surfaces
- bounded OpenAI assisted adapter-preservation theorem surfaces
- bounded Claude native adapter-preservation theorem surfaces
- explicit native OpenAI de-scope from the current closed theorem-backed set
- current runtime realization status and watchlist tracking

Only partly integrated:

- cross-adapter common control quotient
- adapter preservation beyond the current closed theorem-backed set
- clean separation between bridge-shaped support and host-native realization for
  OpenAI

Not yet final:

- universal adapter-preservation closure beyond the current theorem-backed set
- adapter-facing policy/control boundary that is as mathematically explicit as
  the kernel's current best internal boundary

### 10.5 Where Adapters Sit In The Current Theorem Stack

Another agent should read the adapter layer through the theorem stack in
`docs/KERNEL_MATH_STATUS_DOSSIER.md`, not as an isolated runtime package.

- hard-fact sufficiency / verdict law:
  fixes the upstream stop/control meaning that adapters are supposed to preserve
- deficit soundness / canonicality:
  fixes the kernel-owned requirement/truth/challenge deficit content that
  adapters may render but must not invent
- memory sufficiency / bounded control law:
  fixes the transition/control posture that Gemini and OpenAI assisted bridge
  into deny / stop / correction / terminal classes
- projection conservativity:
  is the precondition for honest adapter theorems because it says witness-only
  variation should not change claim-bearing kernel meaning before bridges see it
- adapter preservation:
  is the direct theorem family for whether each shipped bridge preserves that
  kernel-owned meaning

So the current honest reading is:

- adapters are downstream of the first four theorem families
- adapter theorems are only as good as the kernel projection/control surfaces
  they preserve
- Gemini native, OpenAI assisted, and Claude native are now inside the current
  closed theorem-backed runtime set
- native OpenAI is explicitly outside that closed set on the current evidence
  base rather than ambiguously half-inside it

## 11. Current Limits Another Agent Should Expect

If another agent critiques this repo honestly, it should expect these limits:

- Claude is the least bridge-shaped runtime, but it is also thin at startup and
  cannot currently be treated as a rich hook-lifecycle host.
- Gemini is the best native humane-support runtime, but it is also the most
  operationally fragile and fastest-moving host surface.
- OpenAI native is still mostly a post-hoc audit path.
- OpenAI assisted is real product work, but it is still bridge-shaped
  realization over a weaker native host surface, and the latest user-like
  `0.114.0` comparison note did not show a reliable installed-path strict-close
  advantage over native.
- Adapter-preservation is closed for the current theorem-backed set, not as a
  universal result for every current or future runtime surface.
- Current runtime status claims are evidence-window claims, not timeless truths.

## 12. What Another Agent Should Critique First

A mathematically serious external reviewer should start with these questions:

1. Is the current adapter boundary honest, or are any bridges still carrying
   kernel-foreign meaning?
2. Does Gemini's richer native lifecycle justify additional kernel-facing
   surfaces, or would that be host-specific drift?
3. Is OpenAI assisted still a faithful realization layer, or has it become too
   bridge-authored?
4. Is native OpenAI correctly kept outside the current closed theorem-backed
   set on the present evidence base?
5. What adapter theorem or representation move would most reduce product-level
   ambiguity next without reopening already landed kernel phases?

## 13. Critique Checklist

If another agent is critiquing this dossier, it should answer:

- Which runtime today gives the cleanest truthful boundary?
- Which runtime today gives the strongest humane support?
- Which runtime today is most bridge-shaped?
- Which runtime today is explicitly outside the current closed theorem-backed
  set, and is that exclusion still honest?
- Which host surface is expanding fastest?
- Which current repo assumptions rely on vendor behavior that could plausibly
  shift soon?
- Which missing theorem or missing representation boundary matters more than
  another local bridge tweak?

## 14. Full Source Snapshot

What follows is the full live adapter code snapshot, organized by file.

### `cortex/adapters.py`

````python
from __future__ import annotations

import importlib
import logging
import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Protocol

from .stop_payload import parse_stop_fields_json

logger = logging.getLogger(__name__)


@dataclass(slots=True)
class NormalizedEvent:
    name: str
    payload: dict[str, Any]


class EventAdapter(Protocol):
    def normalize(self, event_name: str, payload: Mapping[str, Any] | None = None) -> NormalizedEvent: ...


CANONICAL_EVENT_ALIASES = {
    "session_start": "session_start",
    "sessionstart": "session_start",
    "session_marker": "session_marker",
    "sessionmarker": "session_marker",
    "pre_tool_use": "pre_tool_use",
    "pretooluse": "pre_tool_use",
    "post_tool_use": "post_tool_use",
    "posttooluse": "post_tool_use",
    "stop": "stop",
}


class GenericAdapter:
    EVENT_ALIASES = CANONICAL_EVENT_ALIASES

    def normalize(self, event_name: str, payload: Mapping[str, Any] | None = None) -> NormalizedEvent:
        name = _normalize_event_name(event_name, self.EVENT_ALIASES)
        data = dict(payload) if isinstance(payload, Mapping) else {}
        return NormalizedEvent(name=name, payload=data)


class ClaudeAdapter:
    EVENT_ALIASES = CANONICAL_EVENT_ALIASES

    def normalize(self, event_name: str, payload: Mapping[str, Any] | None = None) -> NormalizedEvent:
        name = _normalize_event_name(event_name, self.EVENT_ALIASES)
        data = dict(payload) if isinstance(payload, Mapping) else {}
        data = _normalize_claude_payload(data)
        message = data.get("last_assistant_message")
        if isinstance(message, str):
            rewritten = _rewrite_legacy_trailer_markers(message)
            if name == "stop":
                stop_fields, passthrough = _normalize_claude_stop_fields(rewritten)
                if isinstance(stop_fields, dict):
                    data["stop_fields"] = stop_fields
                data["last_assistant_message"] = passthrough
            else:
                data["last_assistant_message"] = rewritten
        return NormalizedEvent(name=name, payload=data)


GEMINI_EVENT_ALIASES = {
    **CANONICAL_EVENT_ALIASES,
    "SessionStart": "session_start",
    "BeforeTool": "pre_tool_use",
    "AfterTool": "post_tool_use",
    "AfterAgent": "stop",
    "SessionEnd": "session_end",
    "BeforeAgent": "before_agent",
    "BeforeModel": "before_model",
    "AfterModel": "after_model",
    "BeforeToolSelection": "before_tool_selection",
    "Notification": "notification",
    "PreCompress": "pre_compress",
    "sessionstart": "session_start",
    "beforetool": "pre_tool_use",
    "aftertool": "post_tool_use",
    "afteragent": "stop",
}


class GeminiAdapter:
    EVENT_ALIASES = GEMINI_EVENT_ALIASES

    def normalize(self, event_name: str, payload: Mapping[str, Any] | None = None) -> NormalizedEvent:
        name = _normalize_event_name(event_name, self.EVENT_ALIASES)
        data = dict(payload) if isinstance(payload, Mapping) else {}
        _normalize_session_id(data)
        if name in {"pre_tool_use", "post_tool_use"}:
            _normalize_tool_name(data, candidate_keys=("tool_name",))
        if name == "post_tool_use":
            _normalize_gemini_status(data)
        if name == "stop":
            prompt_response = data.get("prompt_response")
            if not isinstance(prompt_response, str):
                if "prompt_response" not in data:
                    logger.warning("Gemini AfterAgent payload missing prompt_response; using empty string fallback.")
                else:
                    logger.warning(
                        "Gemini AfterAgent prompt_response is not a string (%s); using empty string fallback.",
                        type(prompt_response).__name__,
                    )
                prompt_response = ""
            stop_fields, passthrough, parse_error = _normalize_gemini_stop_fields(prompt_response)
            if isinstance(stop_fields, dict):
                data["stop_fields"] = stop_fields
            else:
                data.pop("stop_fields", None)
            if parse_error:
                data["stop_fields_parse_error"] = parse_error
            data["last_assistant_message"] = passthrough
        return NormalizedEvent(name=name, payload=data)


OPENAI_EVENT_ALIASES = {
    **CANONICAL_EVENT_ALIASES,
    "item/commandexecution/requestapproval": "pre_tool_use",
    "item/commandExecution/requestApproval": "pre_tool_use",
    "command_execution_request_approval": "pre_tool_use",
    "item/filechange/requestapproval": "pre_tool_use",
    "item/fileChange/requestApproval": "pre_tool_use",
    "file_change_request_approval": "pre_tool_use",
    "item/commandexecution/completed": "post_tool_use",
    "item/commandExecution/completed": "post_tool_use",
    "command_execution_completed": "post_tool_use",
    "turn/completed": "stop",
    "turn_completed": "stop",
}


class OpenAIAdapter:
    EVENT_ALIASES = OPENAI_EVENT_ALIASES

    def normalize(self, event_name: str, payload: Mapping[str, Any] | None = None) -> NormalizedEvent:
        name = _normalize_event_name(event_name, self.EVENT_ALIASES)
        data = dict(payload) if isinstance(payload, Mapping) else {}
        _normalize_session_id(data)
        if name in {"pre_tool_use", "post_tool_use"}:
            _normalize_tool_name(data, candidate_keys=("tool_name", "command", "tool", "action"))
        if name == "stop":
            final_text = data.get("final_text")
            if isinstance(final_text, str) and "last_assistant_message" not in data:
                data["last_assistant_message"] = final_text
            if "stop_fields" in data and isinstance(data.get("stop_fields"), Mapping):
                data["stop_fields"] = dict(data["stop_fields"])
        return NormalizedEvent(name=name, payload=data)


def load_adapter(adapter_path: str) -> EventAdapter:
    module_name, class_name = _split_adapter_path(adapter_path)
    try:
        module = importlib.import_module(module_name)
    except Exception as exc:  # noqa: BLE001
        raise ValueError(f"Failed to import adapter module '{module_name}': {exc}") from exc
    adapter_cls = getattr(module, class_name, None)
    if adapter_cls is None:
        raise ValueError(f"Adapter class '{class_name}' not found in module '{module_name}'.")
    try:
        adapter = adapter_cls()
    except Exception as exc:  # noqa: BLE001
        raise ValueError(f"Failed to instantiate adapter '{module_name}:{class_name}': {exc}") from exc
    if not callable(getattr(adapter, "normalize", None)):
        raise TypeError(
            f"Adapter '{module_name}:{class_name}' must define callable normalize(event_name, payload)."
        )
    return adapter


def _split_adapter_path(adapter_path: str) -> tuple[str, str]:
    token = str(adapter_path or "").strip()
    if not token:
        raise ValueError(
            "runtime.adapter is required. Set [runtime].adapter = \"module.path:ClassName\" in cortex.toml."
        )
    if ":" not in token:
        raise ValueError(
            f"Invalid runtime.adapter '{token}'. Expected format 'module.path:ClassName'."
        )
    module_name, class_name = token.split(":", 1)
    module_name = module_name.strip()
    class_name = class_name.strip()
    module_name = _ADAPTER_PATH_ALIASES.get(module_name, module_name)
    if not module_name or not class_name:
        raise ValueError(
            f"Invalid runtime.adapter '{token}'. Expected format 'module.path:ClassName'."
        )
    return module_name, class_name


def _normalize_event_name(event_name: str, aliases: dict[str, str]) -> str:
    raw = str(event_name or "").strip()
    if raw in aliases:
        return aliases[raw]
    token = raw.lower().replace("-", "_")
    return aliases.get(token) or aliases.get(token.replace("_", "")) or token


def _normalize_claude_payload(payload: dict[str, Any]) -> dict[str, Any]:
    _normalize_tool_name(payload, candidate_keys=("tool_name", "tool", "toolName", "action"))
    _normalize_session_id(payload)
    if "stop_fields" not in payload and "cortex_stop" in payload:
        payload["stop_fields"] = payload.get("cortex_stop")
    return payload


def _normalize_claude_stop_fields(message: str) -> tuple[dict[str, Any] | None, str]:
    parsed, _, _ = parse_stop_fields_json(message)
    passthrough = _strip_gemini_stop_markers(message)
    if isinstance(parsed, dict):
        stop_fields = {str(k): v for k, v in parsed.items()}
        if passthrough and not stop_fields.get("summary"):
            stop_fields["summary"] = passthrough
        return stop_fields, passthrough
    return None, passthrough or message.strip()


_ADAPTER_PATH_ALIASES = {
    "cortex.adapters.claude": "cortex.adapters",
    "cortex.adapters.generic": "cortex.adapters",
    "cortex.adapters.gemini": "cortex.adapters",
    "cortex.adapters.openai": "cortex.adapters",
}


def _normalize_session_id(payload: dict[str, Any]) -> None:
    raw_session_id = payload.get("session_id")
    if isinstance(raw_session_id, str):
        session_id = raw_session_id.strip()
        if session_id:
            payload["session_id"] = session_id
            return
    payload.pop("session_id", None)


def _normalize_tool_name(payload: dict[str, Any], *, candidate_keys: tuple[str, ...]) -> None:
    primary = payload.get("tool_name")
    if isinstance(primary, str) and primary.strip():
        payload["tool_name"] = primary.strip()
        return
    payload.pop("tool_name", None)
    for key in candidate_keys:
        val = payload.get(key)
        if isinstance(val, str) and val.strip():
            payload["tool_name"] = val.strip()
            return


def _normalize_gemini_status(payload: dict[str, Any]) -> None:
    status = payload.get("status")
    if isinstance(status, str) and status.strip():
        payload["status"] = status.strip().lower()
        return
    tool_response = payload.get("tool_response")
    if isinstance(tool_response, Mapping) and tool_response.get("error"):
        payload["status"] = "error"
        return
    payload["status"] = "ok"


def _normalize_gemini_stop_fields(prompt_response: str) -> tuple[dict[str, Any] | None, str, str]:
    parsed, marker_found, error = parse_stop_fields_json(prompt_response)
    passthrough = _strip_gemini_stop_markers(prompt_response)

    if isinstance(parsed, dict):
        stop_fields = {str(k): v for k, v in parsed.items()}
        if passthrough and not stop_fields.get("summary"):
            stop_fields["summary"] = passthrough
        return stop_fields, passthrough, ""

    return None, passthrough or prompt_response.strip(), str(error or "") if marker_found else ""


def _strip_gemini_stop_markers(text: str) -> str:
    cleaned = text
    fenced_patterns = (
        r"```(?:stop-fields|stop_fields)\s*\{.*?\}\s*```",
        r"```json\s*\{.*?\"challenge_coverage\".*?\}\s*```",
    )
    for pattern in fenced_patterns:
        cleaned = re.sub(pattern, "", cleaned, flags=re.DOTALL | re.IGNORECASE)
    marker = "STOP_FIELDS_JSON:"
    marker_idx = cleaned.rfind(marker)
    if marker_idx != -1:
        cleaned = cleaned[:marker_idx]
    return cleaned.strip()

def _rewrite_legacy_trailer_markers(message: str) -> str:
    return (
        message.replace("CORTEX_STOP_JSON:", "STOP_FIELDS_JSON:")
        .replace("```cortex-stop", "```stop-fields")
        .replace("```cortex_stop", "```stop_fields")
    )
````

### `cortex/hooks/_shared.py`

````python
from __future__ import annotations

import argparse
import json
import sys
from typing import Any

from cortex.core import CortexKernel

HOOK_SCHEMA_NATIVE = "native_hook_v1"
HOOK_SCHEMA_LEGACY = "legacy_json_v0"
_NATIVE_ALIAS = "".join(["cl", "aude_native_v1"])
_STOP_PRIORITY_PREFIXES = (
    "Structured stop payload is required",
    "Strict mode rejects Stop message-fallback payloads",
    "Truth claims reported gaps:",
    "Requirement audit reported gaps:",
    "Missing challenge coverage for categories:",
    "Challenge coverage '",
    "Stop attempt is highly similar to the previous failed Stop;",
)
_STOP_IGNORED_PREFIXES = ("Using ", "Truth claims note:", "Requirement audit note:")


def run_hook(
    *,
    hook_name: str,
    event_name: str,
    argv: list[str] | None = None,
) -> int:
    args = _parse_args(argv)
    try:
        if args.adapter is not None:
            raise ValueError(
                "--adapter is no longer supported. Configure [runtime].adapter in cortex.toml."
            )
        payload = _read_stdin_json()
        kernel = CortexKernel(root=args.root, config_path=args.config)
        result = kernel.dispatch(event_name, payload)
        print(json.dumps(_format_hook_output(hook_name=hook_name, result=result, schema_version=args.schema_version)))
        return 0
    except Exception as exc:  # noqa: BLE001
        print(json.dumps(_format_hook_error(hook_name=hook_name, error=str(exc), schema_version=args.schema_version)))
        return 1


def _read_stdin_json() -> dict[str, object]:
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Hook payload must be a JSON object")
    return data


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--root", default=".")
    parser.add_argument("--config")
    parser.add_argument("--adapter")
    parser.add_argument("--schema-version", default=HOOK_SCHEMA_LEGACY)
    args = parser.parse_args([] if argv is None else argv)
    args.schema_version = _normalize_schema_version(str(args.schema_version))
    return args


def _normalize_schema_version(raw: str) -> str:
    schema_version = str(raw or "").strip()
    if schema_version in {HOOK_SCHEMA_NATIVE, _NATIVE_ALIAS}:
        return HOOK_SCHEMA_NATIVE
    if schema_version == HOOK_SCHEMA_LEGACY:
        return HOOK_SCHEMA_LEGACY
    raise ValueError(
        "Unsupported --schema-version. Use one of: "
        f"{HOOK_SCHEMA_NATIVE}, {_NATIVE_ALIAS}, {HOOK_SCHEMA_LEGACY}"
    )


def _format_hook_output(*, hook_name: str, result: dict[str, Any], schema_version: str) -> dict[str, Any]:
    if schema_version == HOOK_SCHEMA_LEGACY:
        return result
    if hook_name == "PreToolUse":
        proceed = bool(result.get("proceed", True))
        decision = "allow" if proceed else "deny"
        output: dict[str, Any] = {
            "permissionDecision": decision,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": decision,
            },
        }
        if not proceed:
            output["hookSpecificOutput"]["permissionDecisionReason"] = _primary_reason(hook_name, result)
        return output
    if hook_name in {"PostToolUse", "Stop"}:
        if hook_name == "Stop" and _is_stuck_result(result):
            return {"continue": False, "stopReason": _primary_reason(hook_name, result)}
        if hook_name == "Stop" and _stop_stage(result) == "halt":
            return {"continue": False, "stopReason": _primary_reason(hook_name, result)}
        if bool(result.get("proceed", True)):
            return {}
        return {"decision": "block", "reason": _primary_reason(hook_name, result)}
    return result


def _format_hook_error(*, hook_name: str, error: str, schema_version: str) -> dict[str, Any]:
    if schema_version == HOOK_SCHEMA_LEGACY:
        return {"ok": False, "hook": hook_name, "error": error}
    if hook_name == "PreToolUse":
        return {
            "permissionDecision": "deny",
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": error,
            }
        }
    if hook_name in {"PostToolUse", "Stop"}:
        return {"decision": "block", "reason": error}
    return {"decision": "block", "reason": error}


def _primary_reason(hook_name: str, result: dict[str, Any]) -> str:
    if _is_stuck_result(result):
        return _stuck_reason(result)
    if hook_name == "Stop":
        stop_reason = _stop_reason(result)
        if stop_reason:
            return stop_reason
    warning = next((item for item in _warning_strings(result) if item), "")
    if warning:
        return warning
    if hook_name == "Stop":
        return "Cortex stop path blocked completion."
    if hook_name == "PostToolUse":
        return "Cortex post-tool gate blocked continuation."
    return "Cortex denied tool execution."


def _stop_reason(result: dict[str, Any]) -> str | None:
    objective_gap_reason = _objective_gap_priority_reason(result)
    if objective_gap_reason:
        return objective_gap_reason
    warnings = _warning_strings(result)
    warning = next((item for item in warnings if item.startswith(_STOP_PRIORITY_PREFIXES)), None)
    if warning:
        return warning
    return next((item for item in warnings if not item.startswith(_STOP_IGNORED_PREFIXES)), None)


def _objective_gap_priority_reason(result: dict[str, Any]) -> str:
    if _stop_stage(result) not in {"reorient", "halt"}:
        return ""
    return str(result.get("objective_gap_reason") or "").strip()


def _stop_stage(result: dict[str, Any]) -> str:
    return str(result.get("stop_stage") or "").strip().lower()


def _is_stuck_result(result: dict[str, Any]) -> bool:
    return bool(result.get("stuck_declared")) or str(result.get("feedback_mode") or "") == "stuck"


def _warning_strings(result: dict[str, Any]) -> list[str]:
    warnings = result.get("warnings")
    if not isinstance(warnings, list):
        return []
    return [str(raw_warning or "").strip() for raw_warning in warnings if str(raw_warning or "").strip()]


def _stuck_reason(result: dict[str, Any]) -> str:
    stuck = result.get("stuck_declaration")
    if isinstance(stuck, dict):
        check = str(stuck.get("check") or "").strip()
        obstacle = str(stuck.get("obstacle") or "").strip()
        if check and obstacle:
            return f"Cortex reported stuck on {check}: {obstacle}"
        if obstacle:
            return f"Cortex reported stuck: {obstacle}"
    return "Cortex reported stuck and could not complete the requested evidence boundary."
````

### `cortex/hooks/session_start.py`

````python
from __future__ import annotations

import sys

from ._shared import run_hook


def main(argv: list[str] | None = None) -> int:
    return run_hook(hook_name="SessionStart", event_name="session_start", argv=argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
````

### `cortex/hooks/pre_tool_use.py`

````python
from __future__ import annotations

import sys

from ._shared import run_hook


def main(argv: list[str] | None = None) -> int:
    return run_hook(hook_name="PreToolUse", event_name="pre_tool_use", argv=argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
````

### `cortex/hooks/post_tool_use.py`

````python
from __future__ import annotations

import sys

from ._shared import run_hook


def main(argv: list[str] | None = None) -> int:
    return run_hook(hook_name="PostToolUse", event_name="post_tool_use", argv=argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
````

### `cortex/hooks/stop.py`

````python
from __future__ import annotations

import sys

from ._shared import run_hook


def main(argv: list[str] | None = None) -> int:
    return run_hook(hook_name="Stop", event_name="stop", argv=argv)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
````

### `cortex_ops_cli/gemini_hooks.py`

````python
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from pathlib import Path
from typing import Any

from cortex.core import CortexKernel
from cortex.executive import get_base_executive_function

KERNEL_EVENT_NAMES = {"SessionStart", "BeforeTool", "AfterTool", "AfterAgent"}
RETRY_STOP_REASON = "Cortex stop path failed after retry. Manual review required."


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        payload = _read_payload()
        payload = _ensure_session_id(payload, event=args.event)
        if args.event == "SessionStart":
            payload = _session_start_kernel_payload(payload)
    except Exception as exc:  # noqa: BLE001
        print(f"[cortex] Gemini bridge error: {exc}", file=sys.stderr)
        return 1

    if args.event not in KERNEL_EVENT_NAMES:
        if args.event == "BeforeAgent":
            print(json.dumps(_before_agent_output(payload)))
            return 0
        print(json.dumps({}))
        return 0

    try:
        prior_retry_pending = False
        if args.event == "AfterAgent":
            prior_retry_pending = _session_has_pending_after_agent_retry(
                root=Path(args.root),
                db_path=args.db_path,
                session_id=str(payload.get("session_id") or "").strip(),
            )
        kernel = CortexKernel(root=args.root, config_path=args.config_path, db_path=args.db_path)
        result = kernel.dispatch(args.event, payload)
        print(
            json.dumps(
                _to_gemini_output(
                    event=args.event,
                    payload=payload,
                    result=result,
                    prior_retry_pending=prior_retry_pending,
                )
            )
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"[cortex] Gemini bridge error: {exc}", file=sys.stderr)
        return 1


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("event")
    parser.add_argument("--root", default=".")
    parser.add_argument("--config-path")
    parser.add_argument("--db-path")
    return parser.parse_args(argv)


def _read_payload() -> dict[str, Any]:
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("Gemini hook payload must be a JSON object")
    return data


def _to_gemini_output(
    *,
    event: str,
    payload: dict[str, Any],
    result: dict[str, Any],
    prior_retry_pending: bool = False,
) -> dict[str, Any]:
    warnings = [str(item).strip() for item in (result.get("warnings") or []) if str(item).strip()]
    repair_messages = _kernel_repair_target_messages(result)
    repair_brief = _repair_brief_message(repair_messages)
    if event == "SessionStart":
        return _session_start_output(result=result, warnings=warnings)
    proceed = bool(result.get("proceed", True))
    if event == "AfterAgent" and _is_stuck_result(result):
        reason = _stuck_reason(result, warnings=warnings)
        return _attach_advisories(
            {"continue": False, "stopReason": reason},
            warnings=warnings,
            primary=reason,
        )
    if event == "AfterAgent" and _needs_after_agent_retry(result, proceed=proceed):
        reason = _retry_reason_from_result(result, warnings=warnings)
        if _requires_session_stop(result):
            return _attach_advisories(
                {"continue": False, "stopReason": reason},
                warnings=warnings,
                primary=reason,
            )
        if bool(payload.get("stop_hook_active")) or prior_retry_pending:
            return _attach_advisories(
                {"continue": False, "stopReason": RETRY_STOP_REASON},
                warnings=warnings,
                primary=RETRY_STOP_REASON,
            )
        return _attach_advisories(
            {"decision": "deny", "reason": reason},
            warnings=warnings,
            primary=reason,
            repair_brief=repair_brief,
            repair_messages=repair_messages,
        )
    if not proceed:
        reason = _primary_reason(event=event, warnings=warnings, result=result)
        return _attach_advisories({"decision": "deny", "reason": reason}, warnings=warnings, primary=reason)
    if warnings:
        return {"systemMessage": _warnings_message(warnings)}
    return {}


def _before_agent_output(payload: dict[str, Any]) -> dict[str, Any]:
    _part_a, part_b = get_base_executive_function()
    if _payload_already_contains_anchor(payload, part_b):
        return {}
    return {"hookSpecificOutput": {"additionalContext": part_b}}


def _payload_already_contains_anchor(payload: dict[str, Any], anchor: str) -> bool:
    if not anchor:
        return False
    candidates = [payload.get("prompt"), payload.get("message"), payload.get("input")]
    for candidate in candidates:
        if isinstance(candidate, str) and anchor in candidate:
            return True
    return False


def _session_start_output(*, result: dict[str, Any], warnings: list[str]) -> dict[str, Any]:
    response: dict[str, Any] = {}
    additional_parts: list[str] = []
    completion_preview = str(result.get("completion_preview") or "").strip()
    if completion_preview:
        additional_parts.append(completion_preview)
    raw_blocks = result.get("context_blocks")
    context_blocks: list[str] = []
    if isinstance(raw_blocks, list):
        context_blocks = [str(item).strip() for item in raw_blocks if isinstance(item, str) and item.strip()]
    additional_parts.extend(context_blocks)
    if additional_parts:
        response["hookSpecificOutput"] = {"additionalContext": "\n\n".join(additional_parts)}
    if warnings:
        response["systemMessage"] = _warnings_message(warnings)
    return response


def _session_start_kernel_payload(payload: dict[str, Any]) -> dict[str, Any]:
    updated = dict(payload)
    updated.setdefault("runtime_mode", "gemini_native")
    updated.setdefault("stop_trailer_marker", "STOP_FIELDS_JSON")
    return updated


def _requires_session_stop(result: dict[str, Any]) -> bool:
    if _is_stuck_result(result):
        return True
    if _stop_stage(result) == "halt":
        return True
    invariant_report = result.get("invariant_report")
    if isinstance(invariant_report, dict) and invariant_report.get("ok") is False:
        return True
    return False


def _is_stuck_result(result: dict[str, Any]) -> bool:
    return bool(result.get("stuck_declared")) or str(result.get("feedback_mode") or "") == "stuck"


def _needs_after_agent_retry(result: dict[str, Any], *, proceed: bool) -> bool:
    if _stop_stage(result) in {"repair", "reorient", "halt"}:
        return True
    if not proceed:
        return True
    if bool(result.get("structured_stop_violation")):
        return True
    if bool(result.get("challenge_coverage_missing")):
        return True
    if bool(result.get("requirements_gate_gap")):
        return True
    challenge_report = result.get("challenge_report")
    if isinstance(challenge_report, dict) and challenge_report.get("ok") is False:
        return True
    return False


def _retry_reason_from_result(result: dict[str, Any], *, warnings: list[str]) -> str:
    objective_gap_reason = _objective_gap_priority_reason(result)
    if objective_gap_reason:
        return objective_gap_reason
    if bool(result.get("structured_stop_violation")):
        return "Structured stop fields are required. Include STOP_FIELDS_JSON in the final response."
    challenge_report = result.get("challenge_report")
    if isinstance(challenge_report, dict) and isinstance(challenge_report.get("missing_categories"), list):
        missing = [str(item).strip() for item in challenge_report["missing_categories"] if str(item).strip()]
        if missing:
            return "Missing challenge coverage for: " + ", ".join(missing)
    if bool(result.get("challenge_coverage_missing")):
        return "Missing challenge_coverage in stop fields. Include all active challenge categories."
    if bool(result.get("requirements_gate_gap")):
        requirement_report = result.get("requirement_audit_report")
        if isinstance(requirement_report, dict):
            req_errors = [str(item).strip() for item in (requirement_report.get("errors") or []) if str(item).strip()]
            if req_errors:
                return "Requirement evidence gaps: " + "; ".join(req_errors[:2])
        truth_claims_report = result.get("truth_claims_report")
        if isinstance(truth_claims_report, dict):
            truth_errors = [str(item).strip() for item in (truth_claims_report.get("errors") or []) if str(item).strip()]
            if truth_errors:
                return "Truth-claim evidence gaps: " + "; ".join(truth_errors[:2])
    if warnings:
        return warnings[0]
    if bool(result.get("requirements_gate_gap")):
        return "Requirement/truth claims are incomplete or unverified. Provide explicit evidence in stop fields."
    return "Cortex stop path failed."


def _objective_gap_priority_reason(result: dict[str, Any]) -> str:
    if _stop_stage(result) not in {"reorient", "halt"}:
        return ""
    return str(result.get("objective_gap_reason") or "").strip()


def _stuck_reason(result: dict[str, Any], *, warnings: list[str]) -> str:
    stuck = result.get("stuck_declaration")
    if isinstance(stuck, dict):
        check = str(stuck.get("check") or "").strip()
        obstacle = str(stuck.get("obstacle") or "").strip()
        if check and obstacle:
            return f"Cortex reported stuck on {check}: {obstacle}"
        if obstacle:
            return f"Cortex reported stuck: {obstacle}"
    if warnings:
        return warnings[0]
    return "Cortex reported stuck and could not complete the requested evidence boundary."


def _primary_reason(*, event: str, warnings: list[str], result: dict[str, Any]) -> str:
    if warnings:
        return warnings[0]
    if event == "AfterAgent":
        return "Cortex stop path failed."
    if event == "BeforeTool":
        return "Cortex blocked this tool invocation."
    return f"Cortex denied {event}."


def _warnings_message(warnings: list[str]) -> str:
    return "\n".join(f"[cortex] {warning}" for warning in warnings)


def _kernel_repair_target_messages(result: dict[str, Any], *, limit: int = 2) -> list[str]:
    raw_targets = result.get("repair_targets")
    if not isinstance(raw_targets, list):
        return []
    messages: list[str] = []
    seen: set[str] = set()
    for raw_target in raw_targets:
        if isinstance(raw_target, dict):
            token = str(raw_target.get("message") or "").strip()
        else:
            token = str(raw_target).strip()
        if not token or token in seen:
            continue
        seen.add(token)
        messages.append(token)
        if len(messages) >= limit:
            break
    return messages


def _repair_brief_message(repair_messages: list[str]) -> str:
    if not repair_messages:
        return ""
    if len(repair_messages) == 1:
        return f"[cortex] Repair focus: {repair_messages[0]}"
    lines = ["[cortex] Repair focus:"]
    lines.extend(f"[cortex] - {message}" for message in repair_messages)
    return "\n".join(lines)


def _attach_advisories(
    response: dict[str, Any],
    *,
    warnings: list[str],
    primary: str,
    repair_brief: str = "",
    repair_messages: list[str] | None = None,
) -> dict[str, Any]:
    repair_tokens = set(repair_messages or [])
    additional = [warning for warning in warnings if warning and warning != primary and warning not in repair_tokens]
    advisory_sections: list[str] = []
    if repair_brief:
        advisory_sections.append(repair_brief)
    if additional:
        advisory_sections.append(_warnings_message(additional))
    if advisory_sections:
        response["systemMessage"] = "\n".join(advisory_sections)
    return response


def _session_has_pending_after_agent_retry(*, root: Path, db_path: str | None, session_id: str) -> bool:
    if not session_id:
        return False
    db_file = Path(db_path) if db_path else (root / ".cortex" / "cortex.db")
    if not db_file.exists():
        return False
    try:
        with sqlite3.connect(db_file) as conn:
            row = conn.execute(
                "SELECT metadata_json FROM sessions WHERE session_id = ? LIMIT 1",
                (session_id,),
            ).fetchone()
    except sqlite3.Error:
        return False
    if not row or not row[0]:
        return False
    try:
        metadata = json.loads(str(row[0]))
    except (json.JSONDecodeError, TypeError, ValueError):
        return False
    if not isinstance(metadata, dict) or str(metadata.get("hook") or "") != "Stop":
        return False
    if bool(metadata.get("stuck_declared")) or str(metadata.get("feedback_mode") or "") == "stuck":
        return False
    stage = str(metadata.get("stop_stage") or "").strip().lower()
    if stage:
        return stage in {"repair", "reorient", "halt"}
    challenge_ok = metadata.get("challenge_ok")
    return (
        bool(metadata.get("structured_stop_violation"))
        or bool(metadata.get("challenge_coverage_missing"))
        or bool(metadata.get("requirements_gate_gap"))
        or challenge_ok is False
    )


def _stop_stage(result: dict[str, Any]) -> str:
    return str(result.get("stop_stage") or "").strip().lower()


def _ensure_session_id(payload: dict[str, Any], *, event: str) -> dict[str, Any]:
    data = dict(payload)
    session_id = str(data.get("session_id") or "").strip()
    if session_id:
        data["session_id"] = session_id
        return data
    basis = "|".join(
        (
            event,
            str(data.get("transcript_path") or ""),
            str(data.get("cwd") or ""),
            str(data.get("hook_event_name") or ""),
        )
    )
    fallback = "gemini-fallback-" + hashlib.sha1(basis.encode("utf-8")).hexdigest()[:12]
    data["session_id"] = fallback
    print(
        f"[cortex] warning: Gemini payload missing session_id for {event}; using {fallback}.",
        file=sys.stderr,
    )
    return data


if __name__ == "__main__":
    raise SystemExit(main())
````

### `cortex_ops_cli/_openai_bridge_protocol.py`

````python
from __future__ import annotations

import json
import select
import subprocess
import time
from pathlib import Path
from typing import Any, Callable

COMMAND_APPROVAL_METHOD = "item/commandExecution/requestApproval"
FILE_CHANGE_APPROVAL_METHOD = "item/fileChange/requestApproval"
NOTIFICATION_ITEM_COMPLETED = "item/completed"
NOTIFICATION_TURN_COMPLETED = "turn/completed"
NOTIFICATION_TASK_COMPLETE = "codex/event/task_complete"
NOTIFICATION_THREAD_STATUS_CHANGED = "thread/status/changed"
DEFAULT_APPROVAL_POLICY_CANDIDATES = ("untrusted", "unlessTrusted", "on-request")
COMMAND_APPROVAL_DECISIONS = {"accept", "acceptForSession", "decline", "cancel"}
FILE_CHANGE_APPROVAL_DECISIONS = {"accept", "acceptForSession", "decline", "cancel"}
COMMAND_APPROVAL_OBJECT_KEYS = {"acceptWithExecpolicyAmendment", "applyNetworkPolicyAmendment"}
ApprovalTransport = str | dict[str, Any]


class BridgeError(RuntimeError):
    pass


class AppServerClient:
    def __init__(self, *, codex_bin: str, cwd: Path, timeout_seconds: float) -> None:
        cmd = [codex_bin, "app-server", "--listen", "stdio://"]
        self.proc = subprocess.Popen(
            cmd,
            cwd=str(cwd),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
        )
        self.timeout_seconds = timeout_seconds
        self._next_request_id = 1
        self._pending_messages: list[dict[str, Any]] = []

    def close(self) -> None:
        if self.proc.poll() is not None:
            return
        try:
            self.proc.terminate()
            self.proc.wait(timeout=1.0)
        except Exception:
            self.proc.kill()
            self.proc.wait(timeout=1.0)

    def _write(self, payload: dict[str, Any]) -> None:
        if self.proc.stdin is None:
            raise BridgeError("codex app-server stdin unavailable")
        self.proc.stdin.write(json.dumps(payload) + "\n")
        self.proc.stdin.flush()

    def _read_line(self, timeout_seconds: float) -> str:
        if self.proc.stdout is None:
            raise BridgeError("codex app-server stdout unavailable")
        fd = self.proc.stdout.fileno()
        ready, _, _ = select.select([fd], [], [], timeout_seconds)
        if not ready:
            raise BridgeError("Timed out waiting for codex app-server response")
        line = self.proc.stdout.readline()
        if not line:
            stderr = ""
            if self.proc.stderr is not None:
                try:
                    stderr = self.proc.stderr.read().strip()
                except Exception:
                    stderr = ""
            raise BridgeError(f"codex app-server closed stdout. stderr={stderr[:4000]}")
        return line

    def _read_message(self, timeout_seconds: float, *, allow_pending: bool = True) -> dict[str, Any]:
        if allow_pending and self._pending_messages:
            return self._pending_messages.pop(0)
        line = self._read_line(timeout_seconds)
        try:
            decoded = json.loads(line)
        except json.JSONDecodeError as exc:
            raise BridgeError(f"Invalid JSON-RPC payload from app-server: {exc}") from exc
        if not isinstance(decoded, dict):
            raise BridgeError("Invalid JSON-RPC payload from app-server: expected object")
        return decoded

    def _pop_pending_response(self, request_id: int) -> dict[str, Any] | None:
        for idx, msg in enumerate(self._pending_messages):
            if msg.get("id") == request_id and ("result" in msg or "error" in msg):
                return self._pending_messages.pop(idx)
        return None

    def request(
        self,
        method: str,
        params: dict[str, Any] | None = None,
        *,
        timeout_seconds: float | None = None,
    ) -> Any:
        request_id = self._next_request_id
        self._next_request_id += 1
        self._write({"id": request_id, "method": method, "params": params or {}})
        deadline = time.time() + (self.timeout_seconds if timeout_seconds is None else timeout_seconds)
        while True:
            pending_response = self._pop_pending_response(request_id)
            if pending_response is not None:
                if "error" in pending_response:
                    raise BridgeError(f"JSON-RPC {method} failed: {pending_response['error']}")
                return pending_response.get("result")

            remaining = deadline - time.time()
            if remaining <= 0:
                raise BridgeError(f"Timed out waiting for JSON-RPC response to {method}")

            msg = self._read_message(max(0.01, remaining), allow_pending=False)
            if msg.get("id") == request_id and ("result" in msg or "error" in msg):
                if "error" in msg:
                    raise BridgeError(f"JSON-RPC {method} failed: {msg['error']}")
                return msg.get("result")
            self._pending_messages.append(msg)

    def send_notification(self, method: str, params: dict[str, Any] | None = None) -> None:
        self._write({"method": method, "params": params or {}})

    def send_server_request_result(self, request_id: Any, result: dict[str, Any]) -> None:
        self._write({"id": request_id, "result": result})

    def next_message(self, *, timeout_seconds: float | None = None) -> dict[str, Any]:
        return self._read_message(self.timeout_seconds if timeout_seconds is None else timeout_seconds)


class BridgeRunResult(dict):
    pass


def _approval_result_for_method(
    *,
    method: str,
    params: dict[str, Any],
    approval_transport: ApprovalTransport,
) -> tuple[dict[str, Any], Any]:
    if isinstance(approval_transport, str):
        allowed = COMMAND_APPROVAL_DECISIONS if method == COMMAND_APPROVAL_METHOD else FILE_CHANGE_APPROVAL_DECISIONS
        decision = approval_transport if approval_transport in allowed else "decline"
        return {"decision": decision}, decision

    if (
        method == COMMAND_APPROVAL_METHOD
        and isinstance(approval_transport, dict)
        and len(approval_transport) == 1
        and next(iter(approval_transport.keys())) in COMMAND_APPROVAL_OBJECT_KEYS
        and isinstance(next(iter(approval_transport.values())), dict)
    ):
        decision = dict(approval_transport)
        return {"decision": decision}, decision

    return {"decision": "decline"}, "decline"


def classify_command_surface(
    *,
    command_items: list[dict[str, Any]],
    approval_requests: list[dict[str, Any]],
) -> dict[str, Any]:
    approved_item_ids = {
        str(item.get("item_id") or "").strip()
        for item in approval_requests
        if isinstance(item, dict) and str(item.get("method")) == COMMAND_APPROVAL_METHOD
    }
    approved_item_ids.discard("")
    command_item_ids = {
        str(item.get("item_id") or "").strip()
        for item in command_items
        if isinstance(item, dict)
    }
    command_item_ids.discard("")

    with_approval = sorted(command_item_ids & approved_item_ids)
    without_approval = sorted(command_item_ids - approved_item_ids)
    declined_item_ids = {
        str(item.get("item_id") or "").strip()
        for item in approval_requests
        if isinstance(item, dict)
        and str(item.get("method")) == COMMAND_APPROVAL_METHOD
        and str(item.get("decision")) == "decline"
    }
    declined_item_ids.discard("")

    nonblocking_declines: list[str] = []
    for item in command_items:
        if not isinstance(item, dict):
            continue
        item_id = str(item.get("item_id") or "").strip()
        if item_id not in declined_item_ids:
            continue
        status = str(item.get("status") or "").strip().lower()
        has_exec_payload = item.get("exit_code") is not None or bool(
            str(item.get("aggregated_output") or "").strip()
        )
        if status != "declined" or has_exec_payload:
            nonblocking_declines.append(item_id or "<missing_item_id>")

    return {
        "command_item_ids": sorted(command_item_ids),
        "approved_item_ids": sorted(approved_item_ids),
        "command_items_with_approval": with_approval,
        "command_items_without_approval": without_approval,
        "declined_item_ids": sorted(declined_item_ids),
        "nonblocking_declines": sorted(set(nonblocking_declines)),
    }


def initialize_app_server(*, client: AppServerClient) -> None:
    init_result = client.request(
        "initialize",
        {
            "clientInfo": {
                "name": "cortex-openai-bridge",
                "title": "Cortex OpenAI Bridge",
                "version": "1.0.0",
            },
            "capabilities": {
                "experimentalApi": False,
                "optOutNotificationMethods": [],
            },
        },
    )
    if not isinstance(init_result, dict):
        raise BridgeError("initialize did not return a JSON object")
    client.send_notification("initialized", {})


def is_policy_compat_error(exc: BridgeError) -> bool:
    message = str(exc).lower()
    return (
        "approvalpolicy" in message
        or "askforapproval" in message
        or "unknown variant" in message
        or "invalid type" in message
        or "invalid value" in message
        or "unlesstrusted" in message
    )


def start_thread_with_policy_fallback(
    *,
    client: AppServerClient,
    cwd: Path,
    model: str | None,
    approval_policy_candidates: tuple[str, ...] = DEFAULT_APPROVAL_POLICY_CANDIDATES,
) -> tuple[dict[str, Any], str]:
    if not approval_policy_candidates:
        raise BridgeError("No approval policy candidates configured.")

    last_error: BridgeError | None = None
    for idx, policy in enumerate(approval_policy_candidates):
        params: dict[str, Any] = {
            "cwd": str(cwd),
            "approvalPolicy": policy,
            "sandbox": "workspace-write",
        }
        if model:
            params["model"] = model
        try:
            result = client.request("thread/start", params)
            if not isinstance(result, dict):
                raise BridgeError("thread/start did not return a JSON object")
            return result, policy
        except BridgeError as exc:
            last_error = exc
            if idx < len(approval_policy_candidates) - 1 and is_policy_compat_error(exc):
                continue
            raise

    if last_error is not None:
        raise last_error
    raise BridgeError("thread/start failed: no approval policy candidate succeeded")


def _bridge_turn_result(
    *,
    thread_id: str,
    turn_id: str,
    approval_policy_used: str,
    approval_policy_candidates: tuple[str, ...],
    final_text: str,
    approval_requests: list[dict[str, Any]],
    command_completion_items: list[dict[str, Any]],
    file_change_completion_items: list[dict[str, Any]],
    coverage_gaps: list[str],
    task_complete_fallback_count: int,
    duplicate_turn_completed_count: int,
    elapsed_seconds: float,
) -> BridgeRunResult:
    return BridgeRunResult(
        {
            "ok": True,
            "thread_id": thread_id,
            "turn_id": turn_id,
            "approval_policy_used": approval_policy_used,
            "approval_policy_candidates": list(approval_policy_candidates),
            "text": final_text,
            "response_present": bool(final_text.strip()),
            "approval_requests": approval_requests,
            "command_completion_items": command_completion_items,
            "file_change_completion_items": file_change_completion_items,
            "command_surface": classify_command_surface(
                command_items=command_completion_items,
                approval_requests=approval_requests,
            ),
            "coverage_gaps": sorted(set(coverage_gaps)),
            "task_complete_fallback_used": bool(task_complete_fallback_count),
            "task_complete_fallback_count": task_complete_fallback_count,
            "duplicate_turn_completed_count": duplicate_turn_completed_count,
            "elapsed_seconds": elapsed_seconds,
        }
    )


def open_session(
    *,
    codex_bin: str,
    cwd: Path,
    model: str | None,
    timeout_seconds: float,
    approval_policy_candidates: tuple[str, ...] = DEFAULT_APPROVAL_POLICY_CANDIDATES,
    client_cls: type[AppServerClient] = AppServerClient,
) -> tuple[AppServerClient, str, str]:
    client = client_cls(codex_bin=codex_bin, cwd=cwd, timeout_seconds=timeout_seconds)
    try:
        initialize_app_server(client=client)
        thread_result, approval_policy_used = start_thread_with_policy_fallback(
            client=client,
            cwd=cwd,
            model=model,
            approval_policy_candidates=approval_policy_candidates,
        )
        thread_id = str(((thread_result or {}).get("thread") or {}).get("id") or "").strip()
        if not thread_id:
            raise BridgeError("thread/start did not return thread.id")
        return client, thread_id, approval_policy_used
    except Exception:
        client.close()
        raise


def execute_thread_turn(
    *,
    client: AppServerClient,
    thread_id: str,
    cwd: Path,
    prompt: str,
    approval_policy_used: str,
    approval_policy_candidates: tuple[str, ...] = DEFAULT_APPROVAL_POLICY_CANDIDATES,
    approval_handler: Callable[[str, dict[str, Any]], tuple[ApprovalTransport, dict[str, Any]]],
) -> BridgeRunResult:
    start_time = time.time()
    turn_result = client.request(
        "turn/start",
        {
            "threadId": thread_id,
            "input": [{"type": "text", "text": prompt, "textElements": []}],
            "cwd": str(cwd),
        },
    )
    turn_id = str(((turn_result or {}).get("turn") or {}).get("id") or "").strip()
    if not turn_id:
        raise BridgeError("turn/start did not return turn.id")

    final_agent_messages: dict[str, str] = {}
    completed_turns: set[str] = set()
    duplicate_turn_completed_count = 0
    command_completion_items: list[dict[str, Any]] = []
    file_change_completion_items: list[dict[str, Any]] = []
    approval_requests: list[dict[str, Any]] = []
    coverage_gaps: list[str] = []
    task_complete_turns: set[str] = set()
    task_complete_last_messages: dict[str, str] = {}
    task_complete_fallback_count = 0

    while True:
        msg = client.next_message()
        method = str(msg.get("method") or "")

        if method and "id" in msg and "result" not in msg and "error" not in msg:
            request_id = msg.get("id")
            params = msg.get("params") if isinstance(msg.get("params"), dict) else {}
            if method in {COMMAND_APPROVAL_METHOD, FILE_CHANGE_APPROVAL_METHOD}:
                approval_transport, metadata = approval_handler(method, params)
                result_payload, recorded_decision = _approval_result_for_method(
                    method=method,
                    params=params,
                    approval_transport=approval_transport,
                )
                approval_requests.append(
                    {
                        "method": method,
                        "approval_id": str(params.get("approvalId") or ""),
                        "item_id": str(params.get("itemId") or ""),
                        "command": str(params.get("command") or ""),
                        "cwd": str(params.get("cwd") or ""),
                        "reason": str(params.get("reason") or ""),
                        "network_approval_context_present": isinstance(
                            params.get("networkApprovalContext"), dict
                        ),
                        "additional_permissions_present": bool(params.get("additionalPermissions")),
                        "proposed_execpolicy_amendment_present": bool(
                            params.get("proposedExecpolicyAmendment")
                        ),
                        "proposed_network_policy_amendments_present": bool(
                            params.get("proposedNetworkPolicyAmendments")
                        ),
                        "grant_root": str(params.get("grantRoot") or ""),
                        "decision": recorded_decision,
                        "metadata": metadata,
                    }
                )
                client.send_server_request_result(request_id, result_payload)
                continue
            coverage_gaps.append(f"unhandled_server_request:{method}")
            client.send_server_request_result(request_id, {"decision": "decline"})
            continue

        if not method:
            continue

        params = msg.get("params") if isinstance(msg.get("params"), dict) else {}
        if method == NOTIFICATION_ITEM_COMPLETED:
            item = params.get("item") if isinstance(params.get("item"), dict) else {}
            item_type = str(item.get("type") or "")
            item_turn_id = str(params.get("turnId") or "")
            if item_type == "agentMessage" and item_turn_id:
                final_agent_messages[item_turn_id] = str(item.get("text") or "")
            if item_type == "commandExecution":
                command_completion_items.append(
                    {
                        "item_id": str(item.get("id") or ""),
                        "turn_id": item_turn_id,
                        "status": str(item.get("status") or ""),
                        "exit_code": item.get("exitCode"),
                        "aggregated_output": item.get("aggregatedOutput"),
                        "command": str(item.get("command") or ""),
                        "cwd": str(item.get("cwd") or ""),
                    }
                )
            if item_type == "fileChange":
                file_change_completion_items.append(
                    {
                        "item_id": str(item.get("id") or ""),
                        "turn_id": item_turn_id,
                        "status": str(item.get("status") or ""),
                    }
                )
            continue

        if method == NOTIFICATION_TURN_COMPLETED:
            notification_turn = params.get("turn") if isinstance(params.get("turn"), dict) else {}
            completed_turn_id = str(notification_turn.get("id") or "")
            if not completed_turn_id:
                coverage_gaps.append("turn_completed_missing_turn_id")
                continue
            if completed_turn_id in completed_turns:
                duplicate_turn_completed_count += 1
                continue
            completed_turns.add(completed_turn_id)
            if completed_turn_id != turn_id:
                continue

            final_text = str(final_agent_messages.get(turn_id, "") or "")
            elapsed_seconds = round(time.time() - start_time, 6)
            return _bridge_turn_result(
                thread_id=thread_id,
                turn_id=turn_id,
                approval_policy_used=approval_policy_used,
                approval_policy_candidates=approval_policy_candidates,
                final_text=final_text,
                approval_requests=approval_requests,
                command_completion_items=command_completion_items,
                file_change_completion_items=file_change_completion_items,
                coverage_gaps=coverage_gaps,
                task_complete_fallback_count=task_complete_fallback_count,
                duplicate_turn_completed_count=duplicate_turn_completed_count,
                elapsed_seconds=elapsed_seconds,
            )

        if method == NOTIFICATION_TASK_COMPLETE:
            task_msg = params.get("msg") if isinstance(params.get("msg"), dict) else {}
            completed_turn_id = str(task_msg.get("turn_id") or params.get("id") or "").strip()
            if completed_turn_id:
                task_complete_turns.add(completed_turn_id)
                last_message = str(task_msg.get("last_agent_message") or "")
                if last_message:
                    task_complete_last_messages[completed_turn_id] = last_message
                if completed_turn_id == turn_id and completed_turn_id not in completed_turns:
                    coverage_gaps.append("turn_completed_missing_used_task_complete_fallback")
                    task_complete_fallback_count += 1
                    final_text = str(
                        final_agent_messages.get(turn_id, "")
                        or task_complete_last_messages.get(turn_id, "")
                        or ""
                    )
                    elapsed_seconds = round(time.time() - start_time, 6)
                    return _bridge_turn_result(
                        thread_id=thread_id,
                        turn_id=turn_id,
                        approval_policy_used=approval_policy_used,
                        approval_policy_candidates=approval_policy_candidates,
                        final_text=final_text,
                        approval_requests=approval_requests,
                        command_completion_items=command_completion_items,
                        file_change_completion_items=file_change_completion_items,
                        coverage_gaps=coverage_gaps,
                        task_complete_fallback_count=task_complete_fallback_count,
                        duplicate_turn_completed_count=duplicate_turn_completed_count,
                        elapsed_seconds=elapsed_seconds,
                    )
            continue

        if method == NOTIFICATION_THREAD_STATUS_CHANGED:
            event_thread_id = str(params.get("threadId") or "")
            status = params.get("status") if isinstance(params.get("status"), dict) else {}
            status_type = str(status.get("type") or "")
            if event_thread_id == thread_id and status_type == "idle" and turn_id in task_complete_turns:
                coverage_gaps.append("turn_completed_missing_used_task_complete_fallback")
                task_complete_fallback_count += 1
                final_text = str(
                    final_agent_messages.get(turn_id, "")
                    or task_complete_last_messages.get(turn_id, "")
                    or ""
                )
                elapsed_seconds = round(time.time() - start_time, 6)
                return _bridge_turn_result(
                    thread_id=thread_id,
                    turn_id=turn_id,
                    approval_policy_used=approval_policy_used,
                    approval_policy_candidates=approval_policy_candidates,
                    final_text=final_text,
                    approval_requests=approval_requests,
                    command_completion_items=command_completion_items,
                    file_change_completion_items=file_change_completion_items,
                    coverage_gaps=coverage_gaps,
                    task_complete_fallback_count=task_complete_fallback_count,
                    duplicate_turn_completed_count=duplicate_turn_completed_count,
                    elapsed_seconds=elapsed_seconds,
                )


def execute_turn(
    *,
    codex_bin: str,
    cwd: Path,
    prompt: str,
    model: str | None,
    timeout_seconds: float,
    approval_policy_candidates: tuple[str, ...] = DEFAULT_APPROVAL_POLICY_CANDIDATES,
    approval_handler: Callable[[str, dict[str, Any]], tuple[ApprovalTransport, dict[str, Any]]],
    client_cls: type[AppServerClient] = AppServerClient,
) -> BridgeRunResult:
    client: AppServerClient | None = None
    try:
        client, thread_id, approval_policy_used = open_session(
            codex_bin=codex_bin,
            cwd=cwd,
            model=model,
            timeout_seconds=timeout_seconds,
            approval_policy_candidates=approval_policy_candidates,
            client_cls=client_cls,
        )
        return execute_thread_turn(
            client=client,
            thread_id=thread_id,
            cwd=cwd,
            prompt=prompt,
            approval_policy_used=approval_policy_used,
            approval_policy_candidates=approval_policy_candidates,
            approval_handler=approval_handler,
        )
    finally:
        if client is not None:
            client.close()
````

### `cortex_ops_cli/_runtime_profiles.py`

````python
from __future__ import annotations

import json
import re
import shlex
import shutil
import subprocess
from pathlib import Path
from typing import Any, Callable

from ._runtime_profile_templates import (
    render_claude_md,
    render_claude_settings_json,
    render_gemini_md,
    render_gemini_settings_json,
    render_openai_bridge_profile_json,
    render_openai_md,
)

CLAUDE_REQUIRED_HOOK_COMMANDS = {
    "PreToolUse": "cortex.hooks.pre_tool_use",
    "PostToolUse": "cortex.hooks.post_tool_use",
    "Stop": "cortex.hooks.stop",
}
CLAUDE_HOOK_SCHEMA_NATIVE = "claude_native_v1"
CLAUDE_HOOK_SCHEMA_LEGACY = "legacy_json_v0"
CLAUDE_SUPPORTED_HOOK_SCHEMAS = {CLAUDE_HOOK_SCHEMA_NATIVE, CLAUDE_HOOK_SCHEMA_LEGACY}
CLAUDE_PINNED_HOOK_SCHEMA = CLAUDE_HOOK_SCHEMA_NATIVE
GEMINI_REQUIRED_HOOK_COMMANDS = {
    "SessionStart": "cortex_ops_cli.gemini_hooks SessionStart",
    "BeforeTool": "cortex_ops_cli.gemini_hooks BeforeTool",
    "AfterTool": "cortex_ops_cli.gemini_hooks AfterTool",
    "AfterAgent": "cortex_ops_cli.gemini_hooks AfterAgent",
}
GEMINI_OPTIONAL_HOOK_COMMANDS = {
    "BeforeAgent": "cortex_ops_cli.gemini_hooks BeforeAgent",
}
GEMINI_AFTER_AGENT_BRIDGE_PATTERN = "cortex_ops_cli.gemini_hooks AfterAgent"
CLAUDE_DIRNAME, LEGACY_CLAUDE_DIRNAME = ".claude", "claude"
GEMINI_DIRNAME = ".gemini"
OPENAI_DIRNAME = ".codex"
OPENAI_BRIDGE_PROFILE_FILENAME = "cortex_openai_bridge.json"
OPENAI_BRIDGE_SCHEMA_VERSION = "openai_app_server_v1"
OPENAI_RUNTIME_MODE_NATIVE = "native"
OPENAI_RUNTIME_MODE_ASSISTED = "assisted"
OPENAI_RUNTIME_MODES = {OPENAI_RUNTIME_MODE_NATIVE, OPENAI_RUNTIME_MODE_ASSISTED}
OPENAI_BRIDGE_COMMAND_PATTERN = "cortex_ops_cli.openai_app_server_bridge run"
OPENAI_ASSISTED_BRIDGE_COMMAND_PATTERN = "cortex_ops_cli.openai_app_server_bridge run-assisted"
OPENAI_CODEX_MIN_VERSION = (0, 114, 0)
OPENAI_CODEX_MIN_VERSION_LABEL = "0.114.0"
CLAUDE_ADAPTER_PATH = "cortex.adapters.claude:ClaudeAdapter"
CLAUDE_ADAPTER_ALIASES = {CLAUDE_ADAPTER_PATH, "cortex.adapters:ClaudeAdapter"}
GEMINI_ADAPTER_PATH = "cortex.adapters.gemini:GeminiAdapter"
GEMINI_ADAPTER_ALIASES = {GEMINI_ADAPTER_PATH, "cortex.adapters:GeminiAdapter"}
OPENAI_ADAPTER_PATH = "cortex.adapters.openai:OpenAIAdapter"
OPENAI_ADAPTER_ALIASES = {OPENAI_ADAPTER_PATH, "cortex.adapters:OpenAIAdapter"}


def runtime_profile_install_spec(
    *,
    root: Path,
    profile: str,
    python_executable: str | None,
) -> tuple[Path, dict[Path, str], str]:
    normalized = str(profile).strip().lower()
    if normalized == "claude":
        runtime_dir = root / CLAUDE_DIRNAME
        return (
            runtime_dir,
            {
                runtime_dir / "settings.json": render_claude_settings_json(
                    python_executable=python_executable,
                    schema_version=CLAUDE_PINNED_HOOK_SCHEMA,
                ),
                runtime_dir / "CLAUDE.md": render_claude_md(),
            },
            CLAUDE_ADAPTER_PATH,
        )
    if normalized == "gemini":
        runtime_dir = root / GEMINI_DIRNAME
        return (
            runtime_dir,
            {
                runtime_dir / "settings.json": render_gemini_settings_json(
                    python_executable=python_executable
                ),
                runtime_dir / "GEMINI.md": render_gemini_md(),
            },
            GEMINI_ADAPTER_PATH,
        )
    if normalized in {"openai", "openai-assisted"}:
        runtime_dir = root / OPENAI_DIRNAME
        runtime_mode = (
            OPENAI_RUNTIME_MODE_ASSISTED if normalized == "openai-assisted" else OPENAI_RUNTIME_MODE_NATIVE
        )
        return (
            runtime_dir,
            {
                runtime_dir / OPENAI_BRIDGE_PROFILE_FILENAME: render_openai_bridge_profile_json(
                    python_executable=python_executable,
                    schema_version=OPENAI_BRIDGE_SCHEMA_VERSION,
                    runtime_mode=runtime_mode,
                ),
                runtime_dir / "OPENAI.md": render_openai_md(),
            },
            OPENAI_ADAPTER_PATH,
        )
    raise ValueError(f"Unsupported runtime profile: {profile}")


def set_runtime_adapter(config_path: Path, adapter_path: str) -> str:
    if not config_path.exists():
        raise OSError(f"Missing config file: {config_path}")
    lines = config_path.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    in_runtime = False
    runtime_seen = False
    adapter_written = False
    for line in lines:
        stripped = line.strip()
        section = stripped.startswith("[") and stripped.endswith("]")
        if section:
            if in_runtime and not adapter_written:
                out.append(f'adapter = "{adapter_path}"')
                adapter_written = True
            in_runtime = stripped == "[runtime]"
            runtime_seen = runtime_seen or in_runtime
            out.append(line)
            continue
        if in_runtime and stripped.startswith("adapter"):
            if not adapter_written:
                out.append(f'adapter = "{adapter_path}"')
                adapter_written = True
            continue
        out.append(line)
    if in_runtime and not adapter_written:
        out.append(f'adapter = "{adapter_path}"')
        adapter_written = True
    if not runtime_seen:
        if out and out[-1].strip():
            out.append("")
        out.extend(["[runtime]", f'adapter = "{adapter_path}"'])
    rendered = "\n".join(out).rstrip() + "\n"
    before = config_path.read_text(encoding="utf-8")
    if rendered == before:
        return "unchanged"
    config_path.write_text(rendered, encoding="utf-8")
    return "updated"


def resolve_claude_settings_path(root: Path) -> tuple[Path | None, Path | None]:
    preferred = root / CLAUDE_DIRNAME / "settings.json"
    legacy = root / LEGACY_CLAUDE_DIRNAME / "settings.json"
    if preferred.exists():
        return preferred, legacy
    if legacy.exists():
        return legacy, None
    return None, legacy


def validate_claude_settings(settings_path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        data = json.loads(settings_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [f"Failed to read {settings_path}: {exc}"], []

    hooks = data.get("hooks")
    if not isinstance(hooks, dict):
        return [f"Invalid {settings_path}: missing top-level hooks object"], []

    for event_name, command_fragment in CLAUDE_REQUIRED_HOOK_COMMANDS.items():
        event_entries = hooks.get(event_name)
        if not isinstance(event_entries, list):
            errors.append(f"Invalid {settings_path}: missing hooks.{event_name} list")
            continue
        commands = _event_hook_commands(event_entries)
        if not any(command_fragment in command for command in commands):
            errors.append(
                f"Invalid {settings_path}: hooks.{event_name} does not contain "
                f"command fragment '{command_fragment}'"
            )
            continue
        matched = [command for command in commands if command_fragment in command]
        schema_versions = {_command_schema_version(command) for command in matched}
        schema_versions.discard(None)
        if not schema_versions:
            errors.append(
                f"Invalid {settings_path}: hooks.{event_name} command must pin --schema-version "
                f"{CLAUDE_PINNED_HOOK_SCHEMA}"
            )
            continue
        if len(schema_versions) != 1:
            errors.append(
                f"Invalid {settings_path}: hooks.{event_name} has mixed schema versions: "
                + ", ".join(sorted(str(item) for item in schema_versions))
            )
            continue
        schema_version = next(iter(schema_versions))
        if schema_version not in CLAUDE_SUPPORTED_HOOK_SCHEMAS:
            errors.append(
                f"Invalid {settings_path}: hooks.{event_name} schema version '{schema_version}' "
                f"is unsupported (supported: {', '.join(sorted(CLAUDE_SUPPORTED_HOOK_SCHEMAS))})"
            )
            continue
        if schema_version != CLAUDE_PINNED_HOOK_SCHEMA:
            errors.append(
                f"Invalid {settings_path}: hooks.{event_name} schema version '{schema_version}' "
                f"does not match pinned runtime schema '{CLAUDE_PINNED_HOOK_SCHEMA}'"
            )
    return errors, warnings


def resolve_gemini_settings_path(root: Path) -> Path | None:
    path = root / GEMINI_DIRNAME / "settings.json"
    return path if path.exists() else None


def validate_gemini_settings(settings_path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        data = json.loads(settings_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [f"Failed to read {settings_path}: {exc}"], []

    hooks_config = data.get("hooksConfig")
    if isinstance(hooks_config, dict) and hooks_config.get("enabled") is False:
        errors.append(
            "Gemini hooks are globally disabled. "
            "Cortex cannot enforce without hooks. Set hooksConfig.enabled to true or remove the field (defaults to true).",
        )

    hooks = data.get("hooks")
    if not isinstance(hooks, dict):
        errors.append(f"Invalid {settings_path}: missing top-level hooks object")
        return errors, warnings

    after_agent_entries = hooks.get("AfterAgent")
    if not isinstance(after_agent_entries, list) or not after_agent_entries:
        errors.append("No AfterAgent hook configured. Cortex stop path cannot fire without this hook.")
    after_agent_configs = _flatten_hook_configs(
        after_agent_entries if isinstance(after_agent_entries, list) else []
    )
    if isinstance(after_agent_entries, list) and after_agent_entries and not after_agent_configs:
        errors.append("No AfterAgent hook configured. Cortex stop path cannot fire without this hook.")
    if after_agent_configs and not all(_is_command_hook(config) for config in after_agent_configs):
        errors.append(
            "AfterAgent hook configuration is invalid. Each hook config requires type: 'command' and a command string."
        )
    after_agent_commands = [
        str(config.get("command") or "").strip()
        for config in after_agent_configs
        if str(config.get("command") or "").strip()
    ]
    if after_agent_commands and not any(
        GEMINI_AFTER_AGENT_BRIDGE_PATTERN in command for command in after_agent_commands
    ):
        warnings.append(
            "AfterAgent hook command does not appear to be a Cortex hook bridge. "
            "Stop path enforcement may not work. Expected command containing "
            f"'{GEMINI_AFTER_AGENT_BRIDGE_PATTERN}'."
        )

    before_tool_entries = hooks.get("BeforeTool")
    if not isinstance(before_tool_entries, list) or not before_tool_entries:
        warnings.append("No BeforeTool hook. Tool blocklist enforcement will not run.")
    elif not _flatten_hook_configs(before_tool_entries):
        warnings.append("No BeforeTool hook. Tool blocklist enforcement will not run.")

    after_tool_entries = hooks.get("AfterTool")
    if not isinstance(after_tool_entries, list) or not after_tool_entries:
        warnings.append("No AfterTool hook. Post-tool failure detection will not run.")
    elif not _flatten_hook_configs(after_tool_entries):
        warnings.append("No AfterTool hook. Post-tool failure detection will not run.")

    before_agent_entries = hooks.get("BeforeAgent")
    if not isinstance(before_agent_entries, list) or not before_agent_entries:
        warnings.append("No BeforeAgent hook. Per-turn persistent executive anchor injection will not run.")
    elif not _flatten_hook_configs(before_agent_entries):
        warnings.append("No BeforeAgent hook. Per-turn persistent executive anchor injection will not run.")

    project_root = settings_path.parent.parent
    for command in _hook_commands(hooks):
        if _command_references_missing_path(command, project_root):
            warnings.append(
                f"Hook command may reference a missing path: {command}. Hooks may fail at runtime."
            )
    return errors, warnings


def resolve_openai_bridge_profile_path(root: Path) -> Path | None:
    path = root / OPENAI_DIRNAME / OPENAI_BRIDGE_PROFILE_FILENAME
    return path if path.exists() else None


def resolve_openai_bridge_mode(profile_path: Path) -> str | None:
    try:
        data = json.loads(profile_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    if not isinstance(data, dict):
        return None
    return _openai_bridge_mode(data)


def validate_openai_bridge_profile(
    profile_path: Path,
    *,
    which: Callable[[str], str | None] = shutil.which,
    run_exec: Callable[..., Any] = subprocess.run,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        data = json.loads(profile_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return [f"Failed to read {profile_path}: {exc}"], []

    if not isinstance(data, dict):
        return [f"Invalid {profile_path}: expected JSON object"], []

    schema_version = str(data.get("schema_version") or "").strip()
    if schema_version != OPENAI_BRIDGE_SCHEMA_VERSION:
        errors.append(
            f"Invalid {profile_path}: schema_version must be '{OPENAI_BRIDGE_SCHEMA_VERSION}'."
        )

    bridge = data.get("bridge")
    if not isinstance(bridge, dict):
        errors.append(f"Invalid {profile_path}: missing bridge object.")
        return errors, warnings

    command = str(bridge.get("command") or "").strip()
    if not command:
        errors.append(f"Invalid {profile_path}: bridge.command is required.")
        return errors, warnings
    runtime_mode = _openai_bridge_mode(data)
    command_subcommand = _openai_bridge_subcommand(command)
    if runtime_mode not in OPENAI_RUNTIME_MODES:
        errors.append(
            f"Invalid {profile_path}: mode must be one of {', '.join(sorted(OPENAI_RUNTIME_MODES))}."
        )
    elif runtime_mode == OPENAI_RUNTIME_MODE_ASSISTED:
        if command_subcommand != "run-assisted":
            errors.append(
                f"Invalid {profile_path}: assisted bridge.command must contain '{OPENAI_ASSISTED_BRIDGE_COMMAND_PATTERN}'."
            )
    elif command_subcommand != "run":
        errors.append(
            f"Invalid {profile_path}: bridge.command must contain '{OPENAI_BRIDGE_COMMAND_PATTERN}'."
        )
    command_schema = _command_schema_version(command)
    if command_schema != OPENAI_BRIDGE_SCHEMA_VERSION:
        errors.append(
            f"Invalid {profile_path}: bridge.command must pin --schema-version {OPENAI_BRIDGE_SCHEMA_VERSION}."
        )
    if runtime_mode == OPENAI_RUNTIME_MODE_ASSISTED and "required_requirement_ids" in data:
        raw_required_ids = data.get("required_requirement_ids")
        if not isinstance(raw_required_ids, list) or any(
            not isinstance(item, str) or not item.strip() for item in raw_required_ids
        ):
            errors.append(
                f"Invalid {profile_path}: required_requirement_ids must be a JSON array of non-empty strings."
            )

    codex_bin = str(bridge.get("codex_bin") or "").strip()
    if not codex_bin:
        warnings.append(
            f"{profile_path}: bridge.codex_bin is empty; runtime will fallback to 'codex' on PATH."
        )
        return errors, warnings

    resolved = which(codex_bin)
    if resolved is None:
        errors.append(f"{profile_path}: bridge.codex_bin '{codex_bin}' is not on PATH.")
        return errors, warnings

    try:
        version_run = run_exec(
            [codex_bin, "--version"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except Exception as exc:  # noqa: BLE001
        warnings.append(f"{profile_path}: failed to run '{codex_bin} --version': {exc}")
        return errors, warnings

    version_text = f"{version_run.stdout}\n{version_run.stderr}"
    version_tuple = _parse_semver_tuple(version_text)
    if version_tuple is None:
        warnings.append(
            f"{profile_path}: unable to parse Codex version from '{codex_bin} --version' output."
        )
        return errors, warnings
    if version_tuple < OPENAI_CODEX_MIN_VERSION:
        warnings.append(
            f"{profile_path}: Codex version {version_tuple[0]}.{version_tuple[1]}.{version_tuple[2]} is below tested baseline {OPENAI_CODEX_MIN_VERSION_LABEL}."
        )
    return errors, warnings


def _parse_semver_tuple(text: str) -> tuple[int, int, int] | None:
    match = re.search(r"(\d+)\.(\d+)\.(\d+)", str(text))
    if not match:
        return None
    return (int(match.group(1)), int(match.group(2)), int(match.group(3)))


def _openai_bridge_mode(data: dict[str, Any]) -> str | None:
    configured = str(data.get("mode") or "").strip().lower()
    if configured in OPENAI_RUNTIME_MODES:
        return configured
    bridge = data.get("bridge")
    if not isinstance(bridge, dict):
        return None
    command = str(bridge.get("command") or "").strip()
    subcommand = _openai_bridge_subcommand(command)
    if subcommand == "run-assisted":
        return OPENAI_RUNTIME_MODE_ASSISTED
    if subcommand == "run":
        return OPENAI_RUNTIME_MODE_NATIVE
    return None


def _openai_bridge_subcommand(command: str) -> str | None:
    try:
        tokens = shlex.split(command)
    except ValueError:
        tokens = str(command).split()
    for idx, token in enumerate(tokens):
        if token != "-m":
            continue
        if idx + 1 >= len(tokens) or tokens[idx + 1] != "cortex_ops_cli.openai_app_server_bridge":
            continue
        if idx + 2 < len(tokens):
            return tokens[idx + 2]
        return None
    return None


def _flatten_hook_configs(event_entries: list[Any]) -> list[dict[str, Any]]:
    configs: list[dict[str, Any]] = []
    for entry in event_entries:
        if not isinstance(entry, dict):
            continue
        hook_items = entry.get("hooks")
        if not isinstance(hook_items, list):
            continue
        for config in hook_items:
            if isinstance(config, dict):
                configs.append(config)
    return configs


def _is_command_hook(config: dict[str, Any]) -> bool:
    return (
        str(config.get("type") or "").strip() == "command"
        and bool(str(config.get("command") or "").strip())
    )


def _hook_commands(hooks: dict[str, Any]) -> list[str]:
    commands: list[str] = []
    for event_name in [*GEMINI_REQUIRED_HOOK_COMMANDS, *GEMINI_OPTIONAL_HOOK_COMMANDS]:
        event_entries = hooks.get(event_name)
        if not isinstance(event_entries, list):
            continue
        for config in _flatten_hook_configs(event_entries):
            command = str(config.get("command") or "").strip()
            if command:
                commands.append(command)
    return commands


def _command_references_missing_path(command: str, root: Path) -> bool:
    tokens = str(command).split()
    for token in tokens:
        candidate = token.strip().strip("'\"")
        if not candidate or "/" not in candidate:
            continue
        if candidate.startswith("-"):
            continue
        path = Path(candidate)
        if path.is_absolute():
            if path.exists():
                continue
            return True
        if (root / path).exists() or path.exists():
            continue
        return True
    return False


def _event_hook_commands(event_entries: list[Any]) -> list[str]:
    commands: list[str] = []
    for config in _flatten_hook_configs(event_entries):
        command = str(config.get("command") or "").strip()
        if command:
            commands.append(command)
    return commands


def _command_schema_version(command: str) -> str | None:
    parts = shlex.split(command)
    for idx, token in enumerate(parts):
        if token == "--schema-version" and idx + 1 < len(parts):
            return str(parts[idx + 1]).strip() or None
        if token.startswith("--schema-version="):
            return token.split("=", 1)[1].strip() or None
    return None
````

### `cortex_ops_cli/_runtime_profile_templates.py`

````python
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
````

### `cortex_ops_cli/openai_app_server_bridge.py`

````python
from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from cortex.core import CortexKernel
from cortex.stop_payload import parse_stop_fields_json
from cortex.utils import _as_string_list, _unique_list

from ._openai_bridge_probe import probe_approval_blocking as _probe_approval_blocking_impl
from ._openai_bridge_probe import probe_model as _probe_model_impl
from ._openai_bridge_protocol import (
    AppServerClient,
    BridgeError,
    COMMAND_APPROVAL_METHOD,
    DEFAULT_APPROVAL_POLICY_CANDIDATES,
    FILE_CHANGE_APPROVAL_METHOD,
    execute_turn as _protocol_execute_turn,
    execute_thread_turn as _protocol_execute_thread_turn,
    initialize_app_server as _initialize_app_server,
    open_session as _protocol_open_session,
    start_thread_with_policy_fallback,
)

SCHEMA_VERSION = "openai_app_server_v1"
RUNTIME_MODE_NATIVE = "native"
RUNTIME_MODE_ASSISTED = "assisted"
ASSISTED_TERMINAL_STATE_COMPLETED = "completed"
ASSISTED_TERMINAL_STATE_STUCK = "stuck"
ASSISTED_TERMINAL_STATE_BOUNDED_HALT = "bounded_halt"
ASSISTED_TERMINAL_STATE_BOUNDED_INCOMPLETE = "bounded_incomplete"
_ASSISTED_CORRECTION_STOP_STAGES = {"repair", "reorient"}
_start_thread_with_policy_fallback = start_thread_with_policy_fallback
_OPENAI_BRIDGE_PROFILE_FILENAME = "cortex_openai_bridge.json"


_STOP_RESULT_FORWARD_KEYS = (
    "session_status",
    "proceed",
    "recommend_revert",
    "feedback_mode",
    "terminate_session",
    "stop_stage",
    "objective_gap_state",
    "objective_gap_signature",
    "objective_gap_reason",
    "repair_targets",
    "stuck_declared",
    "stuck_declaration",
    "structured_stop_violation",
    "challenge_coverage_missing",
    "requirement_audit_gap",
    "truth_claims_gap",
    "requirements_gate_gap",
    "contract_diagnostic",
    "stop_fields_fallback_used",
)


def _extract_stop_fields_from_final_text(final_text: str) -> tuple[dict[str, Any] | None, str, str]:
    parsed, marker_found, parse_error = parse_stop_fields_json(final_text)
    if parsed is not None:
        return dict(parsed), "payload.stop_fields", ""
    if marker_found:
        return None, "none", str(parse_error or "invalid_stop_fields_json")
    return None, "none", ""


def _bridge_stop_summary(stop_result: dict[str, Any]) -> dict[str, Any]:
    summary: dict[str, Any] = {}
    warnings = stop_result.get("warnings")
    if isinstance(warnings, list):
        normalized_warnings = [str(item) for item in warnings if str(item).strip()]
        if normalized_warnings:
            summary["warnings"] = normalized_warnings
    for key in _STOP_RESULT_FORWARD_KEYS:
        if key in stop_result:
            summary[key] = stop_result[key]
    return summary


def _approval_request_methods(turn_result: dict[str, Any]) -> list[str]:
    methods = {
        str(item.get("method") or "").strip()
        for item in (turn_result.get("approval_requests") or [])
        if isinstance(item, dict) and str(item.get("method") or "").strip()
    }
    return sorted(methods)


def _stop_result_detail(stop_result: dict[str, Any]) -> str:
    session_status = str(stop_result.get("session_status") or "").strip()
    if session_status:
        return session_status
    stop_stage = str(stop_result.get("stop_stage") or "").strip()
    if stop_stage:
        return stop_stage
    objective_gap_state = str(stop_result.get("objective_gap_state") or "").strip()
    if objective_gap_state:
        return objective_gap_state
    if bool(stop_result.get("stuck_declared")):
        return "stuck_declared"
    return ""


def _stop_result_class(*, turn_summary: dict[str, Any]) -> tuple[str, str]:
    stop_result = turn_summary["stop_result"]
    stop_fields_parse_error = str(turn_summary.get("stop_fields_parse_error") or "").strip()
    stop_fields_source = str(turn_summary.get("stop_fields_source") or "").strip()
    session_status = str(stop_result.get("session_status") or "").strip()

    if stop_fields_parse_error:
        return "malformed_stop_fields", stop_fields_parse_error
    if bool(stop_result.get("stuck_declared")) or str(stop_result.get("feedback_mode") or "") == "stuck":
        return "truthful_stuck", _stop_result_detail(stop_result) or "stuck"
    if session_status == "completed":
        return "completed", session_status
    if session_status == "failed_stop_contract":
        return "failed_stop_contract", session_status
    if bool(stop_result.get("structured_stop_violation")):
        if stop_fields_source == "none":
            return "failed_stop_contract", session_status or "structured_stop_violation"
        return "malformed_structured_stop", session_status or "structured_stop_violation"
    if bool(stop_result.get("terminate_session")) or str(stop_result.get("stop_stage") or "").strip() == "halt":
        return "bounded_halt", _stop_result_detail(stop_result)
    if session_status in {"missing_challenge_coverage", "failed_requirements"} or any(
        bool(stop_result.get(key))
        for key in (
            "challenge_coverage_missing",
            "requirement_audit_gap",
            "truth_claims_gap",
            "requirements_gate_gap",
        )
    ):
        return "semantic_gate_failure", _stop_result_detail(stop_result)
    if session_status == "needs_retry" or str(stop_result.get("stop_stage") or "").strip() in {
        "repair",
        "reorient",
    }:
        return "bounded_incomplete", _stop_result_detail(stop_result)
    return "nonclosing_stop", _stop_result_detail(stop_result)


def _bridge_error_class(message: str) -> str:
    normalized = str(message or "").strip().lower()
    if "timed out" in normalized or "timeout" in normalized:
        return "timeout"
    if any(
        token in normalized
        for token in (
            "json-rpc",
            "app-server",
            "stdout unavailable",
            "stdin unavailable",
            "invalid json-rpc payload",
        )
    ):
        return "transport_failure"
    return "host_failure"


def _kernel_pretool_decision(
    *,
    kernel: CortexKernel,
    session_id: str,
    method: str,
    params: dict[str, Any],
) -> tuple[bool, dict[str, Any]]:
    if method == COMMAND_APPROVAL_METHOD:
        command = str(params.get("command") or "")
        tool_name = "command_execution"
    elif method == FILE_CHANGE_APPROVAL_METHOD:
        command = "file_change"
        tool_name = "file_change"
    else:
        return True, {"warnings": [f"unhandled_approval_method:{method}"]}

    payload = {
        "session_id": session_id,
        "tool_name": tool_name,
        "command": command,
        "approval_method": method,
        "approval_id": str(params.get("approvalId") or ""),
        "item_id": str(params.get("itemId") or ""),
    }
    cwd = str(params.get("cwd") or "")
    if cwd:
        payload["cwd"] = cwd
    reason = str(params.get("reason") or "")
    if reason:
        payload["reason"] = reason
    grant_root = str(params.get("grantRoot") or "")
    if grant_root:
        payload["grant_root"] = grant_root
    if isinstance(params.get("networkApprovalContext"), dict):
        payload["network_approval_context_present"] = True
    if params.get("additionalPermissions"):
        payload["additional_permissions_present"] = True
    if params.get("proposedExecpolicyAmendment"):
        payload["proposed_execpolicy_amendment_present"] = True
    if params.get("proposedNetworkPolicyAmendments"):
        payload["proposed_network_policy_amendments_present"] = True
    kernel_response = kernel.dispatch("pre_tool_use", payload)
    return bool(kernel_response.get("proceed", True)), kernel_response


def _handle_post_tool(
    *,
    kernel: CortexKernel,
    session_id: str,
    item: dict[str, Any],
) -> None:
    if str(item.get("type") or "") != "commandExecution":
        return
    status = str(item.get("status") or "").strip().lower()
    mapped_status = "ok"
    if status in {"failed"}:
        mapped_status = "error"
    elif status in {"declined"}:
        mapped_status = "declined"
    kernel.dispatch(
        "post_tool_use",
        {
            "session_id": session_id,
            "tool_name": "command_execution",
            "status": mapped_status,
            "tool_response": {
                "stdout": str(item.get("aggregatedOutput") or ""),
                "stderr": "",
                "exit_code": item.get("exitCode"),
            },
            "command": str(item.get("command") or ""),
            "cwd": str(item.get("cwd") or ""),
            "raw_status": status,
        },
    )


def _normalize_command_for_witness(command: str) -> str:
    raw = str(command or "").strip()
    if not raw:
        return ""
    try:
        tokens = shlex.split(raw)
    except ValueError:
        return raw
    if len(tokens) >= 3 and Path(tokens[0]).name.lower() in {"bash", "sh", "zsh"} and tokens[1] == "-lc":
        inner = str(tokens[2]).strip()
        return inner or raw
    return raw


def _execute_turn(
    *,
    codex_bin: str,
    cwd: Path,
    prompt: str,
    model: str | None,
    timeout_seconds: float,
    approval_policy_candidates: tuple[str, ...] = DEFAULT_APPROVAL_POLICY_CANDIDATES,
    approval_handler: Any,
) -> dict[str, Any]:
    return _protocol_execute_turn(
        codex_bin=codex_bin,
        cwd=cwd,
        prompt=prompt,
        model=model,
        timeout_seconds=timeout_seconds,
        approval_policy_candidates=approval_policy_candidates,
        approval_handler=approval_handler,
        client_cls=AppServerClient,
    )


def _open_bridge_session(
    *,
    codex_bin: str,
    cwd: Path,
    model: str | None,
    timeout_seconds: float,
    approval_policy_candidates: tuple[str, ...],
) -> tuple[AppServerClient, str, str]:
    return _protocol_open_session(
        codex_bin=codex_bin,
        cwd=cwd,
        model=model,
        timeout_seconds=timeout_seconds,
        approval_policy_candidates=approval_policy_candidates,
        client_cls=AppServerClient,
    )


def _execute_thread_turn(
    *,
    client: AppServerClient,
    thread_id: str,
    cwd: Path,
    prompt: str,
    approval_policy_used: str,
    approval_policy_candidates: tuple[str, ...],
    approval_handler: Any,
) -> dict[str, Any]:
    return _protocol_execute_thread_turn(
        client=client,
        thread_id=thread_id,
        cwd=cwd,
        prompt=prompt,
        approval_policy_used=approval_policy_used,
        approval_policy_candidates=approval_policy_candidates,
        approval_handler=approval_handler,
    )


def _approval_handler_for_kernel(
    *,
    kernel: CortexKernel,
    coverage_gaps: list[str],
    session_id_holder: dict[str, str],
) -> Any:
    def _approval_handler(method: str, params: dict[str, Any]) -> tuple[str | dict[str, Any], dict[str, Any]]:
        thread_id = str(params.get("threadId") or "").strip()
        if thread_id:
            session_id_holder["value"] = thread_id
        session_id = session_id_holder["value"] or thread_id or f"openai-session-{int(time.time())}"
        proceed, kernel_response = _kernel_pretool_decision(
            kernel=kernel,
            session_id=session_id,
            method=method,
            params=params,
        )
        approval_transport = kernel_response.get("approval_transport")
        if not isinstance(approval_transport, (str, dict)):
            approval_transport = None
        if isinstance(approval_transport, (str, dict)):
            decision = approval_transport
        else:
            decision = "accept" if proceed else "decline"
        if method not in {COMMAND_APPROVAL_METHOD, FILE_CHANGE_APPROVAL_METHOD}:
            coverage_gaps.append(f"pre_tool_use_coverage_gap:{method}")
        return decision, kernel_response

    return _approval_handler


def _merge_turn_coverage(
    *,
    existing_gaps: list[str],
    turn_result: dict[str, Any],
) -> tuple[list[str], dict[str, Any], list[str], list[str]]:
    command_surface = turn_result.get("command_surface") if isinstance(turn_result.get("command_surface"), dict) else {}
    command_items_without_approval = [
        str(item)
        for item in command_surface.get("command_items_without_approval", [])
        if str(item).strip()
    ]
    nonblocking_declines = [
        str(item) for item in command_surface.get("nonblocking_declines", []) if str(item).strip()
    ]
    merged = list(existing_gaps)
    if command_items_without_approval:
        merged.append("pre_tool_use_partial_surface_trusted_commands")
    if nonblocking_declines:
        merged.append("pre_tool_use_nonblocking_approval")
    merged.extend(str(v) for v in turn_result.get("coverage_gaps") or [])
    return sorted(set(merged)), command_surface, command_items_without_approval, nonblocking_declines


def _dispatch_post_tool_events(
    *,
    kernel: CortexKernel,
    session_id: str,
    cwd: Path,
    turn_result: dict[str, Any],
) -> None:
    approval_command_by_item_id: dict[str, dict[str, str]] = {}
    for request in turn_result.get("approval_requests") or []:
        if not isinstance(request, dict):
            continue
        item_id = str(request.get("item_id") or "").strip()
        if not item_id:
            continue
        approval_command_by_item_id[item_id] = {
            "command": str(request.get("command") or "").strip(),
            "cwd": str(request.get("cwd") or "").strip(),
        }

    for item in turn_result.get("command_completion_items") or []:
        if not isinstance(item, dict):
            continue
        item_id = str(item.get("item_id") or "").strip()
        completion_command = str(item.get("command") or "").strip()
        completion_cwd = str(item.get("cwd") or "").strip()
        fallback_command = approval_command_by_item_id.get(item_id, {}).get("command", "")
        fallback_cwd = approval_command_by_item_id.get(item_id, {}).get("cwd", "")
        resolved_command = completion_command or fallback_command
        resolved_cwd = completion_cwd or fallback_cwd or str(cwd)
        normalized_command = _normalize_command_for_witness(resolved_command)
        _handle_post_tool(
            kernel=kernel,
            session_id=session_id,
            item={
                "type": "commandExecution",
                "status": item.get("status"),
                "exitCode": item.get("exit_code"),
                "aggregatedOutput": item.get("aggregated_output"),
                "command": normalized_command,
                "cwd": resolved_cwd,
            },
        )


def _collect_turn_summary(
    *,
    kernel: CortexKernel,
    cwd: Path,
    session_id: str,
    turn_result: dict[str, Any],
    coverage_gaps: list[str],
) -> dict[str, Any]:
    merged_coverage_gaps, command_surface, command_items_without_approval, nonblocking_declines = _merge_turn_coverage(
        existing_gaps=coverage_gaps,
        turn_result=turn_result,
    )
    _dispatch_post_tool_events(
        kernel=kernel,
        session_id=session_id,
        cwd=cwd,
        turn_result=turn_result,
    )
    final_text = str(turn_result.get("text") or "")
    stop_fields, stop_fields_source, stop_fields_parse_error = _extract_stop_fields_from_final_text(final_text)
    stop_payload: dict[str, Any] = {
        "session_id": session_id,
        "last_assistant_message": final_text,
        "final_text": final_text,
    }
    if stop_fields is not None:
        stop_payload["stop_fields"] = stop_fields
    stop_result = kernel.dispatch("stop", stop_payload)
    return {
        "text": final_text,
        "thread_id": turn_result.get("thread_id"),
        "turn_id": turn_result.get("turn_id"),
        "approval_policy_used": turn_result.get("approval_policy_used"),
        "coverage_gaps": merged_coverage_gaps,
        "command_surface": command_surface,
        "command_items_without_approval": command_items_without_approval,
        "nonblocking_declines": nonblocking_declines,
        "command_items_with_approval_count": len(command_surface.get("command_items_with_approval", [])),
        "command_items_without_approval_count": len(command_items_without_approval),
        "nonblocking_decline_count": len(nonblocking_declines),
        "duplicate_turn_completed_count": int(turn_result.get("duplicate_turn_completed_count") or 0),
        "approval_request_count": len(turn_result.get("approval_requests") or []),
        "approval_request_methods": _approval_request_methods(turn_result),
        "command_completion_count": len(turn_result.get("command_completion_items") or []),
        "file_change_completion_count": len(turn_result.get("file_change_completion_items") or []),
        "task_complete_fallback_used": bool(turn_result.get("task_complete_fallback_used")),
        "task_complete_fallback_count": int(turn_result.get("task_complete_fallback_count") or 0),
        "stop_fields_present": bool(stop_fields is not None),
        "stop_fields_parse_error": stop_fields_parse_error,
        "stop_fields_source": stop_fields_source,
        "elapsed_seconds": turn_result.get("elapsed_seconds"),
        "stop_result": stop_result,
    }


def _bridge_response(
    *,
    turn_summary: dict[str, Any],
    session_id: str,
    runtime_mode: str,
    elapsed_seconds: float | None,
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    stop_result_class, stop_result_detail = _stop_result_class(turn_summary=turn_summary)
    response = {
        "ok": True,
        "runtime_mode": runtime_mode,
        "text": turn_summary["text"],
        "session_id": session_id,
        "thread_id": turn_summary.get("thread_id"),
        "turn_id": turn_summary.get("turn_id"),
        "approval_policy_used": turn_summary.get("approval_policy_used"),
        "coverage_gaps": turn_summary["coverage_gaps"],
        "command_items_with_approval_count": int(turn_summary.get("command_items_with_approval_count") or 0),
        "command_items_without_approval_count": int(turn_summary.get("command_items_without_approval_count") or 0),
        "nonblocking_decline_count": int(turn_summary.get("nonblocking_decline_count") or 0),
        "duplicate_turn_completed_count": int(turn_summary.get("duplicate_turn_completed_count") or 0),
        "approval_request_count": int(turn_summary.get("approval_request_count") or 0),
        "approval_request_methods": list(turn_summary.get("approval_request_methods") or []),
        "command_completion_count": int(turn_summary.get("command_completion_count") or 0),
        "file_change_completion_count": int(turn_summary.get("file_change_completion_count") or 0),
        "stop_fields_present": bool(turn_summary.get("stop_fields_present")),
        "stop_fields_parse_error": str(turn_summary.get("stop_fields_parse_error") or ""),
        "stop_fields_source": str(turn_summary.get("stop_fields_source") or "none"),
        "task_complete_fallback_used": bool(turn_summary.get("task_complete_fallback_used")),
        "task_complete_fallback_count": int(turn_summary.get("task_complete_fallback_count") or 0),
        "stop_result_class": stop_result_class,
        "stop_result_detail": stop_result_detail,
        "elapsed_seconds": elapsed_seconds,
    }
    response.update(_bridge_stop_summary(turn_summary["stop_result"]))
    if extra:
        response.update(extra)
    return response


def _compose_assisted_initial_prompt(
    *,
    prompt: str,
    session_start_result: dict[str, Any],
) -> str:
    context_blocks = [
        str(block).strip()
        for block in session_start_result.get("context_blocks", [])
        if str(block).strip()
    ]
    completion_preview = str(session_start_result.get("completion_preview") or "").strip()
    evidence_expectation = str(session_start_result.get("evidence_expectation") or "").strip()
    warnings = [str(item).strip() for item in session_start_result.get("warnings", []) if str(item).strip()]
    lines = ["Cortex assisted runtime is active for this run."]
    if completion_preview:
        lines.extend(["", completion_preview])
    if evidence_expectation:
        lines.extend(["", evidence_expectation])
    lines.extend(["", "User task:", prompt])
    if context_blocks:
        lines.append("")
        lines.append("Cortex session context:")
        for block in context_blocks:
            lines.append(block)
            lines.append("")
        if lines[-1] == "":
            lines.pop()
    if warnings:
        lines.append("")
        lines.append("Session-start notes:")
        lines.extend(f"- {warning}" for warning in warnings[:6])
    return "\n".join(lines).strip()


def _assisted_required_requirement_ids(*, root: Path, cwd: Path, cli_ids: list[str]) -> list[str]:
    explicit_cli_ids = _unique_list(_as_string_list(cli_ids))
    if explicit_cli_ids:
        return explicit_cli_ids
    profile_path = (root / ".codex" / _OPENAI_BRIDGE_PROFILE_FILENAME).resolve()
    if not profile_path.exists():
        profile_path = (cwd / ".codex" / _OPENAI_BRIDGE_PROFILE_FILENAME).resolve()
    try:
        data = json.loads(profile_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    if not isinstance(data, dict):
        return []
    return _unique_list(_as_string_list(data.get("required_requirement_ids")))


def _assisted_feedback_items(
    stop_result: dict[str, Any],
    *,
    exclude: list[str] | None = None,
    include_warnings: bool = True,
    limit: int = 6,
) -> list[str]:
    items: list[tuple[str, str]] = []
    excluded = {
        token.strip().casefold()
        for token in (exclude or [])
        if token and token.strip()
    }

    def _diagnostic_text(value: Any) -> str:
        if value is None:
            return ""
        if isinstance(value, dict):
            gap_description = str(value.get("gap_description") or "").strip()
            if gap_description:
                return gap_description
            evidence_expected = value.get("evidence_expected")
            evidence_found = value.get("evidence_found")
            parts: list[str] = []
            if isinstance(evidence_expected, list) and evidence_expected:
                parts.append("expected: " + ", ".join(str(item).strip() for item in evidence_expected if str(item).strip()))
            if isinstance(evidence_found, list) and evidence_found:
                parts.append("found: " + ", ".join(str(item).strip() for item in evidence_found if str(item).strip()))
            if parts:
                return "; ".join(parts)
            return ""
        return str(value).strip()

    def _append_item(value: Any, *, label: str) -> None:
        token = _diagnostic_text(value)
        dedupe_key = token.casefold()
        if not token or dedupe_key in excluded:
            return
        rendered = f"{label}: {token}" if label else token
        items.append((dedupe_key, rendered))

    def _append_many(values: Any, *, label: str) -> None:
        if not isinstance(values, list):
            return
        for value in values:
            _append_item(value, label=label)

    _append_item(stop_result.get("contract_diagnostic"), label="Contract")
    _append_many(stop_result.get("challenge_diagnostics"), label="Challenge")
    _append_many(stop_result.get("requirement_audit_diagnostics"), label="Requirement audit")
    _append_many(stop_result.get("truth_claims_diagnostics"), label="Truth claims")
    if include_warnings:
        _append_many(stop_result.get("warnings"), label="Warning")

    unique: list[str] = []
    seen: set[str] = set()
    for dedupe_key, rendered in items:
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)
        unique.append(rendered if len(rendered) <= 320 else rendered[:317] + "...")
        if len(unique) >= limit:
            break
    return unique


def _kernel_repair_target_messages(stop_result: dict[str, Any]) -> list[str]:
    raw_targets = stop_result.get("repair_targets")
    if not isinstance(raw_targets, list):
        return []

    messages: list[str] = []
    seen: set[str] = set()
    for raw_target in raw_targets:
        if isinstance(raw_target, dict):
            token = str(raw_target.get("message") or "").strip()
        else:
            token = str(raw_target).strip()
        if not token or token in seen:
            continue
        seen.add(token)
        messages.append(token)
    return messages


def _compose_assisted_correction_prompt(*, stop_result: dict[str, Any]) -> str:
    stop_stage = str(stop_result.get("stop_stage") or "repair").strip() or "repair"
    objective_gap_reason = str(stop_result.get("objective_gap_reason") or "").strip()
    generic_reorient_reason = "The unresolved completion gap did not materially move."
    lines = [
        "Cortex assisted runtime correction pass.",
        "This is the one bounded corrective attempt for this run.",
        f"Cortex stop stage: {stop_stage}.",
    ]
    if stop_stage == "reorient":
        lines.append(
            "The prior attempt did not materially change the completion gap; change mechanism before claiming completion again."
        )
    if objective_gap_reason and objective_gap_reason != generic_reorient_reason:
        lines.extend(["", "Unresolved gap:", objective_gap_reason])
    repair_targets = _kernel_repair_target_messages(stop_result)
    if repair_targets:
        lines.append("")
        lines.append("Primary repair targets:")
        lines.extend(f"- {item}" for item in repair_targets)
        lines.append("")
        lines.append("Use the primary repair targets first. Residual findings below are supporting stop evidence, not new scope.")
    feedback_items = _assisted_feedback_items(
        stop_result,
        exclude=[objective_gap_reason, *repair_targets],
        include_warnings=not bool(repair_targets),
        limit=4 if repair_targets else 6,
    )
    if feedback_items:
        lines.append("")
        lines.append("Residual stop findings:" if repair_targets else "Kernel stop findings:")
        lines.extend(f"- {item}" for item in feedback_items)
    lines.extend(
        [
            "",
            "Use this one pass to either:",
            "- resolve the gap and finish with valid STOP_FIELDS_JSON",
            "- or end truthfully with STOP_FIELDS_JSON carrying the remaining failure or a truthful stuck_declaration",
        ]
    )
    return "\n".join(lines).strip()


def _is_completed_stop_result(stop_result: dict[str, Any]) -> bool:
    return str(stop_result.get("session_status") or "").strip() == "completed"


def _should_attempt_assisted_correction(stop_result: dict[str, Any]) -> bool:
    if _is_completed_stop_result(stop_result):
        return False
    if bool(stop_result.get("stuck_declared")):
        return False
    if bool(stop_result.get("terminate_session")):
        return False
    return str(stop_result.get("stop_stage") or "").strip() in _ASSISTED_CORRECTION_STOP_STAGES


def _assisted_terminal_state(stop_result: dict[str, Any]) -> str:
    if _is_completed_stop_result(stop_result):
        return ASSISTED_TERMINAL_STATE_COMPLETED
    if bool(stop_result.get("stuck_declared")) or str(stop_result.get("feedback_mode") or "") == "stuck":
        return ASSISTED_TERMINAL_STATE_STUCK
    stop_stage = str(stop_result.get("stop_stage") or "").strip()
    if stop_stage == "halt":
        return ASSISTED_TERMINAL_STATE_BOUNDED_HALT
    objective_gap_state = str(stop_result.get("objective_gap_state") or "").strip()
    if bool(stop_result.get("terminate_session")) or objective_gap_state in {
        "stagnant",
        "terminal_identical_gap",
    }:
        return ASSISTED_TERMINAL_STATE_BOUNDED_HALT
    return ASSISTED_TERMINAL_STATE_BOUNDED_INCOMPLETE


def _run_mode(args: argparse.Namespace) -> int:
    cwd = Path(args.cwd).resolve()
    kernel = CortexKernel(root=args.root, config_path=args.config_path, db_path=args.db_path)
    coverage_gaps: list[str] = []
    session_id_holder: dict[str, str] = {"value": ""}
    approval_handler = _approval_handler_for_kernel(
        kernel=kernel,
        coverage_gaps=coverage_gaps,
        session_id_holder=session_id_holder,
    )

    result = _execute_turn(
        codex_bin=args.codex_bin,
        cwd=cwd,
        prompt=args.prompt,
        model=args.model,
        timeout_seconds=float(args.timeout_seconds),
        approval_policy_candidates=_approval_policy_candidates_from_args(args),
        approval_handler=approval_handler,
    )
    session_id = session_id_holder["value"] or str(result.get("thread_id") or "")
    turn_summary = _collect_turn_summary(
        kernel=kernel,
        cwd=cwd,
        session_id=session_id,
        turn_result=result,
        coverage_gaps=coverage_gaps,
    )
    response = _bridge_response(
        turn_summary=turn_summary,
        session_id=session_id,
        runtime_mode=RUNTIME_MODE_NATIVE,
        elapsed_seconds=turn_summary.get("elapsed_seconds"),
    )
    print(json.dumps(response, sort_keys=True))
    return 0


def _run_assisted_mode(args: argparse.Namespace) -> int:
    cwd = Path(args.cwd).resolve()
    root = Path(args.root).resolve()
    kernel = CortexKernel(root=args.root, config_path=args.config_path, db_path=args.db_path)
    coverage_gaps: list[str] = []
    session_id_holder: dict[str, str] = {"value": ""}
    approval_policy_candidates = _approval_policy_candidates_from_args(args)
    approval_handler = _approval_handler_for_kernel(
        kernel=kernel,
        coverage_gaps=coverage_gaps,
        session_id_holder=session_id_holder,
    )
    started_at = time.time()
    client: AppServerClient | None = None
    try:
        client, thread_id, approval_policy_used = _open_bridge_session(
            codex_bin=args.codex_bin,
            cwd=cwd,
            model=args.model,
            timeout_seconds=float(args.timeout_seconds),
            approval_policy_candidates=approval_policy_candidates,
        )
        session_id_holder["value"] = thread_id
        session_start_payload: dict[str, Any] = {
            "session_id": thread_id,
            "task": args.prompt,
            "objective": args.prompt,
            "runtime_mode": RUNTIME_MODE_ASSISTED,
            "stop_trailer_marker": "STOP_FIELDS_JSON",
        }
        required_requirement_ids = _assisted_required_requirement_ids(
            root=root,
            cwd=cwd,
            cli_ids=list(getattr(args, "required_requirement_ids", []) or []),
        )
        if required_requirement_ids:
            session_start_payload["required_requirement_ids"] = required_requirement_ids
        session_start_result = kernel.dispatch(
            "session_start",
            session_start_payload,
        )
        initial_prompt = _compose_assisted_initial_prompt(
            prompt=args.prompt,
            session_start_result=session_start_result,
        )
        first_turn_result = _execute_thread_turn(
            client=client,
            thread_id=thread_id,
            cwd=cwd,
            prompt=initial_prompt,
            approval_policy_used=approval_policy_used,
            approval_policy_candidates=approval_policy_candidates,
            approval_handler=approval_handler,
        )
        first_turn_summary = _collect_turn_summary(
            kernel=kernel,
            cwd=cwd,
            session_id=thread_id,
            turn_result=first_turn_result,
            coverage_gaps=coverage_gaps,
        )
        final_turn_summary = first_turn_summary
        correction_triggered = False
        if _should_attempt_assisted_correction(first_turn_summary["stop_result"]):
            correction_triggered = True
            correction_prompt = _compose_assisted_correction_prompt(
                stop_result=first_turn_summary["stop_result"]
            )
            second_turn_result = _execute_thread_turn(
                client=client,
                thread_id=thread_id,
                cwd=cwd,
                prompt=correction_prompt,
                approval_policy_used=approval_policy_used,
                approval_policy_candidates=approval_policy_candidates,
                approval_handler=approval_handler,
            )
            final_turn_summary = _collect_turn_summary(
                kernel=kernel,
                cwd=cwd,
                session_id=thread_id,
                turn_result=second_turn_result,
                coverage_gaps=first_turn_summary["coverage_gaps"],
            )
            final_turn_summary = {
                **final_turn_summary,
                "command_items_with_approval_count": (
                    int(first_turn_summary.get("command_items_with_approval_count") or 0)
                    + int(final_turn_summary.get("command_items_with_approval_count") or 0)
                ),
                "command_items_without_approval_count": (
                    int(first_turn_summary.get("command_items_without_approval_count") or 0)
                    + int(final_turn_summary.get("command_items_without_approval_count") or 0)
                ),
                "nonblocking_decline_count": (
                    int(first_turn_summary.get("nonblocking_decline_count") or 0)
                    + int(final_turn_summary.get("nonblocking_decline_count") or 0)
                ),
                "duplicate_turn_completed_count": (
                    int(first_turn_summary.get("duplicate_turn_completed_count") or 0)
                    + int(final_turn_summary.get("duplicate_turn_completed_count") or 0)
                ),
                "approval_request_count": (
                    int(first_turn_summary.get("approval_request_count") or 0)
                    + int(final_turn_summary.get("approval_request_count") or 0)
                ),
                "approval_request_methods": sorted(
                    {
                        *list(first_turn_summary.get("approval_request_methods") or []),
                        *list(final_turn_summary.get("approval_request_methods") or []),
                    }
                ),
                "command_completion_count": (
                    int(first_turn_summary.get("command_completion_count") or 0)
                    + int(final_turn_summary.get("command_completion_count") or 0)
                ),
                "file_change_completion_count": (
                    int(first_turn_summary.get("file_change_completion_count") or 0)
                    + int(final_turn_summary.get("file_change_completion_count") or 0)
                ),
                "task_complete_fallback_used": bool(
                    first_turn_summary.get("task_complete_fallback_used")
                    or final_turn_summary.get("task_complete_fallback_used")
                ),
                "task_complete_fallback_count": (
                    int(first_turn_summary.get("task_complete_fallback_count") or 0)
                    + int(final_turn_summary.get("task_complete_fallback_count") or 0)
                ),
            }
        elapsed_seconds = round(time.time() - started_at, 6)
        response = _bridge_response(
            turn_summary=final_turn_summary,
            session_id=thread_id,
            runtime_mode=RUNTIME_MODE_ASSISTED,
            elapsed_seconds=elapsed_seconds,
            extra={
                "session_start_completion_preview_present": bool(
                    str(session_start_result.get("completion_preview") or "").strip()
                ),
                "session_start_evidence_expectation_present": bool(
                    str(session_start_result.get("evidence_expectation") or "").strip()
                ),
                "session_start_required_requirement_ids": list(
                    session_start_result.get("required_requirement_ids") or []
                ),
                "session_start_completion_preview_line_count": len(
                    [
                        line
                        for line in str(session_start_result.get("completion_preview") or "").splitlines()
                        if line.strip()
                    ]
                ),
                "turn_attempt_count": 2 if correction_triggered else 1,
                "correction_triggered": correction_triggered,
                "assisted_terminal_state": _assisted_terminal_state(final_turn_summary["stop_result"]),
                "session_start_context_block_count": len(
                    [
                        str(block).strip()
                        for block in session_start_result.get("context_blocks", [])
                        if str(block).strip()
                    ]
                ),
                "session_start_warning_count": len(
                    [str(item).strip() for item in session_start_result.get("warnings", []) if str(item).strip()]
                ),
                "initial_stop_stage": first_turn_summary["stop_result"].get("stop_stage"),
                "initial_objective_gap_reason": first_turn_summary["stop_result"].get("objective_gap_reason"),
                "initial_repair_targets": list(first_turn_summary["stop_result"].get("repair_targets") or []),
            },
        )
        print(json.dumps(response, sort_keys=True))
        return 0
    finally:
        if client is not None:
            client.close()


def _probe_approval_blocking(args: argparse.Namespace) -> int:
    return _probe_approval_blocking_impl(
        args=args,
        target_approval_method=(
            FILE_CHANGE_APPROVAL_METHOD
            if str(getattr(args, "approval_method", "command")) == "file_change"
            else COMMAND_APPROVAL_METHOD
        ),
        execute_turn=_execute_turn,
        approval_policy_candidates_from_args=_approval_policy_candidates_from_args,
    )


def _probe_model(args: argparse.Namespace) -> int:
    return _probe_model_impl(
        args=args,
        app_server_client_cls=AppServerClient,
        initialize_app_server=_initialize_app_server,
        bridge_error_cls=BridgeError,
        run_exec=subprocess.run,
    )


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run")
    run.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    run.add_argument("--codex-bin", default="codex")
    run.add_argument("--cwd", default=".")
    run.add_argument("--root", default=".")
    run.add_argument("--config-path")
    run.add_argument("--db-path")
    run.add_argument("--model")
    run.add_argument("--prompt", required=True)
    run.add_argument("--timeout-seconds", type=float, default=180.0)
    run.add_argument(
        "--approval-policy-candidates",
        default=",".join(DEFAULT_APPROVAL_POLICY_CANDIDATES),
        help="Comma-delimited thread/start approvalPolicy fallback order.",
    )

    run_assisted = sub.add_parser("run-assisted")
    run_assisted.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    run_assisted.add_argument("--codex-bin", default="codex")
    run_assisted.add_argument("--cwd", default=".")
    run_assisted.add_argument("--root", default=".")
    run_assisted.add_argument("--config-path")
    run_assisted.add_argument("--db-path")
    run_assisted.add_argument("--model")
    run_assisted.add_argument("--prompt", required=True)
    run_assisted.add_argument("--timeout-seconds", type=float, default=180.0)
    run_assisted.add_argument(
        "--required-requirement-id",
        dest="required_requirement_ids",
        action="append",
        default=[],
        help="Explicit requirement_audit ids to pass into assisted session start.",
    )
    run_assisted.add_argument(
        "--approval-policy-candidates",
        default=",".join(DEFAULT_APPROVAL_POLICY_CANDIDATES),
        help="Comma-delimited thread/start approvalPolicy fallback order.",
    )

    probe = sub.add_parser("probe-approval-blocking")
    probe.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    probe.add_argument("--codex-bin", default="codex")
    probe.add_argument("--cwd", default=".")
    probe.add_argument("--model")
    probe.add_argument("--timeout-seconds", type=float, default=180.0)
    probe.add_argument("--prompt", default="")
    probe.add_argument(
        "--approval-method",
        choices=["command", "file_change"],
        default="command",
        help="Approval family to probe. Use file_change for targeted file-write approval checks.",
    )
    probe.add_argument(
        "--approval-policy-candidates",
        default=",".join(DEFAULT_APPROVAL_POLICY_CANDIDATES),
        help="Comma-delimited thread/start approvalPolicy fallback order.",
    )

    probe_model = sub.add_parser("probe-model")
    probe_model.add_argument("--schema-version", choices=[SCHEMA_VERSION], default=SCHEMA_VERSION)
    probe_model.add_argument("--codex-bin", default="codex")
    probe_model.add_argument("--cwd", default=".")
    probe_model.add_argument("--model", required=True)
    probe_model.add_argument("--timeout-seconds", type=float, default=180.0)

    return parser.parse_args(argv)


def _approval_policy_candidates_from_args(args: argparse.Namespace) -> tuple[str, ...]:
    raw = getattr(args, "approval_policy_candidates", None)
    if raw is None:
        return DEFAULT_APPROVAL_POLICY_CANDIDATES
    if isinstance(raw, str):
        parsed = tuple(token.strip() for token in raw.split(",") if token.strip())
        return parsed or DEFAULT_APPROVAL_POLICY_CANDIDATES
    if isinstance(raw, (list, tuple)):
        parsed = tuple(str(token).strip() for token in raw if str(token).strip())
        return parsed or DEFAULT_APPROVAL_POLICY_CANDIDATES
    return DEFAULT_APPROVAL_POLICY_CANDIDATES


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        if args.command == "run":
            return _run_mode(args)
        if args.command == "run-assisted":
            return _run_assisted_mode(args)
        if args.command == "probe-approval-blocking":
            return _probe_approval_blocking(args)
        if args.command == "probe-model":
            return _probe_model(args)
        raise BridgeError(f"Unsupported command: {args.command}")
    except BridgeError as exc:
        message = str(exc)
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": message,
                    "error_class": _bridge_error_class(message),
                }
            ),
            file=sys.stderr,
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

````
