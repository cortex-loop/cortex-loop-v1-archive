# FP-1 Residue Census And Ranked Deletion Order

Status: landed decision artifact for the active final-polish program on
`codex/kernel-math-method-hardening`

## Decision

- outward `objective_gap_unchanged_attempts` remains the best first deletion
  candidate
- `enforcement_pass` still ranks ahead of `proceed`, but only as a narrower
  later bridge alias candidate rather than as pure residue today
- `feedback_mode`, `terminate_session`, `stop_stage`, `objective_gap_reason`,
  and outward requirement/truth `gap_entries` are not early deletion
  candidates on current repo truth
- no blocker note is required; the next honest implementation slice is `FP-2`,
  one exact deletion of outward `objective_gap_unchanged_attempts`

## Observed Producer / Consumer Basis

The current outward stop surface is produced by:

- `StopPathRunner.response_payload(...)` in `cortex/stop_runtime.py`
- `StopPathRunner.close_session_metadata(...)` in `cortex/stop_runtime.py`
- `_project_stop_claim_surface(...)` in `cortex/stop_runtime.py`
- the bridge-facing executive stop persistence path in `cortex/core.py`

The current bounded theorem-backed runtime set consumes that surface through:

- Claude native hook projection in `cortex/hooks/_shared.py`
- Gemini native bridge logic in `cortex_ops_cli/gemini_hooks.py`
- OpenAI assisted bridge logic in `cortex_ops_cli/openai_app_server_bridge.py`

The ranking below is therefore based on live producers, live bridge consumers,
core persistence, and the focused stop / bridge tests that currently assert
those fields.

## Outward Stop Surface Census

