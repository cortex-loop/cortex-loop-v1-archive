# FP-4 Decision: Second Stop Residue Cut

Status: landed decision artifact for the active final-polish program on
`codex/kernel-math-method-hardening`

## Seam

Compare the second deletion candidates on live code and tests after `FP-2`
removed outward `objective_gap_unchanged_attempts` and `FP-3` re-closed the
reduced-surface theorem/contract story.

Candidates compared:

1. outward `enforcement_pass`
2. challenge-report context family:
   - `active_categories`
   - `custom_paths`
   - `config_warnings`
3. metadata challenge summary aliases:
   - `challenge_unverified_categories`
   - `challenge_uncheckable_categories`
4. outward `proceed` as the explicit high-risk control comparator

## Observed Producers And Consumers

| candidate | current producer | current consumers | theorem-backed adapter reads behaviorally | persistence / metadata assertion | canonical claim / control meaning | operator-facing witness / report value | deletion risk | exact replacement if deleted | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| outward `enforcement_pass` | `_project_stop_claim_surface(...)` derives it from `session_status` in `cortex/stop_runtime.py:771-788`; projected in `response_payload(...)` and `close_session_metadata(...)` at `cortex/stop_runtime.py:498-541`, `cortex/stop_runtime.py:599-645` | response payload, close-session metadata, OpenAI assisted `_bridge_stop_summary(...)` and `_assisted_terminal_state(...)` / `_should_attempt_assisted_correction(...)` in `cortex_ops_cli/openai_app_server_bridge.py:74-84`, `cortex_ops_cli/openai_app_server_bridge.py:566-590`; asserted in `tests/test_stop_runtime.py:1955-2013`, `tests/test_stop_runtime.py:2762-2806` | yes, but only OpenAI assisted | yes, close-session metadata | no; convenience alias over completed-session status | low | derive from `session_status == "completed"` anywhere it is still needed | next deletion |
| challenge-report context family (`active_categories`, `custom_paths`, `config_warnings`) | `_serialize_challenge_report(...)` in `cortex/stop_runtime.py:1188-1213`; live config is threaded from `cortex/core.py:402-407`, `cortex/core.py:452-460` | outward `response["challenge_report"]`, executive stop persistence path via `record_stop_failure_event(...)`, and focused report-shape tests in `tests/test_stop_runtime.py:3996-4023` | no | yes, executive stop persistence stores serialized `challenge_report` when executive memory is enabled | no | yes; this is current report/config context rather than canonical stop quotient | medium-high | derive `active_categories` / `custom_paths` from live config when rendering and fold `config_warnings` into `challenge_diagnostics` or report-only witness prose | later deletion |
| metadata challenge summary aliases (`challenge_unverified_categories`, `challenge_uncheckable_categories`) | close-session metadata projection in `cortex/stop_runtime.py:504-508` from `challenge_report` result statuses | session metadata and focused metadata assertions in `tests/test_stop_runtime.py:4020-4022`, `tests/test_core.py:2968-2980` | no | yes; they are metadata-only summaries | no | yes; they are the only compact structured session-close summary of unverified / uncheckable challenge categories on the non-executive path | medium-high | no exact same-surface replacement today; executive `challenge_report` can replace them only when executive memory is enabled | blocker-scoped for now |
| outward `proceed` | `_project_stop_claim_surface(...)` derives it in `cortex/stop_runtime.py:783-787`; projected in `response_payload(...)` at `cortex/stop_runtime.py:643-644` | response payload, Claude native hook formatter in `cortex/hooks/_shared.py:96-103`, Gemini native hook output in `cortex_ops_cli/gemini_hooks.py:93-124`, OpenAI assisted forwarding in `cortex_ops_cli/openai_app_server_bridge.py:43-62`; asserted broadly in `tests/test_stop_runtime.py:1955-2013`, `tests/test_hooks.py:520-623`, `tests/test_openai_app_server_bridge.py:1480-1665` | yes, across the theorem-backed hook/runtime set | no close-session metadata transport, but it is part of the live hook/output quotient | yes; this is a current public control quotient field | yes; it is the clearest direct hook/output control bit | high | rewrite hook/bridge logic to the explicit `session_status` / `stop_stage` / `recommend_revert` tuple and re-prove every theorem-backed runtime surface | blocker-scoped for now |

## Decision

The ranking is still unambiguous on current repo truth.

- `enforcement_pass` remains the exact winning next deletion target for `FP-5`
- the challenge-report context family is later, not next, because cutting it
  is a report-surface redesign rather than a single low-risk alias removal
- metadata challenge summary aliases are blocker-scoped for now because the
  current non-executive session-close surface has no exact structured
  replacement
- `proceed` still loses outright because it remains load-bearing for the
  theorem-backed hook/runtime control quotient

## Why `enforcement_pass` Still Beats `proceed`

`proceed` is still the bridge-safety loser because Claude native and Gemini
native both branch on it directly, and OpenAI assisted still forwards it as
part of the assisted stop summary. By contrast, `enforcement_pass` has one
behavioral bridge reader set, limited to OpenAI assisted, and its meaning is
already a strict alias of completed-session status.

That means `FP-5` can be one bounded alias deletion plus one bounded bridge
re-proof, while a `proceed` deletion would immediately widen into hook/output
control redesign.

## Next Honest Move

`FP-5` should delete outward `enforcement_pass`.
