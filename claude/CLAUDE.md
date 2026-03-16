# Cortex Runtime Instructions (Claude Code)

## Purpose

Cortex is enforcing completion-time quality gates on this project through Claude Code hooks.
This shipped profile doc is frozen as part of the final v1 archive point.

## Files Written by `cortex runtime install --profile claude`

- `.claude/settings.json`
- `.claude/CLAUDE.md`

## What Cortex Gives You Before `Stop`

- Claude `SessionStart` now front-loads one short kernel-owned completion preview.
- If Claude emits `InstructionsLoaded`, Cortex records it in session events for observability only. That hook is fail-open and does not change stop or tool semantics.
- `PostToolUseFailure` can add narrow kernel-owned recovery context after a failed tool call without moving stop meaning out of Cortex.
- If `Stop` blocks completion on a repairable gap, Claude may also receive a short kernel-derived repair focus through the same kernel-owned stop result.
- Use the early surfaces when you are heading toward completion: start gathering truthful `challenge_coverage` and `truth_claims` evidence, and prepare `requirement_audit` only when traceability is configured for the session.
- The goal is to make the finish line clearer before `Stop`, not to add a repeated checklist. `Stop` remains the hard truthful boundary if completion evidence is missing or malformed.

## Enforcement Expectations

- Treat hook output as policy, not optional advice.
- Keep changes small and load-bearing.
- Claude Stop hooks deliver completion evidence through `last_assistant_message`. End completion claims with one-line `STOP_FIELDS_JSON` so the Claude adapter can normalize it into `payload.stop_fields` before strict evaluation.

Cortex expects challenge coverage at stop:
- `null_inputs`
- `boundary_values`
- `error_handling`
- `graveyard_regression`

When a category is covered in strict mode, use an object with evidence, not a bare boolean:

`"boundary_values":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]}`

If a category is not honestly evidenced yet, keep working. Do not claim completion
with `covered: true` and an empty evidence list.

In strict mode, invariant failure should be treated as a revert signal.

If an approach failed, include `failed_approach` with:
- `summary`
- `reason`
- `files`

If requirement traceability is configured, include `requirement_audit` and all required IDs.
For pass items, use exact `status: "pass"` and include `evidence`. Do not use
`status: "satisfied"` or note-only summaries for passing requirements.

When claiming completion facts, include `truth_claims`:
- `modified_files`: files you actually changed
- `tests_ran`: test commands you actually ran

If you need a small additional test edit to make challenge coverage truthful, make
that edit and list every changed file in `truth_claims.modified_files`.

Stop trailer format:

`STOP_FIELDS_JSON: {"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["src/app.py"]},"boundary_values":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"error_handling":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"graveyard_regression":{"covered":true,"evidence":["tests/test_app.py"]}},"truth_claims":{"modified_files":["src/app.py","tests/test_app.py"],"tests_ran":["python3 -m pytest -q tests/test_app.py"]},"requirement_audit":{"items":[{"id":"BUGFIX","status":"pass","evidence":["src/app.py"]},{"id":"TEST","status":"pass","evidence":["cmd:python3 -m pytest -q tests/test_app.py"]}],"completeness_verdict":"pass"},"failed_approach":{"summary":"...","reason":"...","files":["path/to/file"]}}`

Use valid one-line JSON and keep the field names exact.

## Adapter Contract

- Adapter path in `cortex.toml`: `cortex.adapters.claude:ClaudeAdapter`
- Required hook commands: `SessionStart`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `Stop`
- Optional telemetry hook commands: `InstructionsLoaded`
- Runtime hook schema is pinned in `.claude/settings.json` (`claude_native_v1`, rollback `legacy_json_v0`)

## Known Caveats

- Status: `Shipped`. Claude is the strongest current runtime, the truthful boundary is live-proven, and the remaining caveat is minor.
- If a host regression suppresses startup context on an older Claude Code build, rely on the installed tool hooks plus `Stop`, and run `cortex repomap --root .` explicitly when needed.
- `InstructionsLoaded` is telemetry only. It records the raw host payload in session events when a session id is present and otherwise fails open with `{}`.
- Permission mediation beyond `PreToolUse` is not part of the shipped Claude profile.
- The current official Claude hook surface is broader than the shipped profile. `PreCompact` remains probe-only; notification, worktree, session-end, setup, and similar lifecycle hooks stay docs-only; prompt, elicitation, and multi-agent hooks stay unshipped unless they earn a narrow kernel-preserving gain.
- Full runtime status and evidence stay in the main Cortex adapter reference and adapter validation ledger.
- Each hook module also accepts `--root` and `--config` for manual testing.
