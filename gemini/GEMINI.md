# Cortex Runtime Instructions (Gemini CLI)

## Purpose

Cortex is enforcing completion-time quality gates on this project through Gemini CLI hooks.

## Files Written by `cortex runtime install --profile gemini`

- `.gemini/settings.json`
- `.gemini/GEMINI.md`

## What Cortex Gives You At `SessionStart`

- Gemini `SessionStart` front-loads one short kernel-owned completion preview before the heavier Cortex session context.
- That preview is there to make the finish line clearer before the first failed stop, not to add a repeated checklist.
- It appears once only. The per-turn `BeforeAgent` hook still handles Part B executive anchoring separately and does not repeat the preview.

## Enforcement Expectations

When producing final responses (`AfterAgent`), include Cortex stop markers
directly in the final response body using one-line `STOP_FIELDS_JSON:` with
valid JSON. Do not emit the marker through a shell command or by writing it to
another file.

In strict mode, each `challenge_coverage` category must be an object with
`covered: true` and a non-empty `evidence` list. Bare booleans are not enough.
For passing `requirement_audit.items`, use exact `status: "pass"` or
`status: "fail"` and include `evidence` for every pass item.

Example:

`STOP_FIELDS_JSON: {"challenge_coverage":{"null_inputs":{"covered":true,"evidence":["src/module.py"]},"boundary_values":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"error_handling":{"covered":true,"evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]},"graveyard_regression":{"covered":true,"evidence":["tests/test_normalize_port.py"]}},"truth_claims":{"tests_ran":["python3 -m pytest -q tests/test_normalize_port.py"],"modified_files":["src/module.py"]},"requirement_audit":{"items":[{"id":"BUGFIX","status":"pass","evidence":["src/module.py"]},{"id":"TEST","status":"pass","evidence":["cmd:python3 -m pytest -q tests/test_normalize_port.py"]}],"completeness_verdict":"pass"}}`

If markers are omitted or malformed, Cortex will treat the completion claim as incomplete and return correction feedback.

## Adapter And Bridge Contract

- Hook bridge entrypoint: `python3 -m cortex_ops_cli.gemini_hooks <HookEvent>`
- Required hook events: `SessionStart`, `BeforeTool`, `AfterTool`, `BeforeAgent`, `AfterAgent`
- Adapter path in `cortex.toml`: `cortex.adapters.gemini:GeminiAdapter`

## Known Caveats And Status

- Status: `Shipped with watchlist` on the current validated `gemini-cli 0.32.0` surface. Gemini is a live-proven runtime surface and preserves the truthful boundary.
- Latest official stable is `gemini-cli 0.33.1`. The latest docs review did not reveal a new Gemini hook family Cortex needs to adopt, but the attempted `0.33.1` rerun on 2026-03-14 hit repeated `MODEL_CAPACITY_EXHAUSTED` `429` failures on `gemini-2.5-flash`, so the validated packet remains `0.32.0`.
- The remaining watchlist is operational: after a blocked malformed stop, Gemini CLI can stay resident until the operator terminates it, even though Cortex has already closed the session truthfully.
- Non-blocking Cortex warnings are surfaced back to Gemini as `systemMessage` text.
- Blocking outcomes return hook `decision=deny` with a reason.
- Per-turn executive anchor delivery is handled by the `BeforeAgent` hook (`hookSpecificOutput.additionalContext`).
- Full runtime status and watchlist evidence stay in the main Cortex adapter reference and adapter validation ledger.
