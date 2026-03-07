# Context Budget Baseline (2026-03-05)

Historical evidence only. Not active runtime authority.

## Scope

- Measurement target: Gemini hook bridge execution context payload size.
- Token estimator: `len(text) // 4` (same lightweight heuristic used by runtime for learned-pattern budgeting).
- Baseline mode: fresh initialized project, no learned entries, no graveyard matches.

## Reproduction

```bash
tmp_root="$(mktemp -d /tmp/cortex-context-baseline-XXXXXX)"
./.venv/bin/cortex init --root "$tmp_root"
./.venv/bin/cortex runtime install --profile gemini --root "$tmp_root"

printf '{"session_id":"baseline","hook_event_name":"SessionStart","cwd":"'"$tmp_root"'","timestamp":"2026-03-05T00:00:00Z"}' \
  | python3 -m cortex_ops_cli.gemini_hooks SessionStart --root "$tmp_root" > /tmp/sessionstart.json

printf '{"session_id":"baseline","hook_event_name":"BeforeAgent","prompt":"Continue."}' \
  | python3 -m cortex_ops_cli.gemini_hooks BeforeAgent --root "$tmp_root" > /tmp/beforeagent.json
```

## Baseline Results

- SessionStart `hookSpecificOutput.additionalContext`
  - chars: `6774`
  - estimated tokens: `1693`
  - composition: identity preamble + Layer 1 Part A
- BeforeAgent `hookSpecificOutput.additionalContext`
  - chars: `496`
  - estimated tokens: `124`
  - composition: Layer 1 Part B only

## Guardrail Thresholds

- SessionStart baseline budget threshold in tests: `<= 1800` est tokens.
- BeforeAgent anchor budget threshold in tests: `<= 140` est tokens.