| field or field-family | class | current producer | current consumers | theorem-backed adapter read? | persistence / metadata asserted? | canonical control / claim meaning? | operator witness only? | pure compatibility alias? | deletion risk | replacement if deleted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `session_status` | 1. canonical public control/claim quotient | `_project_stop_claim_surface(...)` from `claims.session_status` | response payload; Claude/Gemini/OpenAI bridge control tests | yes, all three theorem-backed runtimes | response asserted; not session-close metadata | yes | no | no | critical | none |
| `recommend_revert` | 1. canonical public control/claim quotient | `_project_stop_claim_surface(...)` from `action.recommend_revert` | response payload; shared projection tests; OpenAI assisted forwarding | yes, OpenAI assisted forwards it | response asserted | yes | no | no | high | none |
| public claim flags: `challenge_coverage_missing`, `requirement_audit_missing`, `requirements_gate_gap`, `stuck_declared`, `structured_stop_violation`, `objective_gap_signature`, metadata `challenge_ok`, metadata `invariant_ok` | 1. canonical public control/claim quotient | `kernel.claims`, `_claims_*`, and serializers in `cortex/stop_runtime.py` | response payload, session-close metadata, core stop persistence, Gemini/OpenAI bridge reasoning, stop/core tests | yes, subset used directly by Gemini/OpenAI | yes | yes | no | no | high | none |
| `objective_gap_state` | 1. canonical public control/claim quotient | `_project_stop_claim_surface(...)` from `transition.objective_gap_state` | response payload, session-close metadata, OpenAI assisted terminal-state logic, stop/core tests | yes, OpenAI assisted | yes | yes | no | no | high | none |
| bridge control quartet: `proceed`, `stop_stage`, `feedback_mode`, `terminate_session` | 2. bridge-required compatibility | `_project_stop_claim_surface(...)` from `action`, `claims`, and `transition` | Claude native allow/deny and stop output, Gemini retry/terminal logic, OpenAI assisted correction and terminal-state logic, stop/core tests | yes, all three theorem-backed runtimes | yes for all but `proceed` in metadata; response asserted heavily | yes, but as derived public control quotient | no | no | critical | only after bridge rewrites and theorem re-close |
| `enforcement_pass` | 2. bridge-required compatibility | `_project_stop_claim_surface(...)` from `claims.session_status` | response payload, session-close metadata, OpenAI assisted gating/terminal logic, stop/core tests | yes, OpenAI assisted only | yes | no new canonical meaning beyond completed-session aliasing | no | yes, convenience alias over completed status | medium-high | derive from `session_status` at the remaining OpenAI assisted read sites |
| `objective_gap_unchanged_attempts` | 4. pure response-edge residue candidate | `_project_stop_claim_surface(...)` from `transition.next_memory.objective_gap_unchanged_attempts` | response payload, session-close metadata, OpenAI assisted forwarding, stop/core tests | not behaviorally; OpenAI assisted forwards/tests echo it | yes | no | no | yes, outward alias of next-memory counter | low-medium | none outward; keep internal source on `transition.next_memory.objective_gap_unchanged_attempts` |
| `objective_gap_reason` | 3. operator-required witness/diagnostic surface | `_project_stop_claim_surface(...)` via `objective_gap_reason_for_state(...)` | Claude/Gemini stop explanations, OpenAI assisted correction prompt and reason text, response payload, session-close metadata, tests | yes, explanatory only | yes | no | yes | no | medium | preserve only through another equally clear explanation surface if ever deleted |
| `repair_targets` | 3. operator-required witness/diagnostic surface | `_derived_repair_targets(...)` from witness diagnostics plus stop stage | Claude/Gemini/OpenAI repair messaging, response payload, session-close metadata, tests | yes, explanatory only | yes | no | yes | no | medium | none smaller today without bridge / operator-truth rewrite |
| loop diagnostics: `loop_detected`, `loop_similarity` | 3. operator-required witness/diagnostic surface | `_derived_loop_similarity(...)` and `_derived_loop_detected(...)` from surviving memory carriers | response payload, session-close metadata, warning derivation, loop-similarity tests | no theorem-backed bridge quotient read | yes | no | yes | no | medium | preserve through warnings or another explicit loop witness if ever revisited |
| `stuck_declaration` | 3. operator-required witness/diagnostic surface | `stop_contract.stuck_declaration` | response payload, session-close metadata, Claude/Gemini/OpenAI stuck reason text, tests | yes, explanatory only | yes | no; `stuck_declared` already carries the canonical claim | yes | no | medium | none smaller today |
| `contract_diagnostic` | 3. operator-required witness/diagnostic surface | `_claims_contract_diagnostic(...)` from `claims.contract_gap_kind` and stop provenance | response payload, session-close metadata, OpenAI assisted explanatory prompt text, tests | yes, explanatory only on OpenAI assisted | yes | no | yes | no | medium | would need a smaller explicit contract-gap explanation |
| challenge witness family: `challenge_report`, standalone `challenge_diagnostics`, nested `results` / `missing_categories` / `unverified_categories` / `uncheckable_categories` / `diagnostics` / `ok` / `gap_entries` | 3. operator-required witness/diagnostic surface | `_serialize_challenge_report(...)` plus `_derived_challenge_diagnostics(...)` | response payload, Gemini retry reasoning (`ok`, `missing_categories`), core stop persistence, stop/core/hook bridge tests | yes, Gemini reads `ok` and `missing_categories` | yes | partly; `ok` reflects claim state, but the family is still primarily witness/report transport | yes | no | high | only by splitting report-core vs later context residue, not by deleting the core family early |
| challenge report context family: `active_categories`, `custom_paths`, `config_warnings` | 4. pure response-edge residue candidate | `_serialize_challenge_report(...)` from live challenge config plus derived warnings | response payload only; report-shape tests | no | not persisted separately; response asserted | no | partly, but only as extra report context | yes | low-medium | derive from live config plus surviving results/diagnostics when needed |
| invariant report family: `invariant_report` | 3. operator-required witness/diagnostic surface | `_serialize_invariant_report(...)` from witness results | response payload, Gemini retry reasoning on `ok`, core persistence, tests | yes, Gemini reads `ok` | yes | partly, but the family is still report transport | yes | no | high | none smaller today |
| requirement audit family: `requirement_audit_report`, `requirement_audit_diagnostics`, metadata `requirement_audit_ok`, `requirement_audit_gap`, outward `gap_entries` | 3. operator-required witness/diagnostic surface | `serialize_requirement_audit_report(...)`, `_derived_requirement_audit_*` | response payload, session-close metadata, Gemini retry reasoning on report errors, core persistence, tests | yes, Gemini reads report errors | yes | `requirement_audit_missing` is claim-core; this family is witness/report support | yes | no | high | none smaller today; outward `gap_entries` stay later by explicit program rule |
| truth claims family: `truth_claims_report`, `truth_claims_diagnostics`, metadata `truth_claims_ok`, `truth_claims_gap`, outward `gap_entries` | 3. operator-required witness/diagnostic surface | `serialize_truth_claims_report(...)`, `_derived_truth_claims_*` | response payload, session-close metadata, Gemini retry reasoning on report errors, core persistence, tests | yes, Gemini reads report errors | yes | no canonical claim beyond the separate public gap flags | yes | no | high | none smaller today; outward `gap_entries` stay later by explicit program rule |
| metadata challenge summary aliases: `challenge_unverified_categories`, `challenge_uncheckable_categories` | 4. pure response-edge residue candidate | `_derived_challenge_unverified_categories(...)`, `_derived_challenge_uncheckable_categories(...)` | session-close metadata, tests | no | yes, metadata only | no | partly, but they duplicate nested challenge report summaries | yes | medium | nested `challenge_report.unverified_categories` / `challenge_report.uncheckable_categories` |
| requirement provenance family: `required_requirement_ids`, `required_requirement_ids_source` | 3. operator-required witness/diagnostic surface | `reconcile_required_requirement_ids(...)` and core/session inputs | response payload, session-close metadata, core orchestration, tests | no theorem-backed adapter read | yes | no | yes; provenance and audit support | no | medium | none smaller today without losing source-of-obligation truth |
| stop provenance family: `stop_source`, `stop_fields_source`, `stop_fields_fallback_used`, `stop_key_normalization_count`, `strict_message_fallback_violation` | 3. operator-required witness/diagnostic surface | stop-contract resolution plus `_claims_strict_message_fallback_violation(...)` | response payload, session-close metadata, OpenAI assisted transcript metadata (`stop_fields_source`), tests | yes, OpenAI assisted reads `stop_fields_source`; others no | yes | no | yes | no | medium-high | none smaller today without weakening parser/provenance truth |
| session / executive provenance family: `memory`, `git_snapshot`, `executive_last_stop_signature`, `executive_memory_recorded`, `executive_memory_record_id` | 3. operator-required witness/diagnostic surface | memory serialization, session git snapshot, executive persistence inputs | session-close metadata, executive/session diagnostics, tests | no | yes, metadata only | no | yes | no | medium | none smaller today |

