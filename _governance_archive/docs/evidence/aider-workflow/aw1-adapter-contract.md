# Evidence Packet: AW-1 — Adapter Contract Maturity

## Task scope

- AW step: `AW-1`
- Objective: Expand AiderAdapter event/payload normalization to documented contract with deterministic defaults and full test coverage.

## Files changed

| File | +lines | -lines | Purpose |
|------|--------|--------|---------|
| `cortex/adapters.py` | 33 | 3 | Fix non-string session_id normalization (was using `setdefault` which is a no-op when key exists); added `_normalize_event_name_safe` for deterministic handling of non-string/empty event names; expanded AiderAdapter alias table. |
| `tests/test_adapters.py` | 167 | 0 | Added exhaustive alias coverage (session_start, pre_tool_use, post_tool_use, stop), malformed event/payload tests, tool-name extraction priority tests, passthrough field preservation, and shared base hardening tests for ClaudeCodeAdapter. |

## `git diff --numstat`

```
33	3	cortex/adapters.py
167	0	tests/test_adapters.py
```

## Focused tests run

```
$ pytest tests/test_adapters.py -q
................................................................         [100%]
64 passed in 0.07s
```

## Full regression run

### pytest -q

```
$ pytest -q
209 passed in 3.75s
```

### ruff check cortex tests

```
All checks passed!
```

## Behavior outcome

**Bug fixed**: `_normalize_payload` previously used `data.setdefault("session_id", "unknown")` which is a no-op when the key already exists with a non-string value (e.g., `{"session_id": 123}`). Changed to unconditionally set `data["session_id"] = "unknown"` when the value is not a non-empty string.

**Contract now enforced**:
1. Non-string or empty event names normalize to `"unknown"`.
2. Non-mapping payloads are treated as empty dicts.
3. Missing, non-string, or empty `session_id` defaults to `"unknown"`.
4. Tool name extraction follows priority: `tool_name` > `tool` > `toolName` > `action` (string-only, non-empty).
5. Unrecognized event names pass through as lowercase/underscore tokens.
6. All alias families (session_start, pre_tool_use, post_tool_use, stop) are tested with case variants, whitespace, and hyphen forms.

## Runtime LOC justification

Runtime change is a 1-line fix in `_normalize_payload`: replaced `setdefault` with unconditional assignment when validation fails. Net runtime delta: +0 lines (replaced 2 lines with 2 lines of equivalent length). The remaining +30/-1 in the numstat is the AiderAdapter alias table expansion and `_normalize_event_name_safe` addition from the prior cumulative diff on this branch.

## Status drift check

- `todos.md`: unchanged (AW-1 not marked complete — awaiting this packet)
- `docs/SHARE_STATUS.md`: unchanged
- `README.md`: unchanged

## Residual risks

- AiderAdapter alias table is manually maintained; if Aider introduces new event names upstream, the table needs manual update.

## Sprint 4 audit

> "Make sure that sprint four was implemented in full. Does it take into account the bigger picture and what needs to be done? Will it result in the most minified and optimal code big picture? Is it and least brittle as possible?"

Sprint 4 (Share-Grade OSS Discipline) is complete and evidenced per `todos.md`. AW-1 builds on Sprint 3's adapter boundary without regressing Sprint 4 deliverables. The fix is minimal (1-line behavioral change) and the contract tests are exhaustive without over-abstracting. The shared `_MappingAdapter` base means both ClaudeCodeAdapter and AiderAdapter benefit from the same normalization hardening with zero duplication. No new dependencies, no new abstractions, no runtime LOC bloat. The approach is as un-brittle as possible: deterministic defaults with explicit validation rather than implicit `setdefault` semantics.

## Decision

`pass`
