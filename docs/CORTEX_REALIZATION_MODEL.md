# Cortex Realization Model

This is Cortex's canonical realization ledger.

Cortex is one humane executive-layer product. The kernel defines the canonical contract; runtimes differ in how faithfully they realize that one product because host surfaces differ. Assisted mode is not a different philosophy. It is a fuller realization of the same kernel-owned contract on a weaker host surface. See the kernel/bridge ownership rule in `docs/ADAPTERS.md#L8-L12`, the assisted-mode product contract in `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, the kernel `SessionStart` surfaces in `cortex/core.py#L116-L219`, and kernel stop repair targets in `cortex/stop_runtime.py#L528-L588`.

This document has three jobs:

1. public explanation of how Cortex actually works on each runtime
2. internal decision instrument for faithful-realization work
3. living scientific scorecard with explicit rubric, scores, confidence, and evidence basis

The scorecard tracks realization of one canonical product. It does not score "how much machinery exists." More intervention, more prompts, or more runtime control do not raise realization on their own. See the assisted-runtime anti-examples in `docs/ALPHA_RELEASE_PLAN.md#L543-L549` and `docs/ALPHA_RELEASE_PLAN.md#L610-L618`.

## How To Read This Ledger

- The canonical contract rows below define what "100% Cortex" means.
- Scores are coarse and row-based:
  - `0` absent
  - `1` weak
  - `2` partial
  - `3` strong
  - `4` near-canonical
- Confidence is separate from realization. More proof on the same lived surface raises confidence, not realization. Runtime improvement on a narrow unshipped path does not raise the public score.
- Runtime status still lives in `docs/ADAPTERS.md#L16-L22` and `docs/ADAPTER_VALIDATION.md#L220-L224`. This ledger explains faithful realization of the product behind those statuses.

## Canonical 100% Cortex Definition

The rows below are the canonical humane-executive functions. They are derived from the active assisted-runtime product contract in `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, the kernel-owned `SessionStart` surfaces in `cortex/core.py#L116-L219`, the start-of-run completion/evidence surfaces in `cortex/core.py#L469-L565`, and the kernel-owned stop repair/stuck outputs in `cortex/stop_runtime.py#L114-L180` and `cortex/stop_runtime.py#L528-L588`.

| Canonical function | 100% realization | Under-realization | False realization / fake score |
| --- | --- | --- | --- |
| Finish-line clarity before failure | The runtime makes completion conditions salient before the first failed stop. | The finish line is present only after failure, or buried in heavier context. | Repeating stop rules or boilerplate every turn without improving salience. |
| Evidence contract clarity before failure | The runtime tells the agent what kind of evidence counts before completion is attempted. | Evidence rules are only learned after failed stop. | Longer evidence prose that still does not make valid evidence shapes clearer. |
| Requirement-contract clarity when explicitly known | If explicit requirement ids are known, the runtime surfaces them early and truthfully. | Requirement traceability remains generic even when ids are known. | Inferring ids from prompt prose or inventing requirement meaning in the bridge. |
| Task salience relative to support/context | Support arrives without burying the task or delaying orientation. | The task is visually or cognitively buried behind Cortex. | "More context" that makes the task harder to start. |
| Exact repair help after failed stop | Failed stop returns a short, exact repair brief tied to the unresolved gap. | Failed stop returns only compressed denial or generic warnings. | Planner loops, checklist rituals, or bridge-authored strategy. |
| Truthful stuck as a clean exit | Truthful stuck is easier than bluffing and exits cleanly. | The runtime discourages stuck or makes it feel like failure theater. | Forcing more attempts after truthful stuck. |
| Boundedness / non-ritualization | Cortex is supportive but bounded; it does not thrash or repeat rituals. | Support repeats or sprawls into multiple corrective cycles. | Higher score for more retries, more reminders, or more control. |
| Kernel-owned meaning vs bridge-authored meaning | The kernel owns contract meaning; bridges render or filter it honestly. | Bridge layers compress or expose too little of kernel meaning. | Bridge invents product doctrine, planner advice, or new policy meaning. |
| Runtime truthfulness / no overclaim | Public/runtime docs and status describe current reality honestly. | The repo hides instability or implies missing capabilities. | Marketing language or optimistic status that outruns evidence. |
| User-facing product legibility | A user can tell what Cortex is doing on that runtime without reading source. | The runtime works, but only maintainers can explain it. | Dense maintainer shorthand that hides product meaning. |
| Future-agent / maintainer teaching clarity | Future agents can see what changed, why the score is what it is, and how to update it. | Scores exist without evidence basis or update rules. | Treating the scorecard as vibes, governance theater, or aspirational copy. |

