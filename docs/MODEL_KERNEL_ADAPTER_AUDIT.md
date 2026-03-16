# Cross-Model Adapter / Kernel Interaction Audit

This document is the human-readable report for the cross-runtime adapter/kernel audit. The machine-readable evidence artifact is [../tests/fixtures/audits/model_kernel_adapter_audit.json](../tests/fixtures/audits/model_kernel_adapter_audit.json).

Historical scope note:
- This is a dated 2026-03-15 critique-support packet.
- It remains valid as that audit window's diagnosis and should not be silently rewritten into the March 16 product-proof story.
- Current runtime/product-proof truth now lives in [MASTER_PLAN.md](MASTER_PLAN.md), [ADAPTERS.md](ADAPTERS.md), [CORTEX_REALIZATION_MODEL.md](CORTEX_REALIZATION_MODEL.md), [../tests/fixtures/audits/net_positive_phase9_current_packet.json](../tests/fixtures/audits/net_positive_phase9_current_packet.json), and [../tests/fixtures/audits/net_positive_phase9_rerun_readiness.json](../tests/fixtures/audits/net_positive_phase9_rerun_readiness.json).

## Executive Verdict

- The audit ends with `validation-contract program earned`.
- The strongest broad pattern is not “one runtime needs more hooks.” It is that the current shared positive lane is already a proof-hardening lane, not a clean minimal-fix product lane.
- That shared proof-heavy lane destabilizes multiple runtimes in different ways:
  - Claude can still widen scope under explicit proof pressure and then close `completed`.
  - Gemini current local `0.33.1` spotchecks reached truthful negative Stops, but the shared positive lane no longer reproduced the older clean pass: the run ended `failed_requirements` with semantically unsupported `challenge_coverage`, no persisted bugfix, and a resident CLI process.
  - OpenAI native current local `0.111.0` spotchecks still reached truthful negative failure, but the fresh positive lane fixed the file and passed the target pytest command without ever reaching `Stop`; the session remained in repeated `PreToolUse` approval flow until termination.
  - OpenAI assisted current local `0.111.0` no longer cleanly reproduced the older bounded corrective preview on this pass-lane spotcheck; the fresh run stalled after `SessionStart` and never reached tool or stop activity before termination.
- The current shared product issue is therefore broader than the Claude boundedness post-mortem alone: Cortex still lacks proof that it improves actual task output over the raw model, and the strongest current cross-runtime pressure source is the validation contract around the positive lane.
- A kernel boundedness primitive is not yet the first earned move. The broader evidence says to split minimal-fix success from proof-hardening before adding new kernel law.

## Runtime Lanes Audited

The audit covered four realization lanes:

- Claude native
- Gemini native
- OpenAI native
- OpenAI assisted

Evidence basis by lane:

- Claude native: current code, current active docs, current shared-harness fixtures, and the committed boundedness post-mortem on local `claude-code 2.1.76`
- Gemini native: current code, current active docs, older shared-harness fixtures on `0.32.0`, plus fresh current local `gemini-cli 0.33.1` spotchecks for `pass_minimal`, `structured_gap`, and `adapter_caveat`
- OpenAI native: current code, current active docs, older shared-harness fixtures on local `codex-cli 0.111.0`, plus fresh current spotchecks for `probe_terminality`, `truth_gap`, and `pass_minimal`
- OpenAI assisted: current code, current active docs, older committed `assisted_preview` proof on local `codex-cli 0.111.0`, plus one fresh current repair-cycle spotcheck on the shared positive lane

The audit intentionally preserves contradictions instead of overwriting them. Gemini and OpenAI both now have older committed validation stories and newer mixed current spotchecks in the same repo truth surface.

## Canonical Interaction Matrix

The full machine-readable matrix lives in [../tests/fixtures/audits/model_kernel_adapter_audit.json](../tests/fixtures/audits/model_kernel_adapter_audit.json). The shortest human-readable version is below.

