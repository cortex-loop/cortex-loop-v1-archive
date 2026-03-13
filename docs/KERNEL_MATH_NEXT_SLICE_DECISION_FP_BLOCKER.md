# FP Blocker Decision: Stop After Final-Polish Reductions

Status: landed blocker-clearing decision artifact for the final-polish program
on `codex/kernel-math-method-hardening`

## Seam

Clear the exact blocker named by `FP-8`: decide whether any remaining
downstream response-edge survivor is an honest next reduction target, or
whether the final-polish program should stop because the remaining fields are
still justified by mission, operator truth, persistence truth, or theorem-
backed adapter behavior.

Candidates compared:

1. metadata challenge summary aliases:
   - `challenge_unverified_categories`
   - `challenge_uncheckable_categories`
2. challenge `ok`
3. `missing_categories`
4. `proceed`

## Observed Candidate Comparison

| candidate | current producer | current consumers | persistence usage | theorem-backed adapter usage | operator-truth role | replacement required if deleted | decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| metadata challenge summary aliases (`challenge_unverified_categories`, `challenge_uncheckable_categories`) | `StopPathRunner.close_session_metadata(...)` projects `_derived_challenge_unverified_categories(...)` and `_derived_challenge_uncheckable_categories(...)` in `cortex/stop_runtime.py:503-508` from `challenge_report.results` statuses | non-executive session-close metadata plus focused assertions in `tests/test_stop_runtime.py:4015-4016` and `tests/test_core.py:2975-2980` | yes; they are the current compact structured verification-gap summary on the session metadata surface | no | yes; they preserve structured verification status on the non-executive close path where top-level warnings are only prose | nested `challenge_report.unverified_categories` / `challenge_report.uncheckable_categories` or a new structured metadata replacement; no exact same-surface replacement exists today | blocker-scoped |
| challenge `ok` | `_serialize_challenge_report(...)` emits `ok` in `cortex/stop_runtime.py:1198-1202` from explicit challenge state | response payload, executive stop persistence expectations in `tests/test_core.py:615-626`, focused response assertions in `tests/test_stop_runtime.py:1983` / `tests/test_stop_runtime.py:2384`, and theorem-backed Gemini retry logic in `cortex_ops_cli/gemini_hooks.py:199-200` | yes; persisted in the executive stop claim surface | yes; Gemini native uses it behaviorally | yes; it is the smallest public verdict on challenge success or failure | an exact same-surface boolean would still have to be recomputed from the same challenge state and would not shrink the public quotient | blocker-scoped |
| `missing_categories` | `_serialize_challenge_report(...)` emits `_derived_challenge_missing_categories(...)` in `cortex/stop_runtime.py:1198-1199`, `cortex/stop_runtime.py:1216-1221` | response payload, executive persistence expectations in `tests/test_core.py:621-624`, focused runtime assertions in `tests/test_stop_runtime.py:4010`, and theorem-backed Gemini retry reasoning in `cortex_ops_cli/gemini_hooks.py:211-214` | yes; persisted in the executive stop claim surface | yes; Gemini native uses it behaviorally for retry/explanation | yes; it is the clearest structured explanation of which challenge classes are missing | only prose warnings or `challenge_coverage_missing`, both weaker than the current structured list | blocker-scoped |
| `proceed` | `_project_stop_claim_surface(...)` derives it in `cortex/stop_runtime.py:777-781` from explicit `claims`, `action`, and `transition` | response payload, hook formatting in `cortex/hooks/_shared.py:84-103`, Gemini control flow in `cortex_ops_cli/gemini_hooks.py:93-122`, and OpenAI-assisted control flow in `cortex_ops_cli/openai_app_server_bridge.py:45-47`, `cortex_ops_cli/openai_app_server_bridge.py:112-124`, `cortex_ops_cli/openai_app_server_bridge.py:233-239` | not as a separate metadata alias, but part of the returned/public control quotient and widely asserted in tests | yes; it is behaviorally load-bearing across the theorem-backed runtime set | yes; it is the explicit public continue/block control bit | a bridge redesign across the theorem-backed set, not a simple replacement | blocker-scoped |

## Decision

No exact next implementation seam is honestly unlocked.

The honest answer is to stop here: the remaining downstream survivors are still
justified by mission and adapter truth.

## Why The Program Stops Here

The remaining candidates all fail the current deletion bar for one of three
reasons:

- they still carry theorem-backed behavioral meaning (`proceed`, challenge
  `ok`, `missing_categories`)
- they still carry structured persistence truth that has no exact same-surface
  replacement today (`challenge_unverified_categories`,
  `challenge_uncheckable_categories`)
- deleting them now would not sharpen the kernel boundary; it would either
  weaken operator truth or force a broader response-edge redesign

That means the honest blocker is not "find one more field by taste." It is
"stop, because the remaining survivors are still justified."

## Program-Level Outcome

The final-polish program is complete on current repo truth:

- low-risk outward residue has already been removed
- reduced-surface conservativity and affected hook/bridge contracts were
  re-closed
- the final-minimal boundary question was answered explicitly in `FP-8`
- the downstream blocker was cleared here, and the answer is that no further
  reduction is honestly justified today

## Next Honest Move

Stop. No further implementation seam is selected from the current final-polish
program.

Any later reduction would need a new authority program and new live evidence
that one of the currently justified survivors has stopped being load-bearing
for operator truth, persistence truth, or theorem-backed adapter behavior.
