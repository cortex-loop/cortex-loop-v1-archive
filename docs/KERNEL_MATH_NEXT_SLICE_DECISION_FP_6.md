# FP-6 Decision: Challenge Report Residue Cut

Status: landed decision artifact for the active final-polish program on
`codex/kernel-math-method-hardening`

## Seam

Compare exactly one challenge-report context reduction seam from live code and
tests after `FP-5` removed outward `enforcement_pass`.

Candidates compared:

1. `active_categories`
2. `custom_paths`
3. `config_warnings`
4. derived `ok`
5. derived category summary lists:
   - `missing_categories`
   - `unverified_categories`
   - `uncheckable_categories`

## Observed Producers And Consumers

| candidate | current producer | current consumers | theorem-backed adapter reads behaviorally | persistence / metadata assertion | canonical claim / control meaning | operator-facing witness / report value | deletion risk | exact replacement if deleted | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `active_categories` | `_serialize_challenge_report(...)` projects it from `active_challenge_categories` or `_derived_challenge_result_categories(...)` in `cortex/stop_runtime.py:1180-1196`; config is threaded from `cortex/core.py:402-407`, `cortex/core.py:433-460` | outward `response["challenge_report"]`; asserted in `tests/test_stop_runtime.py:4006-4015` | no | no | no | yes; this is current operator-facing context for the configured challenge set | medium | derive from `challenge_report["results"]` when only result categories are needed, or from the live SessionStart challenge config when full configured-set context is needed | later deletion |
| `custom_paths` | `_serialize_challenge_report(...)` projects it from `custom_challenge_paths` in `cortex/stop_runtime.py:1180-1197`; config is threaded from `cortex/core.py:402-407`, `cortex/core.py:433-460` | outward `response["challenge_report"]`; asserted in `tests/test_stop_runtime.py:4006-4015` | no | no | no | yes; this is current operator-facing report context for custom challenge sources | medium | derive from live challenge config on the support path that still wants it | later deletion |
| `config_warnings` | `_serialize_challenge_report(...)` projects `_derived_challenge_config_warnings(...)` in `cortex/stop_runtime.py:1180-1205`, `cortex/stop_runtime.py:1073-1106` | outward `response["challenge_report"]`; asserted in `tests/test_stop_runtime.py:4008-4010` | no | no | no | yes, but only as duplicated warning context | low | top-level `warnings`, which already re-emit the same `_derived_challenge_config_warnings(...)` output in `_derived_stop_warnings(...)` at `cortex/stop_runtime.py:956-967`; surviving `challenge_diagnostics` still carry typed challenge witness detail | next deletion |
| derived `ok` | `_serialize_challenge_report(...)` projects `_derived_challenge_ok(...)` from canonical `challenge_ok` in `cortex/stop_runtime.py:1206`, `cortex/stop_runtime.py:1256-1263` | outward `response["challenge_report"]`; Gemini retry gate reads it in `cortex_ops_cli/gemini_hooks.py:198-200`; asserted in `tests/test_core.py:1118-1120`, `tests/test_core.py:2960-2967`, `tests/test_hooks.py:520-566` | yes | no | yes, as current bridge-compatible public summary of canonical challenge success | yes | high | rewrite theorem-backed Gemini/hook logic to branch directly on surviving canonical claim carriers and then re-prove the bridge quotient | blocker-scoped for now |
| `missing_categories` | `_serialize_challenge_report(...)` projects `_derived_challenge_missing_categories(...)` in `cortex/stop_runtime.py:1198`, `cortex/stop_runtime.py:1220-1225` | outward `response["challenge_report"]`; Gemini retry reason reads it in `cortex_ops_cli/gemini_hooks.py:210-215`; executive stop persistence reads it in `cortex/executive.py:176-217`; asserted in `tests/test_stop_runtime.py:4012-4015`, `tests/test_core.py:853-854` | yes | yes | no, but it is still part of the current theorem-backed retry / persistence quotient | yes | high | derive directly from `challenge_report["results"]` and re-prove both Gemini retry reasoning and executive stop-persistence signatures | blocker-scoped for now |
| `unverified_categories` | `_serialize_challenge_report(...)` projects `_derived_challenge_unverified_categories(...)` in `cortex/stop_runtime.py:1199`, `cortex/stop_runtime.py:1228-1239` | outward `response["challenge_report"]`; session-close metadata projects `challenge_unverified_categories` in `cortex/stop_runtime.py:503-505`; asserted in `tests/test_stop_runtime.py:4013-4018`, `tests/test_core.py:2960-2980` | no | yes | no | yes; compact structured operator summary of challenge verification gaps | medium-high | no exact same-surface replacement today; top-level `warnings` carry prose, but the current non-executive metadata surface still persists the structured list | blocker-scoped for now |
| `uncheckable_categories` | `_serialize_challenge_report(...)` projects `_derived_challenge_uncheckable_categories(...)` in `cortex/stop_runtime.py:1200`, `cortex/stop_runtime.py:1242-1253` | outward `response["challenge_report"]`; session-close metadata projects `challenge_uncheckable_categories` in `cortex/stop_runtime.py:506-508`; asserted in `tests/test_stop_runtime.py:4014-4018` | no | yes | no | yes; compact structured operator summary of challenge verification gaps | medium-high | no exact same-surface replacement today; top-level `warnings` carry prose, but the current non-executive metadata surface still persists the structured list | blocker-scoped for now |

## Decision

The next honest cut is still unambiguous on current repo truth.

- `config_warnings` is the exact winning deletion target for `FP-7`
- `custom_paths` and `active_categories` are later deletions, not the next cut
- derived `ok` and `missing_categories` are blocker-scoped because they still
  participate in theorem-backed adapter or executive behavior
- `unverified_categories` and `uncheckable_categories` are blocker-scoped for
  now because the current non-executive metadata surface still stores them as
  structured session-close summaries

## Why `config_warnings` Wins

`config_warnings` is the only candidate in this comparison that is both:

- non-behavioral for every theorem-backed adapter on the current shipped set
- already duplicated at another surviving outward surface

That second point matters. The same `_derived_challenge_config_warnings(...)`
output already survives at top-level `warnings` through
`_derived_stop_warnings(...)`, so deleting `challenge_report["config_warnings"]`
shrinks only report-local duplication rather than removing the only surviving
operator-facing explanation.

`custom_paths` and `active_categories` still beat neither adapters nor
persistence, but they do more explanatory work than `config_warnings`: they are
the report-local view of which challenge sources and configured categories the
run actually used. `config_warnings` carries weaker standalone value because
that same text is already promoted into the top-level warning surface.

## Next Honest Move

`FP-7` should delete outward `challenge_report["config_warnings"]`.