## Realization Guardrails

### Guardrail 1: More intervention does not equal higher realization

Higher realization means earlier finish-line clarity, clearer evidence rules, more exact repair help, and cleaner truthful completion without becoming heavier or more supervisory. The Alpha contract is explicit that assisted mode should feel "more helpful than native OpenAI mode, not more controlling" and must avoid repeated retries or planner loops: `docs/ALPHA_RELEASE_PLAN.md#L552-L579`, `docs/ALPHA_RELEASE_PLAN.md#L610-L618`.

### Guardrail 2: Scores map to functions, not vibes

Every score in this document maps to a canonical function row. Confidence and realization stay separate. Runtime status, realization score, and confidence are different objects: compare the public adapter status table in `docs/ADAPTERS.md#L16-L30`, the validation readiness table in `docs/ADAPTER_VALIDATION.md#L220-L224`, and the row rubric above.

### Guardrail 3: Host compensation must not become product drift

Bridges and assisted runtimes may expose more of the kernel contract on weaker hosts, but they may not invent a different product meaning. The kernel/bridge ownership rule is explicit in `docs/ADAPTERS.md#L8-L12`, and the assisted-mode anti-drift rules are explicit in `docs/ALPHA_RELEASE_PLAN.md#L610-L618`.

## Scoring Model

Primary score:

- `0` absent
- `1` weak
- `2` partial
- `3` strong
- `4` near-canonical

Confidence:

- `High`: code path plus live validation or shipped runtime surface strongly support the score
- `Medium`: code path is clear, but live evidence is narrower, supplemental, or host-limited
- `Low`: current score relies mainly on code/docs with mixed or thin runtime evidence

Evidence basis:

- `Code path`: current implementation in kernel/bridge/runtime-doc code
- `Runtime doc`: installed runtime doc is part of the lived surface
- `Validation`: committed adapter-validation artifacts or status rows
- `Manual measurement`: direct prompt/output inspection when already captured in repo notes or prior maintainer measurement

Staleness:

- A host/runtime version change makes the relevant runtime rows reviewable for staleness even if the score is not immediately changed, because the official validation rows are version- and date-specific in `docs/ADAPTER_VALIDATION.md#L220-L224`.

## Runtime Realization Matrix

Detailed score justifications appear in the per-runtime summaries below.

| Canonical function | Claude native | Gemini native | OpenAI native | OpenAI assisted |
| --- | --- | --- | --- | --- |
| Finish-line clarity before failure | 1 | 3 | 0 | 4 |
| Evidence contract clarity before failure | 1 | 1 | 0 | 4 |
| Requirement-contract clarity when explicitly known | 1 | 1 | 0 | 4 |
| Task salience relative to support/context | 2 | 3 | 2 | 3 |
| Exact repair help after failed stop | 1 | 3 | 0 | 3 |
| Truthful stuck as a clean exit | 4 | 4 | 2 | 4 |
| Boundedness / non-ritualization | 4 | 4 | 3 | 4 |
| Kernel-owned meaning vs bridge-authored meaning | 4 | 3 | 3 | 3 |
| Runtime truthfulness / no overclaim | 4 | 4 | 4 | 4 |
| User-facing product legibility | 2 | 3 | 2 | 3 |
| Future-agent / maintainer teaching clarity | 3 | 3 | 3 | 3 |

## Function-By-Runtime Visibility Grid

This grid is for quick scanning. It answers "which runtime gets which function?" The detailed scores remain in the matrix and per-runtime summaries.

