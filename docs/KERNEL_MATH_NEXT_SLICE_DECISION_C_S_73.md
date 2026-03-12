# Kernel Math Next Slice Decision C-S-73

Date: 2026-03-12

Status note:

- This note records the blocker-resolution decision from the clean boundary
  after `C-S-72`.
- It is a docs-first decision artifact, not permission to add a new shared
  adapter object or runtime code path.
- It does not authorize native OpenAI theorem work, another single-adapter
  theorem by momentum, or release work.

## 1. Purpose

This note judges whether the strongest honest next Gap-4 move from the true
post-`C-S-72` boundary is:

- define a shared adapter control core plus explicit runtime-specific residue;
- scope the current control quotients as intentionally runtime-specific;
- or stop because the repo still underdetermines the choice.

## 2. Grounded Current Reality

- `observed`: `compute_stop_outcome(...)` already builds the bounded kernel
  control posture from hard facts plus bounded escalation flags as
  `StopVerdict(session_status, recommend_revert, stop_stage)` in
  `cortex/stop_policy.py:31-90`.
- `observed`: `_project_stop_claim_surface(...)` already projects one shared
  kernel stop/control surface from `kernel.claims` plus `kernel.transition`,
  including `session_status`, `enforcement_pass`, `feedback_mode`,
  `terminate_session`, `stop_stage`, `objective_gap_state`, `recommend_revert`,
  and `proceed` in `cortex/stop_runtime.py:639-667`.
- `observed`: that shared surface already carries the kernel's explicit terminal
  split between session status and control posture, and preserves the
  `repair` / `reorient` / `halt` distinction through `_derived_stop_stage(...)`
  and `_derived_feedback_mode(...)` in `cortex/stop_runtime.py:734-753`.
- `observed`: Gemini `AfterAgent` maps stop results into host-facing
  `pass / deny / stop` using shared kernel control fields plus explicit bridge
  residue such as retry context and gate/report booleans in
  `cortex_ops_cli/gemini_hooks.py:81-127` and
  `cortex_ops_cli/gemini_hooks.py:172-232`.
- `observed`: OpenAI assisted maps stop results into
  `correction_triggered`, `turn_attempt_count`, and `assisted_terminal_state`
  from a smaller selector set over the same kernel stop/control surface in
  `cortex_ops_cli/openai_app_server_bridge.py:567-591` and
  `cortex_ops_cli/openai_app_server_bridge.py:744-768`.
- `observed`: product authority still says these runtime-specific layers must
  remain downstream of one kernel-owned truth rather than becoming another
  philosophy or another truth layer in `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md:38-47`,
  `docs/ADAPTERS.md:99-105`, and `docs/CORTEX_REALIZATION_MODEL.md:280-286`.

## 3. Compared Candidates

### Candidate A — shared adapter control core plus runtime-specific residue

Why it wins:

- the kernel already owns a nontrivial common stop/control posture in
  `compute_stop_outcome(...)` and `_project_stop_claim_surface(...)`;
- that posture is stronger than a fake quotient like "clean vs not clean"
  because it preserves truthful stuck, terminal halt, and the nonterminal
  `repair` / `reorient` distinction;
- the two local adapter theorems already show that witness-only detail does not
  rewrite each runtime's bridge-authored quotient, so the missing move is to
  read those local quotients as runtime-specific residue over one smaller shared
  kernel-owned core;
- this resolves `C-S-72` without inventing a new runtime abstraction or
  pretending that all bridge behavior is identical.

### Candidate B — explicitly scope adapter control quotients as runtime-specific

Why it loses:

- it would understate the common kernel-owned control posture that is already
  explicit in `cortex/stop_policy.py:31-90` and
  `cortex/stop_runtime.py:639-667`;
- it would make the live product read as if Gemini and OpenAI assisted share no
  adapter-facing control core at all, even though both are already derived from
  the same bounded kernel stop semantics;
