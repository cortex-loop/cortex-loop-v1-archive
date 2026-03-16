# Cortex Realization Model

This is Cortex's canonical realization ledger.

Ledger metadata:

- Last revised: 2026-03-16.
- Comparative claims in this document are anchored to this evidence window unless a runtime summary says otherwise:
  - Claude native: current shared-harness basis `claude-code 2.1.76` / `claude-sonnet-4-6`, last full shared-harness validation 2026-03-15; the current March 16 Phase 9 pair then adds one route-valid `localized_edit/light` Cortex row that ended `completed` and preserves Claude as the strongest truthful-stop lane (`docs/ADAPTER_VALIDATION.md#L222`, `tests/fixtures/adapter_validation/claude/pass_minimal.json`, `tests/fixtures/audits/net_positive_phase9_claude_current_pair.json`).
  - Gemini native: committed readiness row still anchored to `gemini-cli 0.32.0` / `gemini-2.5-flash`, last full shared-harness validation 2026-03-06; the March 15 critique audit preserved mixed `0.33.1` spotchecks, and the current March 16 Phase 9 pair now adds one route-valid `localized_edit/strict` Cortex row that still ended `failed_invariants` (`docs/ADAPTER_VALIDATION.md#L224`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`, `tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json`).
  - OpenAI native and assisted: committed readiness rows still anchored to `codex-cli 0.111.0` / `gpt-5.2-codex`, last full shared-harness validation 2026-03-09; the March 15 critique audit preserved mixed latest-local spotchecks, and the March 16 Phase 9 packet now adds one row-capturable assisted shared-harness pair with a bounded corrective pass while native OpenAI remains blocked/non-row-capturable for current product-proof weight (`docs/ADAPTER_VALIDATION.md#L223`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`, `tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`, `tests/fixtures/audits/net_positive_phase9_current_packet.json`).
- The current Phase 9 proof endpoint is landed-withheld rather than earned-positive: `tests/fixtures/audits/net_positive_phase9_current_packet.json` and `tests/fixtures/audits/net_positive_phase9_rerun_readiness.json` now record Phase 9 as `landed` while keeping the product claim `withheld_not_yet_earned`.
- This checked-out realization ledger is the final archival v1 realization reference point for that truthful-withheld endpoint.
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

- On code path, older committed live proof, and the new March 16 current pair, OpenAI assisted still has the fullest intended humane-support realization. The lane is now current and row-capturable again, but it still ended `failed_challenges` / `bounded_incomplete` and remains supplemental-only rather than a clean current product-proof anchor (`docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`, `tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`, `cortex/core.py#L469-L565`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L431`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`).
- On older committed shared-harness proof, Gemini native remains the strongest native humane-support realization. The current March 16 route-valid `0.33.1` pair is cleaner than the March 15 route-misaligned story, but it still ended `failed_invariants`, so current live confidence remains mixed rather than cleanly revalidated (`docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`, `tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json`, `cortex_ops_cli/gemini_hooks.py#L130-L162`, `cortex_ops_cli/gemini_hooks.py#L269-L316`, `gemini/GEMINI.md#L12-L18`).
- In that same narrative synthesis, Claude native currently shows the strongest truthful stop boundary. Its lived environment is thinner than Gemini's, but the stop path is still the most direct and least bridge-shaped of the shipped runtimes, and the current March 16 pair still closed `completed` on the route-valid easy-task lane (`cortex/hooks/_shared.py#L96-L103`, `docs/ADAPTERS.md#L60-L64`, `docs/ADAPTER_VALIDATION.md#L222-L222`, `tests/fixtures/audits/net_positive_phase9_claude_current_pair.json`).
- OpenAI native is still the weakest runtime on this evidence base, but the current truth is now mixed rather than cleanly “terminality solved, semantics only”: older committed evidence isolated semantic strict close, while fresh latest-local spotchecks on the same nominal version were worse and did not consistently reach recoverable terminal stop transport (`docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`).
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
| Finish-line clarity before failure | 2 | 3 | 0 | 4 |
| Evidence contract clarity before failure | 2 | 2 | 0 | 4 |
| Requirement-contract clarity when explicitly known | 1 | 1 | 0 | 4 |
| Task salience relative to support/context | 3 | 3 | 2 | 3 |
| Exact repair help after failed stop | 1 | 3 | 0 | 3 |
| Truthful stuck as a clean exit | 4 | 4 | 2 | 4 |
| Boundedness / non-ritualization | 4 | 4 | 3 | 4 |
| Kernel-owned meaning vs bridge-authored meaning | 4 | 3 | 3 | 3 |
| Runtime truthfulness / no overclaim | 4 | 4 | 4 | 4 |
| User-facing product legibility | 3 | 3 | 2 | 3 |
| Future-agent / maintainer teaching clarity | 3 | 3 | 3 | 3 |

## Function-By-Runtime Visibility Grid

This grid is for quick scanning. It answers "which runtime gets which function?" The detailed scores remain in the matrix and per-runtime summaries.

| Runtime surface | Claude native | Gemini native | OpenAI native | OpenAI assisted | Ownership and evidence |
| --- | --- | --- | --- | --- | --- |
| Completion preview at startup | Yes | Yes | No | Yes | Kernel preview is created in `cortex/core.py`; Claude now renders it through `SessionStart` in `cortex/hooks/_shared.py`, wires that hook in `claude/settings.json`, and has current shared-harness emission proof in `tests/fixtures/adapter_validation/claude/pass_minimal.json` and `tests/fixtures/adapter_validation/claude/adapter_caveat.json`; Gemini and assisted OpenAI continue to render the same kernel preview through their native bridges. |
| Evidence expectation at startup | No | No | No | Yes | Kernel evidence expectation exists only for assisted runtime in `cortex/core.py#L535-L565`; it is rendered in the assisted prompt at `cortex_ops_cli/openai_app_server_bridge.py#L410-L417`. |
| Explicit requirement-contract support when ids are known | Generic only | Generic only | No startup surface | Yes | Requirement ids enter kernel `SessionStart` in `cortex/core.py#L124-L129`; completion preview includes requirement-contract language in `cortex/core.py#L507-L515`; assisted OpenAI reads explicit ids from profile/CLI in `cortex_ops_cli/openai_app_server_bridge.py#L434-L447`, `cortex_ops_cli/openai_app_server_bridge.py#L659-L665`, and `openai/OPENAI.md#L68-L71`. |
| Task shown before heavier Cortex support | Mostly yes; preview is short and context follows | Mostly yes; preview is short and context follows | Yes because Cortex adds no early support | Yes | Assisted prompt order is explicit at `cortex_ops_cli/openai_app_server_bridge.py#L413-L431`; Gemini `additionalContext` prepends the preview before context at `cortex_ops_cli/gemini_hooks.py#L147-L159`; Claude now does the same through `SessionStart` in `cortex/hooks/_shared.py` and the installed `.claude/settings.json`; native OpenAI has no startup path in `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`. |
| Recurring per-turn Part B anchor | No | High-friction only | No | No | Gemini `BeforeAgent` adds Part B only when current session route state is not low-friction, and suppresses it for `reflex/light` and `localized_edit/light` turns in `cortex_ops_cli/gemini_hooks.py`; Part B is still the second element of the base executive function at `cortex/executive.py#L77-L82`. |
| Exact repair focus after failed stop | Yes, capped brief | Yes, capped brief | No in-run repair brief | Yes | Kernel repair targets are built in `cortex/stop_runtime.py#L528-L588`; Claude `Stop` now renders a short repair focus from those targets on blocked `repair` / `reorient` outcomes in `cortex/hooks/_shared.py` with unit-test proof in `tests/test_hooks.py`; Gemini renders a short repair focus from kernel targets at `cortex_ops_cli/gemini_hooks.py#L89-L121` and `cortex_ops_cli/gemini_hooks.py#L269-L316`; assisted correction prompt centers repair targets at `cortex_ops_cli/openai_app_server_bridge.py#L527-L555`. |
| Only compressed failure text | Partial | Partial | Yes | Partial | Claude failure output is now `reason` or `stopReason` plus, on repairable blocked stops, a capped repair brief in `cortex/hooks/_shared.py`; Gemini still caps repair messages at two in `cortex_ops_cli/gemini_hooks.py#L269-L285`; native OpenAI surfaces stop summary to the caller after the turn in `cortex_ops_cli/openai_app_server_bridge.py#L366-L397`; assisted OpenAI still has residual findings after repair targets at `cortex_ops_cli/openai_app_server_bridge.py#L546-L555`. |
| Static runtime-doc framing because startup surface is unavailable | Fallback only on regressed builds | No | No | No | Claude still ships a runtime doc, but the current profile now installs `SessionStart`; the doc is the fallback surface if a future or older Claude build regresses startup emission (`claude/CLAUDE.md`, `claude/settings.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`). |
| One bounded correction pass | No | No | No | Yes | Assisted mode is bounded in the product plan at `docs/ALPHA_RELEASE_PLAN.md#L531-L579`; implementation is one corrective turn at `cortex_ops_cli/openai_app_server_bridge.py#L567-L588` and `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`; runtime doc says the same at `openai/OPENAI.md#L66-L75`. |
| Mostly post-hoc audit | No | No | Yes | No | Native OpenAI runs one turn and only then reconstructs summary/stop in `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`; assisted OpenAI and Gemini both expose earlier surfaces, while Claude still has live hook boundaries even with limited startup support. |
| Truthful stuck exits cleanly | Yes | Yes | Partial | Yes | Claude uses `continue=false` on stuck at `cortex/hooks/_shared.py#L97-L103`; Gemini does the same at `cortex_ops_cli/gemini_hooks.py#L94-L99`; assisted terminal states include `stuck` at `cortex_ops_cli/openai_app_server_bridge.py#L577-L588`; native OpenAI forwards stuck metadata in bridge response at `cortex_ops_cli/openai_app_server_bridge.py#L374-L397` but does not provide an in-run clean-exit surface. |

## Per-Runtime Summaries

### Claude Native

Status and evidence basis:

- Status: `Shipped`; the current shared-harness Claude evidence is now `claude-code 2.1.76` on 2026-03-15, including the dedicated `adapter_caveat` seam lane (`docs/ADAPTER_VALIDATION.md#L222`, `tests/fixtures/adapter_validation/claude/pass_minimal.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`).
- Confidence: `High` for truthful stop-boundary behavior and for startup/failure support on the current Claude build; `Medium` across build drift because cross-build Claude behavior is still version-sensitive rather than multi-build-proven.

What the current evidence supports on Claude:

- The current evidence supports a clean truthful stop boundary, including truthful stuck and halt exits, because the Claude hook bridge maps kernel `Stop` results directly to `continue=false` or blocked completion without adding retry doctrine (`cortex/hooks/_shared.py#L96-L103`).
- The current evidence also supports real startup preview delivery on the current Claude build: the shipped profile wires `SessionStart`, the Claude native formatter now returns startup `additionalContext`, the shared-harness pass lane captured startup `SessionStart`, and the `adapter_caveat` lane captured both `SessionStart.source = startup` and `resume` on one session (`claude/settings.json`, `cortex/hooks/_shared.py`, `tests/fixtures/adapter_validation/claude/pass_minimal.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`).
- Failure-side post-tool support is now real on the current Claude build: the adapter normalizes `PostToolUseFailure`, the native formatter returns narrow additional context for that event, and the `adapter_caveat` lane captured failure-side tool handling with `payload.hook_event_name = PostToolUseFailure` and `status = error` on a failing Bash call (`cortex/adapters.py`, `cortex/hooks/_shared.py`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`).
- The current malformed-stop evidence on Claude is now stronger but different: on `2.1.76`, the shared malformed-stop prompt no longer produced a missing structured-stop payload. Claude refused the request and exited through truthful structured `stuck`, which still preserves the boundary honestly (`tests/fixtures/adapter_validation/claude/structured_gap.json`, `tests/fixtures/adapter_validation/claude/structured_gap.session_events.json`).
- Boundedness stays high on this evidence base because Claude does not add assisted loops or recurring startup shaping (`cortex/hooks/_shared.py#L96-L103`, `claude/settings.json#L1-L33`).
- Runtime truthfulness also scores well because the public status and caveat language stay aligned with the shipped surface (`docs/ADAPTERS.md#L46-L64`, `docs/ADAPTER_VALIDATION.md#L222-L223`, `claude/CLAUDE.md#L67-L72`).

Where Claude still under-realizes the canonical contract:

- Finish-line clarity and evidence clarity before failure are now better than the older evidence window, but still not as strong as Gemini or assisted OpenAI because Claude has one startup preview only: no recurring Part B anchor, no startup evidence-expectation lane, and no explicit requirement-id channel from the shipped profile (`cortex/core.py`, `claude/settings.json`, `claude/CLAUDE.md`).
- Exact repair help is now better but still capped: Claude `Stop` can attach a short kernel-derived repair focus on blocked `repair` / `reorient` outcomes, but it still has no bounded corrective turn and no recurring anchor (`cortex/hooks/_shared.py`, `tests/test_hooks.py`, `cortex/stop_runtime.py#L528-L588`).
- User-facing legibility is improved because the startup surface is now dynamic on current Claude builds and blocked repairable stops can now surface a short repair focus, but it is still less legible than Gemini because Claude has no recurring Part B anchor or bounded corrective pass (`claude/CLAUDE.md`, `docs/ADAPTERS.md`, `cortex/hooks/_shared.py`, `tests/test_hooks.py`).

Host-limited missing surfaces:

- Claude still lacks a recurring Part B anchor and a bounded corrective pass after failed stop. The stop bridge now attaches a short repair brief on repairable blocked outcomes, and a current-build supplemental probe now proves that host rendering path live, but startup and failure-side support still remain version-sensitive across Claude builds rather than multi-build-proven (`cortex/hooks/_shared.py`, `tests/test_hooks.py`, `claude/settings.json`, `tests/fixtures/adapter_validation/claude/pass_minimal.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`, `tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.json`).

Bridge-shaped realization:

- This is scored as minimal. Claude stays close to the kernel boundary because the runtime bridge mostly formats existing stop outcomes and tool decisions instead of composing a broader executive layer (`cortex/hooks/_shared.py#L80-L103`).

Most important blocker on this evidence base:

- No bounded corrective pass or recurring anchor, plus remaining cross-build sensitivity on startup/failure seams. Claude now has a live-proven short repair brief, but Gemini still realizes humane support more fully on this evidence base (`cortex/hooks/_shared.py`, `tests/test_hooks.py`, `cortex/stop_runtime.py`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`, `tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.hook_outputs.json`).

What would improve faithful realization most next:

- The Phase B supplemental probes and latest-surface addendum are now done, and Phase C adds one strictly observational seam: current local Claude has real `PermissionRequest`, `SessionStart(source=clear)`, `SessionStart(source=compact)`, and `PostCompact` surfaces; the same supplemental lifecycle probe also captured `InstructionsLoaded` with real session ids on the shipped profile, which records that host payload into session events as fail-open telemetry only; and the rest of the current official Claude hooks surface is explicitly classified non-shipping on this evidence base (`PreCompact` probe-only; notification / worktree / session-end / setup surfaces docs-only; prompt / elicitation / multi-agent surfaces rejected for now). That still does not earn a broader shipped seam by itself, so the next honest Claude work remains “no adapter change until a specific kernel-preserving gain appears” rather than more hook accumulation (`docs/ADAPTERS.md`, `docs/ADAPTER_VALIDATION.md`, `tests/fixtures/adapter_validation/claude/probe_permission_path.json`, `tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.json`).

### Gemini Native

Status and evidence basis:

- Status: committed `Shipped with watchlist` row remains anchored to `gemini-cli 0.32.0`, last full shared-harness validation 2026-03-06; the March 15 critique audit preserved mixed `0.33.1` latest-local spotchecks, and the March 16 current Phase 9 pair now adds one route-valid `localized_edit/strict` row that still ended `failed_invariants` (`docs/ADAPTER_VALIDATION.md#L224`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json`).
- Confidence: `Medium` overall. The older committed row still supports strong startup preview and truthful boundary realization, and the current March 16 pair improves route validity, but the live strict-close story is still mixed rather than cleanly reproduced (`docs/ADAPTER_VALIDATION.md#L224`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json`).

What the current evidence supports on Gemini:

- Finish-line clarity before failure is scored as strong because Gemini `SessionStart` prepends a short kernel-owned completion preview before heavier context, and `BeforeAgent` now carries only Part B on higher-friction turns while suppressing that recurring anchor for low-friction route state (`cortex/core.py`, `cortex_ops_cli/gemini_hooks.py`, `gemini/GEMINI.md`).
- Evidence contract clarity before failure is now partial rather than weak because non-low-friction native preview now explicitly says valid evidence must use repo-relative refs or `cmd:` markers and rejects pytest node ids or prose-only summaries before failure, even though Gemini still lacks the fuller assisted-only evidence-expectation surface (`cortex/core.py#L535-L565`, `gemini/GEMINI.md#L12-L18`).
- Exact repair help after failed stop is stronger than Claude or native OpenAI on this evidence base because Gemini renders a short repair focus from kernel `repair_targets` on repairable failed stops (`cortex/stop_runtime.py#L528-L588`, `cortex_ops_cli/gemini_hooks.py#L89-L121`, `cortex_ops_cli/gemini_hooks.py#L269-L316`).
- Truthful stuck and boundedness remain strong because Gemini exits cleanly on stuck/halt and does not add extra correction loops (`cortex_ops_cli/gemini_hooks.py#L94-L99`, `cortex_ops_cli/gemini_hooks.py#L101-L121`, `docs/ADAPTERS.md#L72-L85`).
- The current March 16 Phase 9 pair now sits beside both the older committed row and the March 15 critique audit: the native row is route-valid for `localized_edit/strict`, but it still ended `failed_invariants` with one remaining repair target, so the product claim remains withheld (`tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json`, `tests/fixtures/audits/net_positive_phase9_current_packet.json`).

Where Gemini still under-realizes the canonical contract:

- Evidence contract clarity before failure is better than the older audit window because the startup preview now includes a short evidence-validity reminder, but it still under-realizes the assisted path because Gemini does not get the fuller startup evidence-expectation surface (`cortex/core.py#L535-L565`, `gemini/GEMINI.md#L12-L18`, `cortex_ops_cli/gemini_hooks.py#L147-L162`).
- Requirement-contract clarity stays generic because Gemini does not surface explicit known requirement ids the way assisted OpenAI can (`cortex/core.py#L124-L129`, `cortex/core.py#L507-L515`, `cortex_ops_cli/openai_app_server_bridge.py#L434-L447`).
- Repair help is strong but not near-canonical because Gemini caps the repair brief at the first two unique repair-target messages; the score is held down by that compression on multi-gap failures (`cortex_ops_cli/gemini_hooks.py#L269-L285`).

Host-limited missing surfaces:

- None of the main remaining gaps read as plainly host-blocked on this evidence base. The watchlist is host/runtime-specific, but the main repair-focus compression is bridge shaping rather than kernel absence (`docs/ADAPTERS.md#L84-L85`, `cortex_ops_cli/gemini_hooks.py#L269-L285`).

Bridge-shaped realization:

- This is scored as moderate. Gemini renders kernel meaning natively and adds fallback guards for retry-state quirks, but it still selects and caps repair help in the bridge (`docs/ADAPTERS.md#L72-L76`, `cortex_ops_cli/gemini_hooks.py#L269-L316`, `docs/ADAPTERS.md#L114-L120`).

Most important blocker on this evidence base:

- On the older committed row, multi-gap failed stops can still hide later actionable repair meaning because the Gemini bridge only keeps the first two repair-target messages. On the current latest-local evidence, the stronger blocker is that even the route-valid March 16 strict-close lane still ended `failed_invariants`, so the shared positive lane remains mixed rather than earned (`cortex_ops_cli/gemini_hooks.py#L269-L285`, `tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json`, `tests/fixtures/audits/net_positive_phase9_current_packet.json`).

What would improve faithful realization most next:

- If Gemini work resumes, the cleanest next move would be better prioritization of kernel-derived repair targets without adding planner-like weight. More messages by default would risk violating bounded, humane failure help (`cortex_ops_cli/gemini_hooks.py#L269-L316`, `docs/ALPHA_RELEASE_PLAN.md#L543-L549`).

### OpenAI Native

Status and evidence basis:

- Status: committed `Experimental` row remains anchored to `codex-cli 0.111.0`, last full shared-harness validation 2026-03-09; fresh 2026-03-15 latest-local spotchecks on the same nominal version are mixed and do not replace that row (`docs/ADAPTER_VALIDATION.md#L223`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`).
- Confidence: `Medium`. The repo still has committed terminality-plus-semantic evidence, but fresh latest-local spotchecks on the same nominal build were worse and must now be preserved as conflicting evidence (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L110`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`).

What the current evidence supports on native OpenAI:

- Runtime truthfulness is one of the stronger rows here. The docs and validation ledger describe native OpenAI as the experimental honest baseline rather than overclaiming parity with stronger runtimes (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L77-L86`, `docs/ADAPTER_VALIDATION.md#L223`).
- Boundedness is strong in the narrow sense that native mode is only one App Server turn plus post-hoc stop evaluation, not a hidden loop (`cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `docs/ADAPTERS.md#L99-L105`).
- Fresh 2026-03-15 latest-local audit evidence must now be read alongside the older committed row: truthful negative lanes again omitted recoverable structured stop transport, and the current positive lane fixed the file and passed the target test without ever reaching terminal `Stop` (`docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`).

Where native OpenAI still under-realizes the canonical contract:

- Finish-line clarity, evidence clarity, and requirement-contract clarity before failure are absent because native `run` does not call kernel `session_start` and provides no startup preview or evidence expectation (`cortex_ops_cli/openai_app_server_bridge.py#L591-L625`, `cortex/core.py#L193-L219`, `cortex/core.py#L469-L565`).
- Exact repair help after failed stop is absent in the lived agent environment. Native mode exposes the stop summary to the caller after the turn rather than giving the agent an in-run repair brief (`cortex_ops_cli/openai_app_server_bridge.py#L366-L397`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`).
- User-facing legibility is only partial: the runtime is honest, but the humane executive layer still arrives mostly after the work is over (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L77-L86`).

Host-limited missing surfaces:

- On the 2026-03-09 committed row, the blocker is no longer terminality. But the fresh 2026-03-15 latest-local audit shows that same nominal version has regressed into mixed terminal behavior on the shared positive lane, so current latest-local OpenAI must be treated as contradictory rather than cleanly terminality-solved (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`).

Bridge-shaped realization:

- This is scored as moderate but still post-hoc. The bridge reconstructs tool/stop state honestly after the turn, but it does not provide early executive support or one bounded correction in native mode (`cortex_ops_cli/openai_app_server_bridge.py#L315-L397`, `cortex_ops_cli/openai_app_server_bridge.py#L591-L625`).

Most important blocker on this evidence base:

- The honest blocker is now split. On the older committed row, positive strict close still fails semantically at the challenge gate after terminality is proven. On the fresh latest-local row, the stronger blocker is that the current positive lane did not reach terminal stop at all, even after the file fix and passing target test (`tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`).

What would improve faithful realization most next:

- If native OpenAI work resumes, the next meaningful target would be semantic strict-close help around the challenge gate. More availability probing on the same stable surface would not change the product truth established by the current evidence (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`).

### OpenAI Assisted

Status and evidence basis:

- Status: explicit `Experimental` assisted mode on `codex-cli 0.111.0`; product-real but not a replacement for the native readiness ledger. The March 15 critique audit preserves the mixed stalled spotcheck, and the March 16 current Phase 9 pair now adds one row-capturable assisted shared-harness lane with a bounded corrective pass, without turning that lane into native-substitutive product proof (`docs/ADAPTERS.md#L99-L112`, `openai/OPENAI.md#L66-L88`, `docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`).
- Confidence: `Medium`. The code path is clear, the older assisted-preview proof is still committed, and the March 16 current pair now proves a row-capturable bounded corrective pass on the shared harness, but the current close is still mixed and supplemental-only (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`).

What the current evidence supports on assisted OpenAI:

- Finish-line clarity, evidence-contract clarity, and requirement-contract clarity are the strongest OpenAI realization on this evidence base because assisted mode calls kernel `session_start`, renders the completion preview and evidence expectation immediately after the user task and before the heavier session context, and can pass explicit requirement ids into that startup surface (`cortex/core.py#L193-L219`, `cortex/core.py#L469-L565`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L447`, `cortex_ops_cli/openai_app_server_bridge.py#L652-L673`, `openai/OPENAI.md#L66-L75`).
- Task salience is scored as strong because the task now appears before both the startup support surfaces and the heavier session context in the initial prompt (`cortex_ops_cli/openai_app_server_bridge.py#L413-L431`).
- Exact repair help after failed stop is strong because the one corrective pass centers kernel `repair_targets` and the unresolved gap instead of generic scolding (`cortex_ops_cli/openai_app_server_bridge.py#L527-L564`, `docs/ALPHA_RELEASE_PLAN.md#L552-L579`).
- Truthful stuck and boundedness are near-canonical because the runtime allows only one corrective turn and ends cleanly as completed, stuck, bounded halt, or bounded incomplete (`cortex_ops_cli/openai_app_server_bridge.py#L567-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`, `openai/OPENAI.md#L72-L75`).
- The March 15 critique audit still limits how strongly the older live story can be read, but the current March 16 pair now proves the startup surfaces plus one bounded corrective pass on the shared harness and preserves the real current failure shape: `failed_challenges` / `bounded_incomplete` with one remaining repair target (`docs/MODEL_KERNEL_ADAPTER_AUDIT.md`, `tests/fixtures/audits/model_kernel_adapter_audit.json`, `tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`).

Where assisted OpenAI still under-realizes the canonical contract:

- Task salience is better than before but not near-canonical because the heavier session context still resumes immediately after the task (`cortex_ops_cli/openai_app_server_bridge.py#L418-L431`).
- Repair help is strong but not near-canonical because residual evidence-only findings can still lose source context and `reorient` can repeat the same stagnant-gap message twice; the score is held down by those remaining clarity costs (`cortex_ops_cli/openai_app_server_bridge.py#L460-L477`, `cortex_ops_cli/openai_app_server_bridge.py#L535-L555`).
- Kernel-owned meaning vs bridge meaning is strong but not near-canonical because assisted mode necessarily shapes a bounded prompt layer on top of kernel outputs (`docs/ADAPTERS.md#L101-L105`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L555`).

Host-limited missing surfaces:

- Assisted mode is compensating for weak native host/runtime reality, not replacing the product philosophy. The docs say that explicitly, and the native validation ledger remains the product-status authority for OpenAI readiness (`docs/ADAPTERS.md#L110-L112`, `openai/OPENAI.md#L79-L86`, `docs/ADAPTER_VALIDATION.md#L81-L83`).

Bridge-shaped realization:

- This is scored as high but bounded. The bridge assembles the startup prompt and one correction pass from kernel-owned outputs while staying inside the Alpha assisted-mode constraints (`docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `cortex_ops_cli/openai_app_server_bridge.py#L400-L431`, `cortex_ops_cli/openai_app_server_bridge.py#L527-L588`, `cortex_ops_cli/openai_app_server_bridge.py#L692-L779`).

Most important blocker on this evidence base:

- The current assisted lane is now row-capturable, but it still ends bounded incomplete and remains supplemental-only rather than a clean product-proof anchor or a substitute for native OpenAI truth (`tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`, `tests/fixtures/audits/net_positive_phase9_current_packet.json`).

What would improve faithful realization most next:

- If assisted OpenAI work resumes, the next clean improvement would be a cleaner close on the current shared-harness lane without turning assisted evidence into a substitute for native OpenAI truth (`tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json`, `tests/fixtures/audits/net_positive_phase9_current_packet.json`).

## Score Audit Appendix

Use this appendix when a future agent needs to answer "why is this row a 2 and not a 3?" without reconstructing the whole document from prose summaries. The audit notes stay coarse on purpose; the evidence column points back to the concrete repo seam.

### Claude Native Score Audit

| Function | Score | Why this score | Key evidence |
| --- | --- | --- | --- |
| Finish-line clarity before failure | 2 | Partial because Claude now gets a live startup completion preview, but it is still a single preview with no recurring anchor or evidence-expectation lane. | `cortex/core.py#L472-L533`, `cortex/hooks/_shared.py#L122-L140`, `tests/fixtures/adapter_validation/claude/pass_minimal.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json` |
| Evidence contract clarity before failure | 2 | Partial because the startup preview now teaches the stop marker, challenge coverage, truth claims, and invariant expectations before failure, but Claude still lacks the assisted-only evidence-expectation surface. | `cortex/core.py#L472-L565`, `cortex/hooks/_shared.py#L122-L140`, `tests/fixtures/adapter_validation/claude/pass_minimal.json` |
| Requirement-contract clarity when explicitly known | 1 | Requirement audit is clearer than before through the startup preview, but explicit known ids are still not surfaced dynamically through the shipped Claude profile. | `cortex/core.py#L507-L515`, `cortex/core.py#L124-L129`, `claude/CLAUDE.md#L44-L57` |
| Task salience relative to support/context | 3 | The task now appears before heavier Cortex context because Claude receives the short startup preview first, but the longer context still follows immediately after it. | `cortex/core.py#L472-L533`, `cortex/hooks/_shared.py#L122-L140`, `tests/fixtures/adapter_validation/claude/pass_minimal.json` |
| Exact repair help after failed stop | 2 | Failed stop now returns a short capped repair brief from kernel `repair_targets` on blocked `repair` / `reorient` outcomes, and a current-build supplemental Claude probe now proves the host renders that brief live, but it still has no bounded corrective pass. | `cortex/hooks/_shared.py`, `tests/test_hooks.py`, `cortex/stop_runtime.py#L528-L588`, `tests/fixtures/adapter_validation/claude/probe_stop_repair_brief.hook_outputs.json` |
| Truthful stuck as a clean exit | 4 | Stuck exits cleanly with `continue=false`, which remains the canonical humane outcome here. | `cortex/hooks/_shared.py#L97-L103`, `tests/fixtures/adapter_validation/claude/truth_gap.json` |
| Boundedness / non-ritualization | 3 | Claude still does not add bridge-owned correction loops, repeated reminders, or planner doctrine, and ordinary current minimal-task runs stayed source-only. But boundedness is now explicitly mixed rather than clean: a new proof-pressure lane still made current Claude+Cortex widen scope into test edits and close `completed`, even though the default-lane symptom is mostly stop-evidence self-repair turns. | `cortex/hooks/_shared.py#L96-L103`, `claude/settings.json#L1-L57`, `docs/CLAUDE_BOUNDEDNESS_POSTMORTEM.md`, `tests/fixtures/postmortem/claude_boundedness_postmortem.json` |
| Kernel-owned meaning vs bridge-authored meaning | 4 | The bridge mostly formats existing kernel decisions instead of inventing new product meaning. | `cortex/hooks/_shared.py#L80-L103`, `docs/ADAPTERS.md#L8-L12` |
| Runtime truthfulness / no overclaim | 4 | Status, validation, and realization notes now describe the current `2.1.76` surface and the malformed-stop nuance explicitly instead of leaning on stale absence claims. | `docs/ADAPTERS.md#L60-L64`, `docs/ADAPTER_VALIDATION.md#L222-L223`, `tests/fixtures/adapter_validation/claude/structured_gap.json` |
| User-facing product legibility | 3 | Users now get live startup orientation plus clear runtime docs, and blocked repairable stops can surface a short repair focus, but Claude still lacks a recurring anchor and bounded corrective pass. | `claude/CLAUDE.md#L12-L24`, `tests/test_hooks.py`, `tests/fixtures/adapter_validation/claude/pass_minimal.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json` |
| Future-agent / maintainer teaching clarity | 3 | The current artifact set now teaches the real startup/resume/failure seams directly, though cross-build Claude variance still requires explicit caution. | `docs/ADAPTERS.md#L60-L64`, `docs/ADAPTER_VALIDATION.md#L222-L223`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json` |

### Gemini Native Score Audit

| Function | Score | Why this score | Key evidence |
| --- | --- | --- | --- |
| Finish-line clarity before failure | 3 | Strong because preview appears before context and before failure; not near-canonical because the evidence contract is still not surfaced dynamically. | `cortex/core.py#L469-L533`, `cortex_ops_cli/gemini_hooks.py#L147-L162`, `gemini/GEMINI.md#L12-L16` |
| Evidence contract clarity before failure | 2 | Partial because Gemini native preview now gives one concise evidence-validity reminder before failure, even though it still lacks the fuller assisted-only evidence-expectation surface. | `gemini/GEMINI.md#L12-L18`, `cortex/core.py#L535-L565` |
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
| Finish-line clarity before failure | 4 | Assisted mode shows a short completion preview immediately after the user task and before the heavier session context. | `cortex/core.py#L469-L533`, `cortex_ops_cli/openai_app_server_bridge.py#L413-L431` |
| Evidence contract clarity before failure | 4 | Assisted mode is the only runtime that renders the kernel evidence expectation immediately after the user task and before the heavier session context. | `cortex/core.py#L535-L565`, `cortex_ops_cli/openai_app_server_bridge.py#L410-L417` |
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

- OpenAI native has high confidence in a low realization row: the repo now has explicit terminality-pass and semantic strict-fail evidence, so confidence in the blocker is high even though the runtime is weak as an early executive environment on the 2026-03-09 evidence base (`tests/fixtures/adapter_validation/openai/probe_terminality.json#L65-L90`, `tests/fixtures/adapter_validation/openai/pass_minimal.json#L82-L100`, `docs/ADAPTER_VALIDATION.md#L223`).
- Assisted OpenAI has stronger realization than native OpenAI on startup and repair help, but lower overall confidence than shared-harness rows because assisted proof is supplemental rather than a shared readiness row (`docs/ADAPTER_VALIDATION.md#L81-L83`, `docs/ADAPTERS.md#L101-L112`).
- Claude can still gain teaching clarity from its runtime doc even now that startup preview is live, because that doc remains the fallback surface on regressed builds and still explains the stop contract and runtime boundaries (`claude/CLAUDE.md`, `claude/settings.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`).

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
   - If only runtime-doc framing improved, raise realization only for teaching/legibility rows and only when that doc is part of the lived runtime surface. Claude remains the example runtime here, but now as a fallback/readability surface alongside live `SessionStart`, not as a substitute for startup support (`claude/CLAUDE.md`, `claude/settings.json`, `tests/fixtures/adapter_validation/claude/adapter_caveat.json`).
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

Lower score does not always mean weaker kernel design. Sometimes it means the host surface does not give Cortex the same hooks or startup surfaces in a way the shipped profile can use cleanly. Claude is the clearest example: the truthful boundary is strong, and current local Phase B probes now prove additional lifecycle and permission hooks, while Phase C adds one fail-open `InstructionsLoaded` telemetry seam, but the shipped profile still only takes the one version-sensitive `SessionStart` preview and the hard `Stop` boundary for semantics because the extra current official surfaces are explicitly classified as telemetry-only, probe-only, or rejected rather than kernel-preserving shipped seams (`claude/CLAUDE.md#L12-L16`, `claude/settings.json#L1-L57`, `docs/ADAPTER_VALIDATION.md#L222-L224`, `tests/fixtures/adapter_validation/claude/probe_permission_path.json`, `tests/fixtures/adapter_validation/claude/probe_lifecycle_hooks.json`).

Likewise, assisted mode can realize more of the same product without becoming a different philosophy. OpenAI assisted is not "another Cortex." It is a fuller realization of the kernel-owned humane executive contract on a weaker native host surface (`docs/ADAPTERS.md#L99-L112`, `docs/ALPHA_RELEASE_PLAN.md#L531-L579`, `openai/OPENAI.md#L66-L75`).