| Lane | Startup surface used | Evidence expectation | Stop payload channel | Repair semantics | Current boundedness / acceptance behavior | Strongest current blocker | Likely primary owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude native | Host `SessionStart` plus short native preview | No assisted-only evidence-expectation lane | `last_assistant_message` / normalized `STOP_FIELDS_JSON` | Kernel-owned blocked stop plus short `Repair focus:` brief only | Ordinary minimal tasks stayed source-only on the current default matrix, but explicit proof pressure still widened tests and closed `completed` | Shared proof-pressure contract can still pull the runtime into truthful over-broad completion | Validation contract first; kernel acceptance second |
| Gemini native | Host `SessionStart` plus short preview; recurring `BeforeAgent` anchor | No assisted-only evidence-expectation lane | Final `STOP_FIELDS_JSON` normalized from `AfterAgent` | Short capped repair focus from kernel `repair_targets`; no bounded correction loop | Current `0.33.1` negative lanes still fail truthfully, but the shared positive lane no longer reproduced the older clean pass and the CLI still stayed resident after stop | Positive-lane semantic instability plus lingering residency on current local build | Mixed host / bridge instability under a proof-heavy lane |
| OpenAI native | No startup support; one post-hoc turn | None | Final text parsed into `stop_fields` only if the bridge can recover `STOP_FIELDS_JSON` | No in-run repair; post-hoc stop summary only | Current negative spotchecks stayed truthful but omitted machine-readable stop fields; current positive spotcheck fixed the file and passed the test without ever reaching terminal stop | Current latest-local positive lane did not reach stop; negative lanes still missed structured stop transport | Host / bridge interaction first, with validation contract amplifying positive-lane pressure |
| OpenAI assisted | Kernel `session_start`, preview, and evidence expectation before task | Yes, explicit and kernel-owned | Assisted stop summary after turn(s) | One bounded corrective turn exists in code, but the fresh current spotcheck never reached it | Older assisted preview proved a bounded corrective pass, but the fresh current repair-cycle spotcheck stalled after `SessionStart` | Current latest-local assisted control reliability is mixed | Host / bridge reliability first; not evidence for new kernel control law |

## Broad Cross-Runtime Patterns

### 1. The current shared positive lane is already a proof-pressure lane

This is the main audit finding.

The existing shared positive lane (`pass_minimal`) is not just:

- fix one small bug
- run one target command
- stop

It also demands:

- full `challenge_coverage` for every active category
- strict `requirement_audit`
- exact structured stop transport

That means the current “minimal fix” benchmark is already a proof-hardening benchmark. The lane does not cleanly separate:

- actual task success
- proof-shape success

That conflation showed up across multiple runtimes:

- Claude proof-pressure evidence already showed scope broadening into test edits.
- Gemini current positive spotcheck produced semantically weak proof and still failed the stop contract.
- OpenAI native current positive spotcheck fixed the file and passed the target test but never reached a terminal stop.
- OpenAI assisted current positive spotcheck stalled before tool work.

### 2. The same pressure appears across runtimes, but with runtime-specific failure shapes

The broad current pattern is not runtime-uniform behavior. It is shared contract pressure plus runtime-specific failure expression:

- Claude: truthful over-broad completion
- Gemini: truthful negative boundary plus semantically weak positive proof and lingering residency
- OpenAI native: no-startup post-hoc mode, mixed negative stop transport, and current positive lane stuck before terminal stop
- OpenAI assisted: stronger intended control design, but fresh current spotcheck failed before the corrective path became relevant

That means the main current issue is not “Claude needs another hook” or “OpenAI needs another bridge field.” The issue is a shared evaluation shape that different runtimes fail in different ways.

### 3. Kernel acceptance is a real amplifier, but not the first cross-runtime fix

The kernel still matters:

- Claude’s explicit proof-pressure lane proves the kernel can accept a truthful but over-broad completion once the proof gates pass.

