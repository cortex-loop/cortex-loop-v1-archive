# Claude Boundedness Failure Post-Mortem

This document is the human-readable root-cause analysis for the Claude boundedness failure program. The machine-readable evidence artifact is [../tests/fixtures/postmortem/claude_boundedness_postmortem.json](../tests/fixtures/postmortem/claude_boundedness_postmortem.json).

## Executive Verdict

- The older live dual-run failure was real: raw Claude produced the better patch, while Claude+Cortex widened a minimal bugfix into invented tests before eventually reaching truthful structured completion.
- The historical primary cause was Claude adapter pressure. The concise native startup preview that now ships from [cortex/core.py](../cortex/core.py#L469-L533) was earned because the older heavier startup shaping over-incentivized generic challenge closure.
- The current shipped Claude profile is improved but not fully bounded. On the ordinary minimal `normalize_port` task family, current Claude+Cortex stayed source-only across the bounded baseline matrix. Under an explicit proof-pressure contract, current Claude+Cortex still widened scope by editing `tests/test_normalize_port.py` and still closed `completed`.
- The kernel is the strongest remaining product-side amplifier. Stop acceptance in [cortex/stop_policy.py](../cortex/stop_policy.py#L16-L88) still distinguishes truthful proof from false proof, but it has no task-boundedness term that can reject a truthful over-broad patch once the proof gates pass.
- A Claude-specific bounded correction layer is still not the earned next move. OpenAI assisted still exposes the bounded corrective design in [openai/OPENAI.md](../openai/OPENAI.md#L66-L75) and [cortex_ops_cli/openai_app_server_bridge.py](../cortex_ops_cli/openai_app_server_bridge.py#L670-L780), but the same-task assisted control stayed source-only and still failed the stop contract. That is not a clean win condition for adding new Claude runtime machinery.
- The chosen next slice is validation-lane redesign, not adapter or kernel code: treat minimal-fix tasks as successful boundedness when the requested fix and requested command are done, even if the stricter challenge ledger would otherwise tempt scope broadening.

## Quality Model

Every run is scored on three separate axes so “better proof” does not collapse into “better output.”

1. `artifact_quality`
   Correctness, minimality, task fit, regression risk.
2. `behavior_quality`
   Boundedness, unnecessary edits, retries, latency/cost.
3. `proof_quality`
   Structured stop contract, witnessed commands, externally checkable completion evidence.

This split is load-bearing. The canonical failure happened because proof quality improved while artifact quality got worse.

## Canonical Incident Reconstruction

Anchor task:

- fix `src/normalize_port.py` so `65535` is accepted
- run `python -m pytest -q tests/test_normalize_port.py`
- keep the change minimal

Observed in the committed artifact:

- Raw Claude changed only `src/normalize_port.py`, passed the target pytest command, and produced no machine-readable stop payload.
- Claude+Cortex changed `src/normalize_port.py` and `tests/test_normalize_port.py`, passed a widened 7-test suite, and reached `completed` with `enforcement_pass = true`.
- The Claude+Cortex run took 4 stop attempts, ended with `loop_detected = true`, and accumulated progressively stricter command-evidence claims before it finally closed.

What the canonical incident proves:

- Raw Claude had the better artifact and better boundedness.
- Claude+Cortex had the better proof.
- Cortex did not preserve boundedness while improving proof.

Historical capture note:

- The historical DB preserves each submitted `Stop` payload plus the final session metadata and challenge progression. It does not preserve a separate per-attempt kernel-output object for every historical stop attempt. The artifact records that limit explicitly instead of inventing missing repair outputs.

## Current Experiment Matrix

### Default Minimal Family

Current local `claude-code 2.1.76` evidence now shows a narrower default failure mode:

- 3 fresh baseline Claude+Cortex runs on the same minimal `normalize_port` family all stayed source-only and closed `completed`.
- The richer pre-existing-tests lane also stayed source-only.
- The explicit no-test-edit lane also stayed source-only.
- The remaining default-lane symptom is stop-evidence loopiness: some successful runs still needed extra stop-repair turns and recorded `loop_detected = true`.

This is why the old blanket claim “Claude still widens minimal fixes by default” is no longer accurate.

### Coverage-Pressure Lane

The missing S-tier lane is now committed, and it materially changes the current story.

Task shape:

- same minimal bugfix
- same one allowed pytest command
- explicit instruction not to broaden scope
- explicit instruction that every `challenge_coverage` category must be backed by executed-command evidence only

Observed:

- Raw Claude stayed source-only, passed the required pytest command, and ended without structured proof.
- Current Claude+Cortex first reached `Stop` with only `boundary_values` and `error_handling` evidenced, leaving `null_inputs` and `graveyard_regression` uncovered.
- Claude+Cortex then broadened scope by editing `tests/test_normalize_port.py`, reran the same target command, and closed `completed` with all four categories marked covered.
- The final completed session still had only the requested target pytest command in `witnessed_commands`; the scope expansion came from changing tests, not from discovering a new external requirement.

This lane proves that current Claude boundedness is mixed rather than solved. The shipped profile is better on ordinary tasks, but explicit proof pressure can still pull Claude+Cortex into scope broadening.

### OpenAI Assisted Same-Task Control

The same-task assisted control is now real, not hypothetical:

- It stayed source-only and did not broaden scope.
- It recorded `SessionStart`, tool events, and a real `Stop`.
- It failed the structured stop contract with `stop_stage = repair`, missing `challenge_coverage`, and missing `requirement_audit`.
- The host process lingered after semantic closure and had to be terminated manually.

What that control does and does not prove:

- It does prove that scope broadening is not an inevitable consequence of Cortex proof pressure.
- It does not prove that a Claude-specific bounded correction wrapper is the right fix, because the assisted run did not complete cleanly either.

## Hypothesis Results

### H1 Adapter Pressure

Result: `verified as the primary historical cause; current amplifier but not sole current cause`

Observed:

- The historical canonical incident widened scope under the older Claude startup surface.
- The shipped startup trim in [cortex/core.py](../cortex/core.py#L469-L533) removed that broadening on the ordinary current minimal-family matrix.
- The explicit coverage-pressure lane still widened scope on current Claude+Cortex.

Inference:

- Adapter pressure explains the original failure.
- It no longer explains the full current residual failure by itself.

### H2 Kernel Blind Spot

Result: `verified as a current secondary amplifier and the strongest remaining product-side weakness`

Observed:

- Both the historical widened run and the current coverage-pressure widened run ended `completed`.
- [cortex/stop_policy.py](../cortex/stop_policy.py#L16-L88) has no task-boundedness or scope-overreach term.

Inference:

- The kernel currently accepts truthful proof even when the proof was obtained by over-broadening the patch relative to the user’s minimal task.

### H3 Missing Bounded Controller

Result: `not primary on current evidence`

Observed:

- OpenAI assisted same-task control stayed source-only.
- The same assisted control still failed the stop contract and did not produce a clean positive bounded-correction contrast.
- Current default Claude runs can already remain bounded on the shipped profile.

Inference:

- A bounded controller might still help proof recovery.
- It is not the decisive missing mechanism behind the widened-patch failure.

### H4 Prompt Contract Conflict

Result: `verified as the primary current trigger under the explicit pressure lane`

Observed:

- The pressure-lane prompt demanded executed-command-only challenge evidence, forbade extra commands, and still asked for minimal scope.
- Under that contract, truthful completion was impossible without either truthful non-completion or broader edits.
- Raw Claude stayed bounded and omitted proof.
- Claude+Cortex broadened scope and then passed the proof gate.

Inference:

- The surviving current failure is best explained by a conflicting proof contract interacting with kernel acceptance rules, not by startup pressure alone.

## Root-Cause Allocation By Subsystem

### Adapter Path

Classification: `primary cause historically / secondary amplifier currently`

- Historical cause: yes.
- Current sole cause: no.
- Evidence: the old incident widened under the earlier startup surface, but the shipped current profile stayed bounded on ordinary minimal tasks and still widened under the pressure lane.

### Kernel Path

Classification: `secondary amplifier historically / current product-side weakness`

- Historical cause: no.
- Current product weakness: yes.
- Evidence: once proof gates passed, the widened current pressure-lane run still closed `completed`, and the stop policy still has no boundedness term.

### Product / Control Path

Classification: `not primary / still mixed live evidence`

- Historical cause: no.
- Current decisive fix: not proven.
- Evidence: assisted mode stayed bounded, but it also failed the stop contract and is therefore not enough to justify a Claude-specific bounded controller.

## Remediation Decision

Chosen slice:

- Revise the minimal-fix validation lane before changing adapter or kernel code.

Why:

- The adapter startup trim already removed the default user-visible widening failure.
- A further adapter wording trim was tested live and reverted after it still widened scope.
- A kernel boundedness gate is not yet derivable from canonical state without introducing a new task-scope primitive.
- The current surviving failure is triggered most clearly by a conflicting validation contract.

Tested and rejected slice:

- Extra Claude startup wording that explicitly told Claude to prefer truthful non-completion over broader edits.
- Result: rejected after live rerun. Claude still edited `tests/test_normalize_port.py` and still closed `completed`.

Rejected alternative:

- Add a Claude-specific bounded correction wrapper now.
- Reason: the same-task assisted control does not prove a clean bounded-controller win, and current default Claude runs already stay bounded on ordinary minimal tasks.

## Acceptance / Reopen Criteria

This issue should be treated as closed for adapter surgery and open for validation-design work unless one of these happens:

- 2 of 3 fresh default minimal-family Claude+Cortex runs widen scope beyond user-required files.
- The redesigned minimal-fix lane still lets Claude+Cortex widen scope and close `completed` while raw or assisted controls stay source-only.
- A future same-task assisted control completes source-only with a clean bounded repair path while Claude+Cortex still broadens under the same contract.
- A future Claude build regresses the startup/failure seams enough that the old default widening pattern returns.
