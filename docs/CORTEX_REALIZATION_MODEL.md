# Cortex Realization Model

This is Cortex's canonical realization ledger.

Ledger metadata:

- Last revised: 2026-03-14.
- Comparative claims in this document are anchored to this evidence window unless a runtime summary says otherwise:
  - Claude native: `claude-code 2.1.63` / `claude-sonnet-4-6`, last validated 2026-03-06 (`docs/ADAPTER_VALIDATION.md#L222-L224`, `tests/fixtures/adapter_validation/claude/install_bootstrap.json#L69-L79`).
  - Gemini native: current validated packet remains `gemini-cli 0.32.0` / `gemini-2.5-flash`, last validated 2026-03-06; latest stable `0.33.1` was reviewed on 2026-03-14 without a new docs-driven adapter seam, but the live rerun was blocked by repeated `MODEL_CAPACITY_EXHAUSTED` `429` failures before a shared lane could complete (`docs/ADAPTER_VALIDATION.md#L225`, `tests/fixtures/adapter_validation/gemini/install_bootstrap.json#L73-L82`, `docs/GEMINI_0_33_REVALIDATION_NOTE.md`).
  - OpenAI native and assisted: `codex-cli 0.114.0` / `gpt-5.3-codex`-first six-issue evidence with confirmatory `gpt-5.2-codex` reruns, last validated 2026-03-14 (`docs/ADAPTER_VALIDATION.md#L223`, `tests/fixtures/adapter_validation/openai/install_bootstrap.json#L75-L82`).
- If those host/runtime versions move without a fresh review, treat the comparative claims below as stale pending review rather than timeless rankings (`docs/ADAPTER_VALIDATION.md#L220-L224`, `tests/fixtures/adapter_validation/openai/install_bootstrap.json#L75-L82`).
- All uses of `current`, `strongest`, or `weakest` below mean "on this evidence window," not timeless platform rankings.

Cortex is one humane executive-layer product. The kernel defines the canonical contract. This ledger records how far each public runtime realizes that one contract on the evidence base named above, while keeping kernel meaning, bridge shaping, and host limitation distinct. Assisted mode is not a different philosophy. It is a fuller realization of the same kernel-owned contract on a weaker host surface. See the kernel/bridge ownership rule in `docs/ADAPTERS.md#L8-L12`, the assisted-mode product contract in `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, the kernel `SessionStart` surfaces in `cortex/core.py#L116-L219`, and kernel stop repair targets in `cortex/stop_runtime.py#L528-L588`.

This document has three jobs:

1. public explanation of how Cortex actually works on each runtime
2. internal decision instrument for faithful-realization work
3. living evidence-anchored rubric ledger with explicit scores, confidence, and evidence basis

The ledger tracks realization of one canonical product. It does not score "how much machinery exists." More intervention, more prompts, or more runtime control do not raise realization on their own. See the assisted-runtime anti-examples in `docs/ALPHA_RELEASE_PLAN.md#L543-L549` and `docs/ALPHA_RELEASE_PLAN.md#L610-L618`.

## How To Read This Ledger

- The canonical contract rows below define what "100% Cortex" means.
- Scores are coarse and row-based:
  - `0` absent
  - `1` weak
  - `2` partial
  - `3` strong
  - `4` near-canonical
- Scores are ordinal realization judgments for one row at a time. They are not interval values; a `4` is not "twice" a `2`, and the distance from `0 -> 1` is not assumed equal to the distance from `3 -> 4`.
- Do not total, average, percent-normalize, weight, or otherwise combine row scores into a single numeric runtime score. This matrix is a structured rubric, not a latent scalar.
- Cross-row comparability is limited: the rows measure different canonical functions, so a `3` in one row is not mathematically identical to a `3` in another row.
- Confidence is separate from realization. More proof on the same lived surface raises confidence, not realization. Runtime improvement on a narrow unshipped path does not raise the public score.
- Confidence is an ordinal evidence-quality and freshness judgment, not a probability, confidence interval, or expected pass rate. Do not numerically combine it with realization.
- Comparative statements such as "strongest" or "weakest" should be read as time-bounded narrative syntheses grounded in the matrix and cited evidence, not as computed outputs or timeless product rankings.
- Runtime status still lives in `docs/ADAPTERS.md#L16-L22` and `docs/ADAPTER_VALIDATION.md#L220-L224`. This ledger explains faithful realization of the product behind those statuses.

## At A Glance

The comparisons below are narrative syntheses grounded in the evidence window in the metadata block above, the realization matrix, and the cited evidence seams. They are not derived from a hidden weighted formula or composite numeric score.