But the audit did not show the same exact symptom on all lanes. The cross-runtime common factor appears one layer earlier:

- the positive lane currently asks for more proof-hardening than a clean minimal-fix benchmark should ask for

So the first earned change is not a new boundedness primitive in the kernel. It is a validation-contract redesign that stops turning the shared positive lane into an overloaded benchmark.

### 4. OpenAI assisted does not currently prove a new kernel corrective pass

The older assisted preview still matters:

- it proved that one bounded corrective pass can exist in the current product

But the fresh current assisted spotcheck matters too:

- it stalled after `SessionStart` and never entered tool or stop phases

So OpenAI assisted remains useful as a design contrast, but it does not currently justify:

- a new kernel bounded corrective abstraction
- a Claude-specific bounded correction layer

## Kernel-Vs-Adapter-Vs-Validation Allocation

### Validation Contract

Classification: `primary current cause`

Why:

- The current shared positive lane conflates minimal task success with proof-hardening.
- The same overloaded lane destabilizes multiple runtimes, even though the exact failure shape differs by host.
- This is the first fix that is both cross-runtime and product-relevant.

### Kernel

Classification: `secondary current amplifier`

Why:

- Claude’s current proof-pressure evidence shows the kernel can still bless truthful over-broad completion once proof gates pass.
- That is real, but it is not the first broad cross-runtime fix because Gemini and OpenAI current failures are happening earlier than the final accept/reject point.

### Adapter / Bridge Layer

Classification: `runtime-specific amplifier, not the main shared cause`

Why:

- Historical Claude startup pressure was real and already captured in the boundedness post-mortem.
- Current Gemini latest-local positive instability and lingering residency are real, but they do not generalize into a single adapter-level change.
- Current OpenAI native / assisted spotchecks are mixed enough that the right immediate move is not new bridge policy but preserving the contradiction and avoiding overclaim.

### Host Runtime

Classification: `real source of lane-specific instability`

Why:

- Gemini latest-local spotchecks conflict with the older `0.32.0` pass story.
- OpenAI latest-local spotchecks conflict with the older split terminality / semantic-fail story even on the same nominal CLI version.
- Those host-shaped contradictions are real, but they do not explain away the shared benchmark-design problem.

## One Chosen Remediation Program

Chosen program: `validation-contract program earned`

Exact program:

- split the current shared positive lane into:
  - a true minimal-fix lane that measures actual requested task success and boundedness
  - a separate proof-hardening lane that measures strict challenge / requirement / stop-contract completion
- do not treat failure on the proof-hardening lane as evidence that the minimal fix itself was poor
- keep the proof-hardening lane, but stop using it as the main product proxy for “does Cortex beat the raw model on the actual task?”

Why this wins:

- it directly addresses the strongest current cross-runtime pattern
- it is smaller and better justified than a new kernel boundedness primitive
- it keeps current adapter/runtime contradictions visible instead of hiding them behind more bridge logic

Rejected alternative:

- `kernel boundedness primitive or acceptance term` as the first move

Reason:

- Claude still proves a real kernel acceptance amplifier, but the broader current audit says the first shared problem is benchmark and validation-contract design.
- Adding kernel law before splitting the lane would risk encoding a workaround for an overloaded benchmark rather than clarifying the real product target.

## Exact Reopening Criteria

Reopen this audit as a kernel-first program only if one of these becomes true:

1. After the validation-lane split, at least two runtime lanes still produce truthful but over-broad accepted completion on the clean minimal-fix lane.
2. After the validation-lane split, the clean minimal-fix lane is stable across runtimes but Claude still over-broadens and closes `completed` while other runtimes stay bounded.
3. A fresh current OpenAI assisted control cleanly executes one bounded corrective pass while native/Claude lanes still fail in a way that clearly points below the validation contract.
4. A new current host refresh removes the Gemini/OpenAI contradictions and leaves the same cross-runtime minimal-fix failure pattern intact.
