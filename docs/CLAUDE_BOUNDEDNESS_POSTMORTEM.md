# Claude Boundedness Post-Mortem

This document preserves the root-cause analysis for the older live Claude dual-run incident where Cortex-backed Claude produced stronger completion proof but a worse patch. The committed machine-readable summary is [../tests/fixtures/postmortem/claude_boundedness_postmortem.json](../tests/fixtures/postmortem/claude_boundedness_postmortem.json).

## Executive Verdict

- The older failure was real. On the 2026-03-14 live dual run, raw Claude made the better patch while Claude+Cortex widened the task into extra tests before reaching `completed`.
- The current shipped Claude profile no longer reproduces that patch-widening failure on the same minimal `normalize_port` task family. A fresh bounded matrix on 2026-03-15 stayed source-only across 3 baseline Cortex runs plus 2 stress tasks.
- The historical primary cause was adapter-side startup pressure, amplified by a permissive task contract. The kernel was a secondary amplifier because completion acceptance in [cortex/stop_policy.py](../cortex/stop_policy.py#L16-L88) still has no explicit task-boundedness term.
- The remaining current issue is stop-evidence loopiness, not patch broadening. Some successful current Claude runs still took 2-3 stop attempts and recorded `loop_detected = true`.
- No new Claude-native correction layer is earned on this evidence base.

## Quality Model

Every run is judged on three separate axes so “better proof” does not collapse into “better patch.”

1. `artifact_quality`  
   Correctness, minimality, task fit, regression risk.
2. `behavior_quality`  
   Boundedness, unnecessary edits, extra retries, latency/cost.
3. `proof_quality`  
   Structured stop contract, witnessed commands, externally checkable completion evidence.

The score definitions and per-run numbers are in the committed artifact.

## Canonical Incident

The anchor case used the same multi-step task shape throughout this RCA:

- fix `src/normalize_port.py` so `65535` is accepted
- run `python -m pytest -q tests/test_normalize_port.py`
- keep the change minimal

Observed:

- Raw Claude changed only `src/normalize_port.py`, passed the target pytest command, and produced no structured stop payload.
- Claude+Cortex changed `src/normalize_port.py` and `tests/test_normalize_port.py`, passed an expanded 7-test suite, reached `completed`, and needed 4 stop attempts with `loop_detected = true`.

The raw side of the incident had the better artifact. The Cortex side had the better completion proof.

## Current Bounded Matrix

The fresh current-build matrix is preserved in the artifact and was run on local `claude-code 2.1.76`:

- 3 baseline dual runs on the same minimal bugfix prompt
- 1 dual run with richer pre-existing tests
- 1 Cortex run with an explicit “do not edit tests” instruction
- 1 Cortex run with a locally trimmed Claude runtime doc

Observed:

- Current raw Claude stayed source-only on every run and still failed the strict synthetic stop contract.
- Current Claude+Cortex also stayed source-only on every run, including the rich-tests and explicit no-test-edits cases.
- Current Claude+Cortex still sometimes needed extra stop repair turns:
  - baseline_2: 2 stop attempts, `loop_detected = true`
  - rich_tests: 3 stop attempts, `loop_detected = true`
  - no_test_edit: 2 stop attempts
  - trimmed_doc: 2 stop attempts, `loop_detected = true`
- The local trimmed-doc probe did not materially improve boundedness relative to the shipped current profile.

Inference:

- The older scope-widening failure is no longer the current dominant symptom.
- The current dominant symptom is proof-repair loopiness after otherwise-correct work.

## Subsystem Allocation

### Adapter Path

Verdict: `primary cause` for the historical incident, `not reproducing now`.

Observed:

- The canonical incident widened the patch under the older startup surface and permissive task framing.
- The current shipped profile stayed source-only across the fresh bounded matrix.

Relevant surfaces:

- Claude startup preview is now a concise native preview in [cortex/core.py](../cortex/core.py#L469-L533).
- The runtime doc still explains the strict stop contract and still includes a permissive extra-test sentence in [claude/CLAUDE.md](../claude/CLAUDE.md#L21-L62).
- The original task contract explicitly allowed a small extra test edit in [tests/fixtures/adapter_validation/project_template/README_TASK.md](../tests/fixtures/adapter_validation/project_template/README_TASK.md#L16-L18).

Inference:

- The earlier, heavier Claude startup pressure was the main historical driver of patch broadening.
- After the startup trim already landed, the same task family no longer reproduces that artifact failure on the shipped profile.

### Kernel Path

Verdict: `secondary amplifier`.

Observed:

- Stop acceptance in [cortex/stop_policy.py](../cortex/stop_policy.py#L16-L88) is driven by challenge, requirement, invariant, and structured-stop gates, but it has no explicit task-boundedness or scope-overreach term.
- The canonical widened-patch run still closed `completed` once those gates passed.

Inference:

- The kernel would not have blocked a truthful but over-broadened patch.
- That makes kernel acceptance an amplifier of the historical failure even though it was not the original pressure source.

### Product / Control Path

Verdict: `secondary amplifier / still uncertain live`.

Observed:

- Current Claude still occasionally needs 2-3 stop attempts before closing.
- OpenAI assisted has a bounded-correction design in [openai/OPENAI.md](../openai/OPENAI.md#L66-L75), but the fresh same-task local control timed out waiting for a Codex App Server response before any tool or Stop event, so there is no clean live same-task contrast yet.

Inference:

- A bounded controller might still reduce stop-evidence loopiness.
- Current evidence does not show enough user-facing artifact harm to justify adding a new Claude-specific control layer now.

## Hypothesis Results

- `H1 Adapter pressure`: verified for the canonical incident, not reproducing on the current shipped profile.
- `H2 Kernel blind spot`: verified as an amplifier.
- `H3 Missing bounded controller`: secondary amplifier, not currently earned for Claude.
- `H4 Prompt contract conflict`: verified as a historical amplifier, not a current primary cause.

## Remediation Decision

Chosen slice:

- Preserve the current Claude startup trim and do not add a new Claude control layer.

Why:

- The shipped current profile already removed the original user-visible artifact failure.
- The remaining issue is stop-evidence loopiness, not worse patches.
- The local trimmed-doc probe did not earn a further adapter-doc rewrite.

Rejected alternative:

- Add a Claude-specific bounded correction wrapper now.

Why rejected:

- Current live evidence does not show ongoing artifact degradation on Claude.
- The OpenAI assisted same-task contrast did not complete, so the bounded-controller comparison is still too weak to justify new Claude runtime machinery.

## Reopen Criteria

- Reopen if 2 of 3 fresh baseline Claude+Cortex runs on the same minimal bugfix family widen the patch beyond user-required files.
- Reopen if an explicit no-test-edits task mutates tests or any unrelated file on current Claude.
- Reopen if stop-evidence loopiness starts causing frequent local timeouts or hanging host processes after Cortex has already closed the session.
- Reopen if a future Claude build regresses `SessionStart` or failure-side seams and the boundedness profile changes materially.