- In that narrative synthesis, OpenAI assisted currently exposes the richest OpenAI-side humane-support surface, but not the strongest dependable runtime overall. That judgment is grounded in its start-of-run completion preview, evidence expectation, explicit requirement-contract support when known, and one bounded corrective pass, while the latest user-like `0.114.0` comparison still shows no reliable installed-path strict-close advantage over Cortex native (`cortex/core.py#L469-L565`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L431`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`, `docs/OPENAI_0_114_USER_FLOW_COMPARISON.md`).
- In that same narrative synthesis, Gemini native is currently the strongest native runtime for humane support. That judgment is grounded in its dynamic `SessionStart` completion preview, recurring Part B anchoring, and short kernel-derived repair focus after failed stop (`cortex_ops_cli/gemini_hooks.py#L130-L162`, `cortex_ops_cli/gemini_hooks.py#L269-L316`, `gemini/GEMINI.md#L12-L16`).
- In that same narrative synthesis, Claude native currently shows the strongest truthful stop boundary. Its lived environment is thinner than Gemini's, but the stop path is still the most direct and least bridge-shaped of the shipped runtimes (`cortex/hooks/_shared.py#L96-L103`, `docs/ADAPTERS.md#L60-L64`, `docs/ADAPTER_VALIDATION.md#L222-L222`).
- In that same narrative synthesis, OpenAI native is currently the weakest runtime. That judgment is grounded in its largely post-hoc character, the absence of early executive support surfaces, and a native evidence story that is still mixed across the current model ladder rather than stably closed on one validated surface (`cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`, `tests/fixtures/adapter_validation/openai/truth_gap.json#L82-L98`, `docs/ADAPTER_VALIDATION.md#L223-L223`).
- In Cortex terms, native versus assisted does not mark two products. Native is the honest baseline the host exposes on this evidence base; assisted is a fuller realization of the same kernel-owned contract on a weaker native surface (`docs/ADAPTERS.md#L99-L112`, `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `openai/OPENAI.md#L66-L75`).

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
- These values are ordinal realization judgments. They support ordered comparisons within a row, not interval arithmetic.

Aggregation rule:

- Do not total, average, percent-normalize, weight, or otherwise combine the matrix into a composite numeric runtime score.

Cross-row comparability:

- Each row measures a different canonical function.
- A `3` in one row is not mathematically identical to a `3` in another row.
- The matrix is a structured rubric, not a latent scalar.

Confidence:

- `High`: code path plus live validation or shipped runtime surface strongly support the score
- `Medium`: code path is clear, but live evidence is narrower, supplemental, or host-limited
- `Low`: current score relies mainly on code/docs with mixed or thin runtime evidence
- Confidence is an ordinal evidence-quality and freshness judgment.
- Confidence is not a probability, confidence interval, or expected pass rate.
- Do not numerically combine confidence with realization.

Evidence basis:

- `Code path`: current implementation in kernel/bridge/runtime-doc code
- `Runtime doc`: installed runtime doc is part of the lived surface
- `Validation`: committed adapter-validation artifacts or status rows
- `Manual measurement`: reproducible inspection of captured prompt/output evidence already preserved in repo artifacts or cited maintainer notes; not informal recollection

Staleness:

- A host/runtime version change makes the relevant runtime rows reviewable for staleness even if the score is not immediately changed, because the official validation rows are version- and date-specific in `docs/ADAPTER_VALIDATION.md#L220-L224`.
- Version change triggers staleness review, not automatic score movement.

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

What the current evidence supports on Claude:

- The current evidence supports a clean truthful stop boundary, including truthful stuck and halt exits, because the Claude hook bridge maps kernel `Stop` results directly to `continue=false` or blocked completion without adding retry doctrine (`cortex/hooks/_shared.py#L96-L103`).
- Boundedness stays high on this evidence base because Claude does not add assisted loops or recurring startup shaping (`cortex/hooks/_shared.py#L96-L103`, `claude/settings.json#L1-L33`).
- Runtime truthfulness also scores well because the public status and caveat language stay aligned with the shipped surface (`docs/ADAPTERS.md#L46-L64`, `docs/ADAPTER_VALIDATION.md#L222-L223`, `claude/CLAUDE.md#L67-L72`).

Where Claude still under-realizes the canonical contract:

- Finish-line clarity, evidence clarity, and requirement-contract clarity before failure stay weak on this evidence base because the host does not reliably emit `SessionStart`; the main early surface is the static runtime doc rather than dynamic kernel session context (`claude/CLAUDE.md#L12-L16`, `claude/CLAUDE.md#L69-L71`, `claude/settings.json#L1-L33`).
- Exact repair help is still compressed because Claude `Stop` returns blocked completion with a reason, not kernel `repair_targets` (`cortex/hooks/_shared.py#L96-L103`, `cortex/stop_runtime.py#L528-L588`).
- User-facing legibility remains partial: the doc is clear, but lived startup support is host-limited and static rather than dynamic (`claude/CLAUDE.md#L12-L23`, `docs/ADAPTERS.md#L60-L64`).

Host-limited missing surfaces:

- Reliable dynamic startup support is host-limited. The runtime doc says `SessionStart` is not consistently emitted, and the installed wiring has no `SessionStart` command at all (`claude/CLAUDE.md#L69-L71`, `claude/settings.json#L1-L33`).

Bridge-shaped realization:

- This is scored as minimal. Claude stays close to the kernel boundary because the runtime bridge mostly formats existing stop outcomes and tool decisions instead of composing a broader executive layer (`cortex/hooks/_shared.py#L80-L103`).

Most important blocker on this evidence base:

- Host-limited lack of reliable dynamic startup support. That keeps Claude from realizing the humane executive layer earlier even though the truthful boundary is strong (`claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33`).

What would improve faithful realization most next:

- If Claude work resumes, the cleanest improvement would be a real host startup seam that can deliver kernel `SessionStart` material without turning Claude into a heavier runtime. Anything more bridge doctrine than that would be drift rather than faithful realization (`cortex/core.py#L116-L219`, `docs/ADAPTERS.md#L8-L12`).

### Gemini Native

Status and evidence basis:

- Status: `Shipped with watchlist` on the current validated `gemini-cli 0.32.0` packet, last validated 2026-03-06. Latest stable `0.33.1` has been reviewed for staleness, but the shared rerun is still blocked by repeated `MODEL_CAPACITY_EXHAUSTED` `429` failures on `gemini-2.5-flash` (`docs/ADAPTER_VALIDATION.md#L225`, `docs/GEMINI_0_33_REVALIDATION_NOTE.md`).
- Confidence: `High` for startup preview, native stop rendering, and truthful boundary; `Medium` for repair-help completeness because the current repair brief is intentionally capped (`docs/ADAPTER_VALIDATION.md#L224`, `cortex_ops_cli/gemini_hooks.py#L269-L285`).

What the current evidence supports on Gemini:

- Finish-line clarity before failure is scored as strong because Gemini `SessionStart` prepends a short kernel-owned completion preview before heavier context, and `BeforeAgent` carries only Part B without repeating the preview (`cortex/core.py#L469-L533`, `cortex_ops_cli/gemini_hooks.py#L147-L162`, `cortex_ops_cli/gemini_hooks.py#L130-L134`, `gemini/GEMINI.md#L12-L16`).
- Exact repair help after failed stop is stronger than Claude or native OpenAI on this evidence base because Gemini renders a short repair focus from kernel `repair_targets` on repairable failed stops (`cortex/stop_runtime.py#L528-L588`, `cortex_ops_cli/gemini_hooks.py#L89-L121`, `cortex_ops_cli/gemini_hooks.py#L269-L316`).
- Truthful stuck and boundedness remain strong because Gemini exits cleanly on stuck/halt and does not add extra correction loops (`cortex_ops_cli/gemini_hooks.py#L94-L99`, `cortex_ops_cli/gemini_hooks.py#L101-L121`, `docs/ADAPTERS.md#L72-L85`).

Where Gemini still under-realizes the canonical contract:

- Evidence contract clarity before failure stays weak because Gemini gets the completion preview but not the assisted-only evidence expectation surface (`cortex/core.py#L535-L565`, `cortex_ops_cli/gemini_hooks.py#L147-L162`).
- Requirement-contract clarity stays generic because Gemini does not surface explicit known requirement ids the way assisted OpenAI can (`cortex/core.py#L124-L129`, `cortex/core.py#L507-L515`, `cortex_ops_cli/openai_app_server_bridge.py#L434-L447`).
- Repair help is strong but not near-canonical because Gemini caps the repair brief at the first two unique repair-target messages; the score is held down by that compression on multi-gap failures (`cortex_ops_cli/gemini_hooks.py#L269-L285`).

Host-limited missing surfaces:

- None of the main remaining gaps read as plainly host-blocked on this evidence base. The watchlist is host/runtime-specific, but the main repair-focus compression is bridge shaping rather than kernel absence (`docs/ADAPTERS.md#L84-L85`, `cortex_ops_cli/gemini_hooks.py#L269-L285`).

Bridge-shaped realization:

- This is scored as moderate. Gemini renders kernel meaning natively and adds fallback guards for retry-state quirks, but it still selects and caps repair help in the bridge (`docs/ADAPTERS.md#L72-L76`, `cortex_ops_cli/gemini_hooks.py#L269-L316`, `docs/ADAPTERS.md#L114-L120`).

Most important blocker on this evidence base:

- Multi-gap failed stops can still hide later actionable repair meaning because the Gemini bridge only keeps the first two repair-target messages (`cortex_ops_cli/gemini_hooks.py#L269-L285`).

What would improve faithful realization most next:

- If Gemini work resumes, the cleanest next move would be better prioritization of kernel-derived repair targets without adding planner-like weight. More messages by default would risk violating bounded, humane failure help (`cortex_ops_cli/gemini_hooks.py#L269-L316`, `docs/ALPHA_RELEASE_PLAN.md#L543-L549`).

### OpenAI Native

Status and evidence basis:

- Status: `Experimental` on `codex-cli 0.114.0`, last validated 2026-03-14 (`docs/ADAPTER_VALIDATION.md#L223`).
- Confidence: `Medium` for the current blocker classification because the repo now has stronger `0.114.0` protocol and terminality proof, but no current validated model closes both shared native semantic lanes (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L95`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L110`, `tests/fixtures/adapter_validation/openai/truth_gap.json#L82-L98`).

What the current evidence supports on native OpenAI:

- Runtime truthfulness is one of the stronger rows here. The docs and validation ledger describe native OpenAI as the experimental honest baseline rather than overclaiming parity with stronger runtimes, and the refreshed `0.114.0` packet now records the actual native blocker: no validated model currently closes both the shared positive lane and the shared truth-gap lane (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L81-L95`, `docs/ADAPTER_VALIDATION.md#L223`).
- Boundedness is strong in the narrow sense that native mode is only one App Server turn plus post-hoc stop evaluation, not a hidden loop (`cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `docs/ADAPTERS.md#L99-L105`).
- Post-hoc caller-facing legibility is better than before because native responses now surface explicit `stop_result_class`, `stop_result_detail`, approval-request methods, and task-complete fallback accounting. That makes malformed stop payloads, semantic gate failures, bounded halts, and truthful stuck exits easier to distinguish without changing the underlying host/model blocker (`cortex_ops_cli/openai_app_server_bridge.py#L88-L165`, `cortex_ops_cli/openai_app_server_bridge.py#L418-L511`).

Where native OpenAI still under-realizes the canonical contract:

- Finish-line clarity, evidence clarity, and requirement-contract clarity before failure are absent because native `run` does not call kernel `session_start` and provides no startup preview or evidence expectation (`cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `cortex/core.py#L193-L219`, `cortex/core.py#L469-L565`).
- Exact repair help after failed stop is absent in the lived agent environment. Native mode exposes the stop summary to the caller after the turn rather than giving the agent an in-run repair brief (`cortex_ops_cli/openai_app_server_bridge.py#L366-L397`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`).
- User-facing legibility is only partial: the runtime is honest, but the humane executive layer still arrives mostly after the work is over (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L77-L86`).

Host-limited missing surfaces:

- On the 2026-03-14 evidence base, terminality is again separately proven on the stable `codex-cli 0.114.0` surface. `probe_terminality` reaches terminal bridge JSON, a usable session id, a Stop event, and `payload.stop_fields`, but the same evidence still records `turn_completed_missing_used_task_complete_fallback`, so terminality is not yet a reason to remove the legacy fallback path (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L95`, `docs/ADAPTER_VALIDATION.md#L74-L83`, `tests/fixtures/adapter_validation/openai/install_bootstrap.json#L75-L82`).

Bridge-shaped realization:

- This is scored as moderate but still post-hoc. The bridge reconstructs tool/stop state honestly after the turn, but it does not provide early executive support or one bounded correction in native mode (`cortex_ops_cli/openai_app_server_bridge.py#L315-L397`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`).

Most important blocker on this evidence base:

- Native OpenAI is still not stably closed on one validated semantic surface. On `codex-cli 0.114.0`, fresh repeated `gpt-5.3-codex` positive-lane reruns no longer timed out, but both ended as `missing_challenge_coverage` because `challenge_coverage` was shaped as a list instead of the required category object. Fresh repeated `gpt-5.3-codex` `truth_gap` reruns and confirmatory `gpt-5.2-codex` reruns still collapsed into `failed_stop_contract` because structured stop fields were missing. The blocker is therefore no longer a clean fallback split or a simple timeout story; it is the absence of any currently validated model surface that closes both shared semantic lanes (`tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L110`, `tests/fixtures/adapter_validation/openai/truth_gap.json#L82-L98`, `docs/ADAPTERS.md#L107-L112`, `docs/ADAPTER_VALIDATION.md#L223`).

What would improve faithful realization most next:

- If native OpenAI work resumes, the next meaningful target would be stabilizing the current-model semantic lanes and re-proving truthful `truth_gap` failure on the same validated surface. More protocol plumbing alone would not change the product truth already established by the refreshed `0.114.0` evidence (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L95`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L110`, `tests/fixtures/adapter_validation/openai/truth_gap.json#L82-L98`).

### OpenAI Assisted

Status and evidence basis:

- Status: explicit `Experimental` assisted mode on `codex-cli 0.114.0`; product-real but not a replacement for the native readiness ledger (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L66-L95`, `docs/ADAPTER_VALIDATION.md#L81-L83`).
- Confidence: `Medium`. The code path is clear and the last successful assisted-preview proof is committed, but assisted mode does not populate the shared readiness rows and the fresh six-issue rerun did not produce a new bounded artifact (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`).

What the current evidence supports on assisted OpenAI:

- Finish-line clarity, evidence-contract clarity, and requirement-contract clarity are the strongest OpenAI realization on this evidence base because assisted mode calls kernel `session_start`, renders the completion preview and evidence expectation before the task, and can pass explicit requirement ids into that startup surface. The current `0.114.0` assisted-preview proof also uses the current H2 objective-gap taxonomy rather than only legacy labels (`cortex/core.py#L193-L219`, `cortex/core.py#L469-L565`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L447`, `cortex_ops_cli/openai_app_server_bridge.py#L652-L673`, `openai/OPENAI.md#L66-L79`, `tests/fixtures/adapter_validation/openai/assisted_preview.json#L85-L103`).
- Task salience is scored as strong because the task now appears before the heavier session context in the initial prompt (`cortex_ops_cli/openai_app_server_bridge.py#L413-L431`).
- Exact repair help after failed stop is strong because the one corrective pass centers kernel `repair_targets` and the unresolved gap instead of generic scolding (`cortex_ops_cli/openai_app_server_bridge.py#L527-L564`, `docs/ALPHA_RELEASE_PLAN.md#L552-L579`).
- Truthful stuck and boundedness are near-canonical because the runtime allows only one corrective turn and ends cleanly as completed, stuck, bounded halt, or bounded incomplete (`cortex_ops_cli/openai_app_server_bridge.py#L567-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`, `openai/OPENAI.md#L72-L75`).

Where assisted OpenAI still under-realizes the canonical contract:

- Task salience is better than before but not near-canonical because the heavier session context still resumes immediately after the task (`cortex_ops_cli/openai_app_server_bridge.py#L418-L431`).
- Repair help is strong but not near-canonical because assisted proof is still supplemental rather than a shared readiness row. The closure pass improved the prompt itself: primary repair targets are now separated from residual stop findings, residual evidence keeps source labels, and the generic `reorient` path no longer repeats the same stagnant-gap sentence twice (`cortex_ops_cli/openai_app_server_bridge.py#L564-L689`).
- Kernel-owned meaning vs bridge meaning is strong but not near-canonical because assisted mode necessarily shapes a bounded prompt layer on top of kernel outputs (`docs/ADAPTERS.md#L101-L105`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L555`).

Host-limited missing surfaces:

- Assisted mode is compensating for weak native host/runtime reality, not replacing the product philosophy. The docs say that explicitly, the native validation ledger remains the product-status authority for OpenAI readiness, and the fresh six-issue rerun did not earn a separate assisted readiness row (`docs/ADAPTERS.md#L110-L112`, `openai/OPENAI.md#L81-L95`, `docs/ADAPTER_VALIDATION.md#L81-L83`).
- The latest user-like installed-path comparison on the same `0.114.0` surface also failed to show a reliable strict-close advantage over Cortex native: raw, native, and assisted all solved the task but all emitted noncanonical `STOP_FIELDS_JSON` under an under-specified strict-close prompt (`docs/OPENAI_0_114_USER_FLOW_COMPARISON.md`).

Bridge-shaped realization:

- This is scored as high but bounded. The bridge assembles the startup prompt and one correction pass from kernel-owned outputs while staying inside the Alpha assisted-mode constraints (`docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L431`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`).

Most important blocker on this evidence base:

- Assisted proof still sits outside the shared readiness rows. The remaining limiter is no longer just prompt ambiguity inside the corrective pass; it is also the lack of a user-like installed-path strict-close win over native on current `0.114.0` evidence (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`, `docs/OPENAI_0_114_USER_FLOW_COMPARISON.md`).

What would improve faithful realization most next:

- If assisted OpenAI work resumes, the next clean improvement would not be more corrective-pass shaping. It would be a fresh committed bounded pass plus bounded truthful-failure matrix that also proves a real installed-path strict-close advantage over native, or else proves that supplemental status should remain the ceiling (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`, `docs/OPENAI_0_114_USER_FLOW_COMPARISON.md`).

## Score Audit Appendix

Use this appendix when a future agent needs to answer "why is this row a 2 and not a 3?" without reconstructing the whole document from prose summaries. The audit notes stay coarse on purpose; the evidence column points back to the concrete repo seam.

### Claude Native Score Audit

| Function | Score | Why this score | Key evidence |
| --- | --- | --- | --- |
| Finish-line clarity before failure | 1 | Weak, not absent, because the runtime doc is a real early surface; not higher because startup is static and `SessionStart` is unreliable. | `claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33` |
| Evidence contract clarity before failure | 1 | The runtime doc teaches evidence shapes, but the host does not deliver a dynamic evidence contract before failure. | `claude/CLAUDE.md#L18-L59`, `claude/settings.json#L1-L33` |
| Requirement-contract clarity when explicitly known | 1 | Requirement audit is taught generically in the doc, but explicit known ids are not surfaced dynamically at startup. | `claude/CLAUDE.md#L44-L57`, `cortex/core.py#L124-L129` |
| Task salience relative to support/context | 2 | The task is not buried because Claude adds little startup material, but Cortex also does not provide strong early executive orientation. | `claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33` |
| Exact repair help after failed stop | 1 | Failed stop returns a reason, but not kernel repair targets or a repair-focus brief. | `cortex/hooks/_shared.py#L96-L103`, `cortex/stop_runtime.py#L528-L588` |
| Truthful stuck as a clean exit | 4 | Stuck exits cleanly with `continue=false`, which is the canonical humane outcome here. | `cortex/hooks/_shared.py#L97-L103` |
| Boundedness / non-ritualization | 4 | Claude does not add extra correction loops, repeated reminders, or planner doctrine. | `cortex/hooks/_shared.py#L96-L103`, `claude/settings.json#L1-L33` |
| Kernel-owned meaning vs bridge-authored meaning | 4 | The bridge mostly formats existing kernel decisions instead of inventing new product meaning. | `cortex/hooks/_shared.py#L80-L103`, `docs/ADAPTERS.md#L8-L12` |
| Runtime truthfulness / no overclaim | 4 | Status and caveats are described honestly and explicitly. | `docs/ADAPTERS.md#L60-L64`, `docs/ADAPTER_VALIDATION.md#L222-L222`, `claude/CLAUDE.md#L67-L72` |
| User-facing product legibility | 2 | A user can understand the boundary from the runtime doc, but not the full humane executive layer from the runtime itself. | `claude/CLAUDE.md#L12-L23`, `claude/CLAUDE.md#L67-L72` |
| Future-agent / maintainer teaching clarity | 3 | The caveat and status story are explicit, but the host-limited startup gap still requires some interpretation. | `docs/ADAPTERS.md#L60-L64`, `docs/ADAPTER_VALIDATION.md#L222-L222`, `claude/CLAUDE.md#L69-L71` |

### Gemini Native Score Audit

| Function | Score | Why this score | Key evidence |
| --- | --- | --- | --- |
| Finish-line clarity before failure | 3 | Strong because preview appears before context and before failure; not near-canonical because the evidence contract is still not surfaced dynamically. | `cortex/core.py#L469-L533`, `cortex_ops_cli/gemini_hooks.py#L147-L162`, `gemini/GEMINI.md#L12-L16` |
| Evidence contract clarity before failure | 1 | The doc teaches evidence shapes, but Gemini does not get the assisted-only evidence-expectation surface at startup. | `gemini/GEMINI.md#L18-L34`, `cortex/core.py#L535-L565` |
| Requirement-contract clarity when explicitly known | 1 | Requirement audit is taught, but explicit known ids are not surfaced in the live native path. | `gemini/GEMINI.md#L25-L32`, `cortex/core.py#L124-L129`, `cortex_ops_cli/openai_app_server_bridge.py#L434-L447` |
| Task salience relative to support/context | 3 | The preview is short and precedes heavier context, but the task still lives outside the Cortex startup surface rather than being explicitly balanced inside it. | `cortex_ops_cli/gemini_hooks.py#L147-L159`, `gemini/GEMINI.md#L12-L16` |
| Exact repair help after failed stop | 3 | Gemini gets a short repair focus from kernel targets; not near-canonical because the bridge caps it to two messages. | `cortex_ops_cli/gemini_hooks.py#L89-L121`, `cortex_ops_cli/gemini_hooks.py#L269-L316` |
| Truthful stuck as a clean exit | 4 | Stuck exits cleanly and truthfully without extra retry ritual. | `cortex_ops_cli/gemini_hooks.py#L94-L99` |
| Boundedness / non-ritualization | 4 | No assisted loop, no repeated scolding, no planner shell. | `cortex_ops_cli/gemini_hooks.py#L101-L121`, `docs/ADAPTERS.md#L72-L85` |
| Kernel-owned meaning vs bridge-authored meaning | 3 | Strong kernel ownership remains, but the bridge still selects/caps repair focus and carries retry-watchlist shaping. | `docs/ADAPTERS.md#L72-L76`, `cortex_ops_cli/gemini_hooks.py#L269-L316`, `docs/ADAPTERS.md#L114-L120` |
| Runtime truthfulness / no overclaim | 4 | Status, watchlist, and capabilities are described honestly. | `docs/ADAPTERS.md#L82-L85`, `docs/ADAPTER_VALIDATION.md#L224-L224`, `gemini/GEMINI.md#L42-L49` |
| User-facing product legibility | 3 | Users can feel the startup preview and native repair focus, but the watchlist and capped repair help still make the realization partial. | `gemini/GEMINI.md#L12-L16`, `gemini/GEMINI.md#L42-L49`, `cortex_ops_cli/gemini_hooks.py#L289-L316` |
| Future-agent / maintainer teaching clarity | 3 | The runtime is teachable from docs/status plus code, but the watchlist and capped repair focus still require some runtime-specific interpretation. | `docs/ADAPTERS.md#L114-L124`, `docs/ADAPTER_VALIDATION.md#L224-L224`, `cortex_ops_cli/gemini_hooks.py#L269-L316` |

### OpenAI Native Score Audit

| Function | Score | Why this score | Key evidence |
| --- | --- | --- | --- |
| Finish-line clarity before failure | 0 | Native mode has no startup preview or early executive surface. | `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `cortex/core.py#L469-L533` |
| Evidence contract clarity before failure | 0 | Native mode never renders the assisted-only evidence expectation. | `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `cortex/core.py#L535-L565` |
| Requirement-contract clarity when explicitly known | 0 | Native mode does not call `session_start`, so explicit requirement ids never become a startup contract surface. | `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `cortex/core.py#L124-L129` |
| Task salience relative to support/context | 2 | Cortex does not bury the task because it provides little pre-task material, but that is only partial realization because it also provides little early support. | `cortex_ops_cli/openai_app_server_bridge.py#L591-L625` |
| Exact repair help after failed stop | 0 | There is no in-run repair brief; the stop summary is only forwarded after the turn. | `cortex_ops_cli/openai_app_server_bridge.py#L366-L397`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625` |
| Truthful stuck as a clean exit | 2 | The caller receives truthful stuck metadata, but the agent does not get a clean in-run stuck surface. | `cortex_ops_cli/openai_app_server_bridge.py#L366-L397` |
| Boundedness / non-ritualization | 3 | Native mode is strongly bounded to one turn and one post-hoc stop evaluation, but that boundedness is not paired with humane support. | `cortex_ops_cli/openai_app_server_bridge.py#L591-L625` |
| Kernel-owned meaning vs bridge-authored meaning | 3 | The bridge mostly forwards kernel stop summary honestly, but it still reconstructs runtime state after the fact. | `docs/ADAPTERS.md#L92-L99`, `cortex_ops_cli/openai_app_server_bridge.py#L315-L397` |
| Runtime truthfulness / no overclaim | 4 | The repo now states the native blocker explicitly and honestly. | `docs/ADAPTERS.md#L107-L112`, `docs/ADAPTER_VALIDATION.md#L223-L223`, `openai/OPENAI.md#L79-L86` |
| User-facing product legibility | 2 | The docs explain the runtime honestly, but the lived run still feels mostly post-hoc. | `docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L77-L86` |
| Future-agent / maintainer teaching clarity | 3 | The current blocker is clear because terminality and semantic failure are now split explicitly in the evidence ledger. | `docs/ADAPTER_VALIDATION.md#L74-L83`, `tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100` |

### OpenAI Assisted Score Audit

| Function | Score | Why this score | Key evidence |
| --- | --- | --- | --- |
| Finish-line clarity before failure | 4 | Assisted mode front-loads a short completion preview before the task and context. | `cortex/core.py#L469-L533`, `cortex_ops_cli/openai_app_server_bridge.py#L413-L431` |
| Evidence contract clarity before failure | 4 | Assisted mode is the only runtime that renders the kernel evidence expectation before the task. | `cortex/core.py#L535-L565`, `cortex_ops_cli/openai_app_server_bridge.py#L410-L417` |
| Requirement-contract clarity when explicitly known | 4 | Explicit requirement ids from profile/CLI flow into `session_start` and the startup contract. | `cortex_ops_cli/openai_app_server_bridge.py#L434-L447`, `cortex_ops_cli/openai_app_server_bridge.py#L659-L665`, `openai/OPENAI.md#L68-L71` |
| Task salience relative to support/context | 3 | The task now appears before heavier context, but context still resumes immediately after it. | `cortex_ops_cli/openai_app_server_bridge.py#L413-L431` |
| Exact repair help after failed stop | 3 | Repair targets are primary in the one corrective turn, but residual findings can still be slightly opaque. | `cortex_ops_cli/openai_app_server_bridge.py#L527-L555`, `cortex_ops_cli/openai_app_server_bridge.py#L460-L477` |
| Truthful stuck as a clean exit | 4 | Assisted mode ends cleanly in a truthful stuck state when appropriate. | `cortex_ops_cli/openai_app_server_bridge.py#L577-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L741-L780` |
| Boundedness / non-ritualization | 4 | Assisted mode uses one bounded correction pass and then exits cleanly. | `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `cortex_ops_cli/openai_app_server_bridge.py#L567-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779` |
| Kernel-owned meaning vs bridge-authored meaning | 3 | The bridge shapes startup/correction prompts from kernel outputs, but does not own the underlying stop meaning. | `docs/ADAPTERS.md#L101-L105`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L555` |
| Runtime truthfulness / no overclaim | 4 | Assisted mode is described as explicit, bounded, experimental, and not a native-ledger replacement. | `docs/ADAPTERS.md#L101-L112`, `openai/OPENAI.md#L66-L86` |
| User-facing product legibility | 3 | The runtime difference is visible without reading source, but some residual corrective-pass details still require interpretation. | `docs/ALPHA_RELEASE_PLAN.md#L567-L579`, `openai/OPENAI.md#L66-L75`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L555` |
| Future-agent / maintainer teaching clarity | 3 | The code path, runtime doc, and supplemental proof are explicit, but assisted proof still sits outside the shared readiness rows. | `docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`, `openai/OPENAI.md#L66-L86` |

## Confidence And Evidence Basis

Do not confuse these three things:

- realization score: how faithfully the runtime realizes one canonical Cortex function
- confidence: how strong and current the evidence is for that score
- status: whether the runtime is shipped / watchlist / experimental in the public adapter ledger
- realization and confidence are both ordinal labels, but they measure different things
- confidence is not probabilistic uncertainty and should not be converted into numbers or blended into the realization score

Examples from the current repo:

- OpenAI native has medium confidence in a low realization row: the repo now has explicit `0.114.0` terminality proof plus fresh evidence that no validated model closes both shared semantic lanes, so the runtime remains weak as an early executive environment even though the blocker story is now more precise (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L95`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L110`, `tests/fixtures/adapter_validation/openai/truth_gap.json#L82-L98`, `docs/ADAPTER_VALIDATION.md#L223`).
- Assisted OpenAI has stronger realization than native OpenAI on startup and repair help, but lower overall confidence than shared-harness rows because assisted proof is supplemental rather than a shared readiness row and the latest user-like installed-path comparison does not show a reliable strict-close advantage over native (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`, `docs/OPENAI_0_114_USER_FLOW_COMPARISON.md`).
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

## Maintenance Templates

Use these templates after a runtime, bridge, doc, or validation change. They are meant to make scorecard updates reproducible instead of improvised. They are grounded in the split status authorities in `docs/ADAPTERS.md#L16-L22`, `docs/ADAPTER_VALIDATION.md#L220-L224`, and the current update rules above.

### Template: Score Change

```text
Runtime/mode:
Canonical function row(s):
Old score -> new score:
Old confidence -> new confidence:
Why the realization changed:
Did the lived shipped/public path change?:
Exact evidence:
- file#line-range:
- file#line-range:
Conflicting evidence preserved?:
Status-doc consistency checked against ADAPTERS/ADAPTER_VALIDATION?:
Notes:
```

### Template: Confidence-Only Change

```text
Runtime/mode:
Canonical function row(s):
Score unchanged:
Old confidence -> new confidence:
Why confidence changed without realization change:
Exact new evidence:
- file#line-range:
- file#line-range:
Contradictions or stale evidence still present?:
Notes:
```

### Template: No-Score-Change After Evidence Review

```text
Runtime/mode:
Evidence reviewed:
- file#line-range:
- file#line-range:
Rows reviewed:
Why the score stays the same:
Why confidence does or does not change:
Status-doc consistency checked?:
Notes:
```

### Template: Contradiction Log

```text
Runtime/mode:
Conflicting evidence A:
- file#line-range:
Conflicting evidence B:
- file#line-range:
What differs:
Current score impact:
Current confidence impact:
How the contradiction is preserved publicly:
When to rerun or restudy:
```

### Template: Stale Pending Review

```text
Runtime/mode:
Host/runtime version change:
Previously validated against:
Rows likely affected:
Current score left in place?:
Confidence adjustment, if any:
What evidence is now needed:
Temporary public note:
```

## Update Checklists

Use these checklists before handoff whenever this ledger is touched. They operationalize the evidence and consistency rules above and help keep the ledger methodologically disciplined instead of vibe-driven.

### Structural Completeness Checklist

- [ ] Updated the affected runtime summary or confirmed it does not change
- [ ] Updated the runtime realization matrix row(s) or confirmed they do not change
- [ ] Updated the function-by-runtime visibility grid if any surfaced function changed
- [ ] Updated the score-audit appendix rows for every affected runtime/function score
- [ ] Updated the at-a-glance section if comparative ranking changed
- [ ] Checked `docs/ADAPTERS.md` and `docs/ADAPTER_VALIDATION.md` for status/blocker consistency

### Evidence Quality Checklist

- [ ] Every changed score or runtime-strength claim has exact file + line citations
- [ ] Evidence distinguishes code path, runtime doc, validation artifact, and manual measurement correctly
- [ ] Evidence distinguishes lived runtime change from proof-only change
- [ ] Evidence distinguishes host limitation from Cortex self-inflicted under-realization
- [ ] OpenAI-style availability vs semantic failure classes stay separated when relevant

### Drift-Prevention Checklist

- [ ] No score was raised only because more intervention or more prompt material exists
- [ ] No score was raised only because confidence improved
- [ ] No bridge-shaped compensation was mistaken for new kernel-owned meaning
- [ ] Contradictory evidence is preserved explicitly, not flattened
- [ ] Host/runtime version staleness was reviewed

### Public-Legibility / Public-Honesty Checklist

- [ ] A public reader can still tell what each runtime actually gets
- [ ] Native vs assisted still reads as one product, not two philosophies
- [ ] Current weakness and host limitation remain explicit where real
- [ ] The update does not read like marketing or aspiration
- [ ] The document remains usable without reading the source first

## Public Interpretation Note

Lower score does not always mean weaker kernel design. Sometimes it means the host surface does not give Cortex the same hooks or startup surfaces. Claude is the clearest example: the truthful boundary is strong, but early dynamic support is limited by unreliable `SessionStart` (`claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L33`, `docs/ADAPTER_VALIDATION.md#L222-L223`).

Likewise, assisted mode can realize more of the same product without becoming a different philosophy. OpenAI assisted is not "another Cortex." It is a fuller realization of the kernel-owned humane executive contract on a weaker native host surface (`docs/ADAPTERS.md#L99-L112`, `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `openai/OPENAI.md#L66-L75`).
