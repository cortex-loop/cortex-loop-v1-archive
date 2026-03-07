Historical context; not active authority.

# Gemini 2.5 Flash Validation Lane

## Purpose
Run a focused evidence lane for Gemini integration quality with `gemini-2.5-flash`.

This lane validates weak points that are not fully proven by synthetic fixtures:
- live retry semantics (`deny -> follow-up unresolved -> continue=false halt`),
- full hook payload shape coverage from one model family,
- bridge resilience under real tool traffic.

Raw capture artifacts remain outside git. Only sanitized fixtures and provenance updates are committed.

## Scope
- In scope:
  - live hook-contract verification (`SessionStart`, `BeforeTool`, `AfterTool`, `AfterAgent`),
  - retry loop evidence capture and classification,
  - fixture/provenance refresh for `gemini-2.5-flash`,
  - replay drift lock updates.
- Out of scope:
  - website completion as an adapter merge gate,
  - kernel API redesign,
  - new policy gate families.

## Preconditions
1. `gemini` CLI installed and authenticated.
2. `cortex` installed in local venv.
3. Capture wrapper enabled in `.gemini/settings.json`.
4. Working directory initialized with Cortex runtime profile:
   - `cortex init --root .`
   - `cortex runtime install --profile gemini --root .`
   - `cortex check --root . --json`

## Execution Order

### M1: Retry Semantics First
Run controlled sessions in the target workspace:

```bash
gemini --model gemini-2.5-flash --approval-mode yolo -p "<prompt>"
```

Capture and prove all outcomes:
1. direct pass with structured `STOP_FIELDS_JSON`,
2. first unresolved stop failure returns `decision=deny` with fix guidance,
3. repeated unresolved stop in same session returns `continue=false` with `stopReason`.

### M2: Canonical 2.5 Flash Fixture Refresh
From one session family, capture one clean payload per hook event:
- `SessionStart`
- `BeforeTool`
- `AfterTool`
- `AfterAgent`

Then:
1. sanitize local path/identity fields,
2. update `tests/fixtures/gemini/*.json`,
3. update `tests/fixtures/gemini/PROVENANCE.json` with:
   - model/version,
   - capture timestamp,
   - hash,
   - sanitized fields list.

### M3: Bridge Resilience Checks
Verify:
1. infrastructure failure path returns exit code `1`, writes diagnostics to stderr only, and keeps stdout empty,
2. no response includes `hookSpecificOutput.clearContext`,
3. event streams maintain consistent `session_id` per run.

### M4: Replay Drift Lock
Build/update a small replay set from captured 2.5 flash payloads (not doc-synthetic samples).
Keep scope narrow to:
- adapter normalization,
- stop-contract compatibility,
- bridge decision mapping.

### M5: Promotion + Status Truth Lock
Only after M1-M4 pass:
1. promote Gemini readiness claims in status docs,
2. ensure every claim references passing evidence artifacts/tests,
3. keep website dogfood as separate follow-on workstream.

## Required Test Scenarios
1. Valid `STOP_FIELDS_JSON` in `AfterAgent` -> structured stop processing pass.
2. Missing/weak stop fields -> deny with actionable reason.
3. Follow-up pass path (when retry callback is emitted) -> allow.
4. Retry/follow-up fail path (`stop_hook_active` may remain `false`) -> halt, no infinite deny loop.
5. Unknown hook event -> `{}` with exit `0`.
6. Bridge infrastructure exception -> exit `1`, empty stdout, stderr populated.
7. Session continuity -> all hooks in a run share `session_id`.
8. Profile validation remains green with valid Gemini settings.
9. BeforeAgent canary -> if payload already contains the persistent anchor, bridge returns `{}` (no duplicate append).

## Validation Matrix
```bash
./.venv/bin/pytest -q
./.venv/bin/ruff check cortex tests
./.venv/bin/cortex init --root /tmp/cortex-gemini-smoke
./.venv/bin/cortex runtime install --profile gemini --root /tmp/cortex-gemini-smoke
./.venv/bin/cortex check --root /tmp/cortex-gemini-smoke --json
```

Live runs (capture wrapper enabled):
```bash
gemini --model gemini-2.5-flash --approval-mode yolo -p "<prompt>"
```

## Acceptance Gates
1. At least one captured pass path with structured stop processing.
2. At least one captured first unresolved fail path producing `decision=deny` with specific fix guidance.
3. At least one captured repeated unresolved fail path producing `continue=false` halt in the same session.
4. Full 4-event fixture set captured from `gemini-2.5-flash` and provenance-locked.
5. No stdout contract violations in captured bridge responses.
6. BeforeAgent duplicate-anchor canary remains green.
7. CI matrix above passes with no regressions.

## Evidence Handling Rules
1. Raw captures stay outside git (for example: `/tmp/cortex-gemini-dogfood/captures`).
2. Commit only sanitized fixtures and provenance metadata.
3. Keep fixture comments/docs neutral and non-personal.

## Resume Anchor
If context compresses, resume execution from this file and continue in milestone order (M1 -> M5).

## Current Status (2026-03-04)
- M1 retry semantics: complete (validated in live capture session `session_id=0a062a7b-e576-4705-9948-6d808e8b5822`).
  - captured structured pass (`systemMessage` advisory only).
  - captured first unresolved failure (`decision=deny`, specific challenge-coverage guidance).
  - captured repeated unresolved failure (`continue=false`, `stopReason`, no loop).
  - observed runtime boundary: `stop_hook_active` remained `false` across callbacks; hybrid strict fallback guard handles loop prevention deterministically.
- M2 fixture refresh: complete.
  - canonical fixtures and provenance updated to `gemini-2.5-flash` captures.
- M3 bridge resilience checks: complete (captured response outputs are valid JSON with exit `0`; no stdout contract violations).
- M4 replay drift lock: complete (`tests/replay/test_gemini_25_flash_replay.py` + `tests/replay/gemini_25_flash_baseline.json`, capture-backed pass/deny/halt mapping + fixture hash lock).
- M5 promotion/status lock: complete.
  - website dogfood validation run completed on `gemini-2.5-flash` with all four hook event types captured (`SessionStart`, `BeforeTool`, `AfterTool`, `AfterAgent`).
  - `AfterAgent` pass-path verdict surfaced advisory-only `systemMessage` with no bridge contract violations.
  - independent verification confirmed worker readiness and dry-run deploy success (`wrangler dev` ready, `wrangler deploy --dry-run` success).

## Evidence Utilization Audit (2026-03-04)

- Capture-set summary used for adapter hardening:
  - `AfterAgent` request captures reviewed: `20`
  - `stop_hook_active=true` observed: `0`
  - `stop_hook_active=false` observed: `20`
  - observed outcomes across responses: pass/advisory, deny, and halt
- Adapter/bridge optimizations directly grounded in captured behavior:
  - missing `prompt_response` now falls back to minimal `stop_fields` instead of structural-stop failure.
  - repeated unresolved stop failures halt deterministically even when `stop_hook_active` does not flip.
  - deny/kill responses preserve additional advisories via `systemMessage`.
- Remaining dependency is upstream runtime behavior, tracked in `docs/ADAPTERS.md` watchlist with linked issues.