| Runtime surface | Claude native | Gemini native | OpenAI native | OpenAI assisted | Ownership and evidence |
| --- | --- | --- | --- | --- | --- |
| Completion preview at startup | No dynamic preview; static runtime doc only | Yes | No | Yes | Kernel preview is created in `cortex/core.py#L193-L219` and `cortex/core.py#L469-L533`; Gemini renders it at `cortex_ops_cli/gemini_hooks.py#L147-L162`; assisted OpenAI renders it at `cortex_ops_cli/openai_app_server_bridge.py#L400-L431` and calls `session_start` at `cortex_ops_cli/openai_app_server_bridge.py#L652-L673`; Claude has no `SessionStart` hook in `claude/settings.json#L1-L33` and relies on `claude/CLAUDE.md#L12-L16`. |
| Evidence expectation at startup | No | No | No | Yes | Kernel evidence expectation exists only for assisted runtime in `cortex/core.py#L535-L565`; it is rendered in the assisted prompt at `cortex_ops_cli/openai_app_server_bridge.py#L410-L417`. |
| Explicit requirement-contract support when ids are known | Generic only | Generic only | No startup surface | Yes | Requirement ids enter kernel `SessionStart` in `cortex/core.py#L124-L129`; completion preview includes requirement-contract language in `cortex/core.py#L507-L515`; assisted OpenAI reads explicit ids from profile/CLI in `cortex_ops_cli/openai_app_server_bridge.py#L434-L447`, `cortex_ops_cli/openai_app_server_bridge.py#L659-L665`, and `openai/OPENAI.md#L68-L71`. |
| Task shown before heavier Cortex support | Mostly yes because Cortex adds little early support | Mostly yes; preview is short and context follows | Yes because Cortex adds no early support | Yes | Assisted prompt order is explicit at `cortex_ops_cli/openai_app_server_bridge.py#L413-L431`; Gemini `additionalContext` prepends the preview before context at `cortex_ops_cli/gemini_hooks.py#L147-L159`; Claude relies on static runtime doc because `SessionStart` is host-limited at `claude/CLAUDE.md#L14-L16`; native OpenAI has no startup path in `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`. |
| Recurring per-turn Part B anchor | No | Yes | No | No | Gemini `BeforeAgent` adds Part B at `cortex_ops_cli/gemini_hooks.py#L130-L134`; Part B is the second element of the base executive function at `cortex/executive.py#L77-L82`. |
| Exact repair focus after failed stop | No; blocked reason only | Yes, capped brief | No in-run repair brief | Yes | Kernel repair targets are built in `cortex/stop_runtime.py#L528-L588`; Claude `Stop` only returns blocked reason / continue false in `cortex/hooks/_shared.py#L96-L103`; Gemini renders a short repair focus from kernel targets at `cortex_ops_cli/gemini_hooks.py#L89-L121` and `cortex_ops_cli/gemini_hooks.py#L269-L316`; assisted correction prompt centers repair targets at `cortex_ops_cli/openai_app_server_bridge.py#L527-L555`. |
| Only compressed failure text | Yes | Partial | Yes | Partial | Claude failure output is primarily `reason` or `stopReason` in `cortex/hooks/_shared.py#L96-L103`; Gemini still caps repair messages at two in `cortex_ops_cli/gemini_hooks.py#L269-L285`; native OpenAI surfaces stop summary to the caller after the turn in `cortex_ops_cli/openai_app_server_bridge.py#L366-L397`; assisted OpenAI still has residual findings after repair targets at `cortex_ops_cli/openai_app_server_bridge.py#L546-L555`. |
| Static runtime-doc framing because startup surface is unavailable | Yes | No | No | No | Claude runtime doc is explicitly the main early surface because `SessionStart` is unreliable: `claude/CLAUDE.md#L12-L16`, `claude/CLAUDE.md#L69-L71`, `claude/settings.json#L1-L33`. |
| One bounded correction pass | No | No | No | Yes | Assisted mode is bounded in the product plan at `docs/ALPHA_RELEASE_PLAN.md#L531-L579`; implementation is one corrective turn at `cortex_ops_cli/openai_app_server_bridge.py#L567-L588` and `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`; runtime doc says the same at `openai/OPENAI.md#L66-L75`. |
| Mostly post-hoc audit | No | No | Yes | No | Native OpenAI runs one turn and only then reconstructs summary/stop in `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`; assisted OpenAI and Gemini both expose earlier surfaces, while Claude still has live hook boundaries even with limited startup support. |
| Truthful stuck exits cleanly | Yes | Yes | Partial | Yes | Claude uses `continue=false` on stuck at `cortex/hooks/_shared.py#L97-L103`; Gemini does the same at `cortex_ops_cli/gemini_hooks.py#L94-L99`; assisted terminal states include `stuck` at `cortex_ops_cli/openai_app_server_bridge.py#L577-L588`; native OpenAI forwards stuck metadata in bridge response at `cortex_ops_cli/openai_app_server_bridge.py#L374-L397` but does not provide an in-run clean-exit surface. |