## Ranked Deletion Order

1. outward `objective_gap_unchanged_attempts`
2. outward `enforcement_pass`
3. challenge-report context family: `active_categories`, `custom_paths`, `config_warnings`
4. metadata challenge summary aliases: `challenge_unverified_categories`, `challenge_uncheckable_categories`
5. only later, if bridges are rewritten and re-proved: `proceed`
6. later still or blocker-scoped: `feedback_mode`, `terminate_session`, `stop_stage`, `objective_gap_reason`, and outward requirement/truth `gap_entries`

## Exact Answers To The Current Ranking Questions

### Is outward `objective_gap_unchanged_attempts` still the best first cut?

Yes.

It remains projection-only, already survives canonically on
`kernel.transition.next_memory.objective_gap_unchanged_attempts`, and no
theorem-backed adapter currently uses the outward field to decide its bounded
control quotient. The live consumers are response payload, session-close
metadata, OpenAI assisted forwarding/tests, and stop/core tests, which makes
this a focused compatibility cut rather than a semantic or bridge-logic cut.

### Does `enforcement_pass` truly rank ahead of `proceed`?

Yes, but with an important caveat.

`enforcement_pass` is not pure residue today because OpenAI assisted still uses
it in bridge control logic. It still ranks ahead of `proceed` because it has a
narrower live reader set and its meaning is closer to a convenience alias over
completed-session status. `proceed` remains a deeper quotient field because
Claude native, Gemini native, and OpenAI assisted all branch on it directly.

### Why are these not early candidates?

- `feedback_mode`, `terminate_session`, `stop_stage`:
  all three are still load-bearing for theorem-backed bridge behavior, so they
  fail the adapter-safety gate for an early cut
- `objective_gap_reason`:
  it is not canonical claim-core, but it is still the clearest bounded
  explanation surface for operators and current bridges
- outward requirement/truth `gap_entries`:
  they remain witness continuity and persistence surfaces, are explicitly
  tested, and are already known over-compression traps; they are not early
  residue even though they are response-edge compatibility serialization

## Next Honest Move

The next honest move is `FP-2`, one exact outward deletion of
`objective_gap_unchanged_attempts`, followed immediately by theorem
re-strengthening over the smaller outward surface.