- that would be weaker than the live repo truth and weaker than the one-product
  rule in `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md:44-47` and
  `docs/CORTEX_REALIZATION_MODEL.md:286`.

### Candidate C — stop-and-judge

Why it loses:

- the repo no longer underdetermines the choice;
- the blocker from `C-S-72` is now resolved by the already-explicit shared
  kernel stop/control posture plus a truthful runtime-specific residue split.

## 4. Decision

The winning post-`C-S-72` Gap-4 candidate is:

- shared adapter control core plus runtime-specific residue

The exact shared adapter control core is:

- `accepted_completion`
  - `session_status="completed"`
  - `enforcement_pass=True`
  - `stop_stage=None`
  - `proceed=True`
- `truthful_stuck`
  - `session_status="stuck"`
  - `feedback_mode="stuck"`
  - `stop_stage=None`
  - `proceed=False`
- `terminal_halt`
  - `stop_stage="halt"`
  - `terminate_session=True`
  - `feedback_mode="reconsider_approach"`
  - `proceed=False`
- `nonterminal_correction_pressure(stage)`
  - `enforcement_pass=False`
  - `session_status!="stuck"`
  - `stop_stage in {"repair", "reorient"}`
  - `terminate_session=False`
  - `stage` remains kernel-owned as `repair` or `reorient`, so the shared core
    does not erase that distinction

## 5. Exact Runtime-Specific Residue

Gemini runtime-specific residue:

- host-facing action mechanics:
  - empty payload / advisory `systemMessage`
  - `decision = "deny"`
  - `continue = false`
- bridge-local retry context:
  - `payload.stop_hook_active`
  - `prior_retry_pending`
- bridge-visible tightening surfaces beyond the shared core:
  - `structured_stop_violation`
  - `challenge_coverage_missing`
  - `requirements_gate_gap`
  - `challenge_report.ok is False`
  - `invariant_report.ok is False`
- reason, repair-brief, and advisory wording

OpenAI assisted runtime-specific residue:

- correction-budget state:
  - `correction_triggered`
  - `turn_attempt_count`
- runtime-specific naming after the one bounded correction budget:
  - `assisted_terminal_state="bounded_incomplete"` is the assisted runtime's
    residue for shared `nonterminal_correction_pressure(stage="repair")` after
    one corrective pass has already been consumed
- prompt wording, warnings, and explanatory detail

## 6. Mapping From Local Quotients Into The Split

Gemini `AfterAgent`:

- `pass` maps to shared `accepted_completion`, with Gemini residue deciding
  whether the host sees no payload or only a non-blocking warning payload;
- `deny` maps to shared `nonterminal_correction_pressure(stage)` when the shared
  kernel control posture already carries `repair` or `reorient`, with Gemini
  residue deciding that the host should retry rather than auto-run a correction;
- `stop` maps to shared `truthful_stuck` or `terminal_halt` when the shared
  kernel posture is already terminal;
- Gemini retry-exhaustion and gate-tightening cases remain explicit Gemini
  residue over the same kernel-owned truth rather than part of the shared core.

OpenAI assisted:

- `assisted_terminal_state="completed"` maps to shared `accepted_completion`;
- `assisted_terminal_state="stuck"` maps to shared `truthful_stuck`;
- `assisted_terminal_state="bounded_halt"` maps to shared `terminal_halt`;
- `assisted_terminal_state="bounded_incomplete"` maps to shared
  `nonterminal_correction_pressure(stage="repair")`, with the spent
  correction-budget state kept explicit as OpenAI assisted residue.

## 7. Consequence

From this boundary:

- the adapter layer now has one explicit shared claim-bearing control core
  downstream of kernel truth;
- Gemini host retry/deny/stop mechanics and OpenAI assisted
  correction-budget outcomes remain runtime-specific residue, not a second
  kernel truth layer;
- Gap 4 remains active, but the next honest move is no longer the
  `C-S-72` blocker itself.