## Per-Runtime Summaries

### Claude Native

Status and evidence basis:

- Status: `Shipped` on `claude-code 2.1.63`, last validated 2026-03-06 (`docs/ADAPTER_VALIDATION.md#L222-L224`).
- Confidence: `High` for truthful stop-boundary behavior; `Medium` for early-support realization because `SessionStart` is host-optional (`docs/ADAPTER_VALIDATION.md#L222-L223`, `claude/CLAUDE.md#L69-L71`).

What Claude gets well:

- Clean truthful stop boundary, including truthful stuck and halt exits, because the Claude hook bridge maps kernel `Stop` results directly to `continue=false` or blocked completion without adding retry doctrine (`cortex/hooks/_shared.py#L96-L103`).
- Strong boundedness and low ritual because Claude does not add assisted loops or recurring startup shaping (`cortex/hooks/_shared.py#L96-L103`, `claude/settings.json#L1-L33`).
- Honest public status and caveat language (`docs/ADAPTERS.md#L46-L64`, `docs/ADAPTER_VALIDATION.md#L222-L223`, `claude/CLAUDE.md#L67-L72`).

Where Claude under-realizes the canonical contract:

- Finish-line clarity, evidence clarity, and requirement-contract clarity before failure are weak because the host does not reliably emit `SessionStart`; the main early surface is the static runtime doc rather than dynamic kernel session context (`claude/CLAUDE.md#L12-L16`, `claude/CLAUDE.md#L69-L71`, `claude/settings.json#L1-L33`).
- Exact repair help after failed stop remains compressed because Claude `Stop` returns blocked completion with a reason, not kernel `repair_targets` (`cortex/hooks/_shared.py#L96-L103`, `cortex/stop_runtime.py#L528-L588`).
- User-facing legibility is only partial: the doc is clear, but lived startup support is host-limited and static rather than dynamic (`claude/CLAUDE.md#L12-L23`, `docs/ADAPTERS.md#L60-L64`).

Host-limited missing surfaces:

- Reliable dynamic startup support is host-limited. The runtime doc says `SessionStart` is not consistently emitted, and the installed wiring has no `SessionStart` command at all (`claude/CLAUDE.md#L69-L71`, `claude/settings.json#L1-L33`).

Bridge-shaped realization:

- Minimal. Claude is close to the kernel boundary because the runtime bridge mostly formats existing stop outcomes and tool decisions instead of composing a broader executive layer (`cortex/hooks/_shared.py#L80-L103`).

Most important current blocker:

- Host-limited lack of reliable dynamic startup support. That keeps Claude from realizing the humane executive layer earlier even though the truthful boundary is strong (`claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33`).

What would improve faithful realization most next:

- A real host startup seam that can deliver kernel `SessionStart` material without turning Claude into a heavier runtime. Anything more bridge doctrine than that would be drift, not faithful realization (`cortex/core.py#L116-L219`, `docs/ADAPTERS.md#L8-L12`).

### Gemini Native

Status and evidence basis:

- Status: `Shipped with watchlist` on `gemini-cli 0.32.0`, last validated 2026-03-06 (`docs/ADAPTER_VALIDATION.md#L224`).
- Confidence: `High` for startup preview, native stop rendering, and truthful boundary; `Medium` for repair-help completeness because the current repair brief is intentionally capped (`docs/ADAPTER_VALIDATION.md#L224`, `cortex_ops_cli/gemini_hooks.py#L269-L285`).

What Gemini gets well:

- Finish-line clarity before failure is strong because Gemini `SessionStart` prepends a short kernel-owned completion preview before heavier context, and `BeforeAgent` carries only Part B without repeating the preview (`cortex/core.py#L469-L533`, `cortex_ops_cli/gemini_hooks.py#L147-L162`, `cortex_ops_cli/gemini_hooks.py#L130-L134`, `gemini/GEMINI.md#L12-L16`).
- Exact repair help after failed stop is stronger than Claude or native OpenAI because Gemini renders a short repair focus from kernel `repair_targets` on repairable failed stops (`cortex/stop_runtime.py#L528-L588`, `cortex_ops_cli/gemini_hooks.py#L89-L121`, `cortex_ops_cli/gemini_hooks.py#L269-L316`).
- Truthful stuck and boundedness are strong because Gemini exits cleanly on stuck/halt and does not add extra correction loops (`cortex_ops_cli/gemini_hooks.py#L94-L99`, `cortex_ops_cli/gemini_hooks.py#L101-L121`, `docs/ADAPTERS.md#L72-L85`).

Where Gemini under-realizes the canonical contract:

- Evidence contract clarity before failure remains weak because Gemini gets the completion preview but not the assisted-only evidence expectation surface (`cortex/core.py#L535-L565`, `cortex_ops_cli/gemini_hooks.py#L147-L162`).
- Requirement-contract clarity stays generic because Gemini does not surface explicit known requirement ids the way assisted OpenAI can (`cortex/core.py#L124-L129`, `cortex/core.py#L507-L515`, `cortex_ops_cli/openai_app_server_bridge.py#L434-L447`).
- Repair help is strong but not near-canonical because Gemini caps the repair brief at the first two unique repair-target messages (`cortex_ops_cli/gemini_hooks.py#L269-L285`).

Host-limited missing surfaces:

- None of the main remaining gaps are obviously host-blocked. The watchlist is host/runtime-specific, but the main repair-focus compression is current bridge shaping (`docs/ADAPTERS.md#L84-L85`, `cortex_ops_cli/gemini_hooks.py#L269-L285`).

Bridge-shaped realization:

- Moderate. Gemini renders kernel meaning natively and adds fallback guards for retry-state quirks, but it still selects and caps repair help in the bridge (`docs/ADAPTERS.md#L72-L76`, `cortex_ops_cli/gemini_hooks.py#L269-L316`, `docs/ADAPTERS.md#L114-L120`).

Most important current blocker:

- Multi-gap failed stops can still hide later actionable repair meaning because the Gemini bridge only keeps the first two repair-target messages (`cortex_ops_cli/gemini_hooks.py#L269-L285`).

What would improve faithful realization most next:

- Better prioritization of kernel-derived repair targets without adding planner-like weight. More messages by default would risk violating bounded, humane failure help (`cortex_ops_cli/gemini_hooks.py#L269-L316`, `docs/ALPHA_RELEASE_PLAN.md#L543-L549`).

### OpenAI Native

Status and evidence basis:

- Status: `Experimental` on `codex-cli 0.111.0`, last validated 2026-03-09 (`docs/ADAPTER_VALIDATION.md#L223`).
- Confidence: `High` for current blocker classification because the repo now has split terminality and semantic evidence (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L110`).

What OpenAI native gets well:

- Runtime truthfulness is strong. The docs and validation ledger explicitly describe native OpenAI as the experimental honest baseline rather than overclaiming parity with stronger runtimes (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L77-L86`, `docs/ADAPTER_VALIDATION.md#L223`).
- Boundedness is strong in the narrow sense that native mode is only one App Server turn plus post-hoc stop evaluation, not a hidden loop (`cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `docs/ADAPTERS.md#L99-L105`).

Where OpenAI native under-realizes the canonical contract:

- Finish-line clarity, evidence clarity, and requirement-contract clarity before failure are absent because native `run` does not call kernel `session_start` and provides no startup preview or evidence expectation (`cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `cortex/core.py#L193-L219`, `cortex/core.py#L469-L565`).
- Exact repair help after failed stop is absent in the lived agent environment. Native mode exposes the stop summary to the caller after the turn rather than giving the agent an in-run repair brief (`cortex_ops_cli/openai_app_server_bridge.py#L366-L397`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`).
- User-facing legibility is only partial: the runtime is honest, but the humane executive layer mostly arrives after the work is over (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L77-L86`).

Host-limited missing surfaces:

- The current blocker is no longer terminality. `probe_terminality` now proves terminal bridge JSON, a usable session id, and a Stop event on the current stable surface (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `docs/ADAPTER_VALIDATION.md#L74-L83`).

Bridge-shaped realization:

- Moderate but still post-hoc. The bridge reconstructs tool/stop state honestly after the turn, but it does not provide early executive support or one bounded correction in native mode (`cortex_ops_cli/openai_app_server_bridge.py#L315-L397`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`).

Most important current blocker:

- Positive strict close still fails semantically at the challenge gate after terminality is proven, the bug is fixed, and the target test passes. The current failure is challenge-evidence shape, not host availability (`tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`, `docs/ADAPTERS.md#L110-L112`, `docs/ADAPTER_VALIDATION.md#L223`).

What would improve faithful realization most next:

- If native OpenAI work resumes, the next meaningful target is semantic strict-close help around the challenge gate. More availability probing on the same stable surface would not change the current product truth (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`).

### OpenAI Assisted

Status and evidence basis:

- Status: explicit `Experimental` assisted mode on `codex-cli 0.111.0`; product-real but not a replacement for the native readiness ledger (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L66-L86`, `docs/ADAPTER_VALIDATION.md#L81-L83`).
- Confidence: `Medium`. The code path is clear and assisted-preview proof is committed, but assisted mode does not populate the shared readiness rows (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`).

What assisted OpenAI gets well:

- Finish-line clarity, evidence-contract clarity, and requirement-contract clarity are the strongest current OpenAI realization because assisted mode calls kernel `session_start`, renders the completion preview and evidence expectation before the task, and can pass explicit requirement ids into that startup surface (`cortex/core.py#L193-L219`, `cortex/core.py#L469-L565`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L447`, `cortex_ops_cli/openai_app_server_bridge.py#L652-L673`, `openai/OPENAI.md#L66-L75`).
- Task salience is strong because the task now appears before the heavier session context in the initial prompt (`cortex_ops_cli/openai_app_server_bridge.py#L413-L431`).
- Exact repair help after failed stop is strong because the one corrective pass centers kernel `repair_targets` and the unresolved gap instead of generic scolding (`cortex_ops_cli/openai_app_server_bridge.py#L527-L564`, `docs/ALPHA_RELEASE_PLAN.md#L552-L579`).
- Truthful stuck and boundedness are near-canonical because the runtime allows only one corrective turn and ends cleanly as completed, stuck, bounded halt, or bounded incomplete (`cortex_ops_cli/openai_app_server_bridge.py#L567-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`, `openai/OPENAI.md#L72-L75`).

Where assisted OpenAI under-realizes the canonical contract:

- Task salience is better than before but not near-canonical because the heavier session context still resumes immediately after the task (`cortex_ops_cli/openai_app_server_bridge.py#L418-L431`).
- Repair help is strong but not near-canonical because residual evidence-only findings can still lose source context and `reorient` can repeat the same stagnant-gap message twice (`cortex_ops_cli/openai_app_server_bridge.py#L460-L477`, `cortex_ops_cli/openai_app_server_bridge.py#L535-L555`).
- Kernel-owned meaning vs bridge meaning is strong but not near-canonical because assisted mode necessarily shapes a bounded prompt layer on top of kernel outputs (`docs/ADAPTERS.md#L101-L105`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L555`).

Host-limited missing surfaces:

- Assisted mode is compensating for weak native host/runtime reality, not replacing the product philosophy. The docs say that explicitly, and the native validation ledger remains the product-status authority for OpenAI readiness (`docs/ADAPTERS.md#L110-L112`, `openai/OPENAI.md#L79-L86`, `docs/ADAPTER_VALIDATION.md#L81-L83`).

Bridge-shaped realization:

- High but bounded. The bridge assembles the startup prompt and one correction pass from kernel-owned outputs while staying inside the Alpha assisted-mode constraints (`docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L431`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`).

Most important current blocker:

- Residual secondary findings in the corrective pass can still be slightly opaque because evidence-only diagnostics lose source context (`cortex_ops_cli/openai_app_server_bridge.py#L460-L477`).

What would improve faithful realization most next:

- If assisted OpenAI work resumes, the next clean improvement is better labeling of residual secondary findings without adding new doctrine or repeating startup support (`cortex_ops_cli/openai_app_server_bridge.py#L460-L477`, `cortex_ops_cli/openai_app_server_bridge.py#L546-L555`).

## Confidence And Evidence Basis

Do not confuse these three things:

- realization score: how faithfully the runtime realizes one canonical Cortex function
- confidence: how strong and current the evidence is for that score
- status: whether the runtime is shipped / watchlist / experimental in the public adapter ledger

Examples from the current repo:

- OpenAI native has high confidence in a low realization row: the repo now has explicit terminality-pass and semantic strict-fail evidence, so confidence in the blocker is high even though the runtime is still weak as an early executive environment (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`, `docs/ADAPTER_VALIDATION.md#L223`).
- Assisted OpenAI has stronger realization than native OpenAI on startup and repair help, but lower overall confidence than shared-harness rows because assisted proof is supplemental rather than a shared readiness row (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`).
- Claude can gain teaching clarity from its runtime doc even when startup behavior does not change, because that doc is part of the lived runtime surface on a host that does not reliably emit `SessionStart` (`claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33`).

## Update Protocol

Use this whenever a runtime, bridge, validation artifact, or runtime doc changes.

1. Identify the affected runtime and mode.
   - Use the active status docs first: `docs/ADAPTERS.md#L16-L22`, `docs/ADAPTER_VALIDATION.md#L220-L224`.
2. Identify the affected canonical function rows.
   - Startup prompt order or preview/evidence changes affect finish-line clarity, evidence clarity, requirement-contract clarity, or task salience.
   - Failed-stop or correction-prompt changes affect exact repair help, boundedness, or kernel-vs-bridge meaning.
3. Decide whether the lived shipped/public path changed.
   - If only proof improved on the same lived surface, change confidence, not score.
   - If only a narrow or unshipped path improved, do not raise the public runtime score.
   - If only runtime-doc framing improved, raise realization only for teaching/legibility rows and only when that doc is part of the lived runtime surface. Claude is the current example because the runtime doc is explicitly the main early surface when `SessionStart` is unavailable (`claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33`).
4. Gather score-changing evidence.
   - Required evidence is exact code/doc/runtime proof with file+line citations.
   - Validation evidence must come from committed artifacts that follow the schema in `docs/ADAPTER_VALIDATION.md#L85-L90`.
5. Handle contradictions honestly.
   - Do not overwrite conflicting evidence silently. Preserve both stories in notes/provenance the way OpenAI now preserves `probe_terminality` pass and `pass_minimal` semantic fail separately (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`).
6. Review staleness on host version changes.
   - The validation rows are explicitly versioned and dated (`docs/ADAPTER_VALIDATION.md#L220-L224`). If a host/runtime version changes, mark the affected runtime summary as reviewable for staleness even if the score stays the same.
7. Keep status docs consistent.
   - If `docs/ADAPTERS.md`, `docs/ADAPTER_VALIDATION.md`, and this ledger disagree materially on runtime status, blocker shape, or realization claims, treat that as a truth mismatch and fix it before handoff.
8. Extend the model by adding runtime columns, not by changing the canonical contract casually.
   - Future runtime modes may add new columns or summaries. Do not change the canonical function rows unless the kernel-owned product contract itself changed (`docs/ADAPTERS.md#L8-L12`, `cortex/core.py#L116-L219`, `cortex/stop_runtime.py#L528-L588`).

## Public Interpretation Note

Lower score does not always mean weaker kernel design. Sometimes it means the host surface does not give Cortex the same hooks or startup surfaces. Claude is the clearest example: the truthful boundary is strong, but early dynamic support is limited by unreliable `SessionStart` (`claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33`, `docs/ADAPTER_VALIDATION.md#L222-L223`).

Likewise, assisted mode can realize more of the same product without becoming a different philosophy. OpenAI assisted is not "another Cortex." It is a fuller realization of the kernel-owned humane executive contract on a weaker native host surface (`docs/ADAPTERS.md#L99-L112`, `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `openai/OPENAI.md#L66-L75`).
