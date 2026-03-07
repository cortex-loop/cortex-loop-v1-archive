# AW1–AW6 File-by-File LOC Audit Ledger

Date: 2026-03-01
Branch audited: `codex/aider-integration`
Auditor: Codex

## 1) Scope and Reconciliation

Primary scope (requested): AW1–AW6 commits
- `a8b238e` (AW-1)
- `53fa4ff` (AW-2)
- `129013e` (AW-3)
- `2cfdf87` (AW-4)
- `796a970` (AW-5)
- `942237a` (AW-6)

Line totals for AW1–AW6 scope:
- Added: **2465**
- Deleted: **55**
- Net: **+2410**

Why prior number was `+2679/-56`:
- That includes AW-0 contract-freeze commit `6232d9f`:
  - Added: `+214`
  - Deleted: `-1`
- AW0 + AW1–AW6 = `+2679/-56`.

## 2) LOC Ledger (Every File)

Decision codes:
- `KEEP`: line set is necessary and mission-aligned.
- `HARDEN`: keep behavior, but patch brittleness before merge-to-main.
- `MINIFY`: behavior is valid but can be expressed with fewer lines.
- `DOC-KEEP`: docs/status evidence needed for auditability.

| File | + | - | Class | Decision | Notes |
|---|---:|---:|---|---|---|
| `cortex/adapters.py` | 33 | 3 | runtime | KEEP + HARDEN | Strong contract normalization; keep alias expansion. Harden malformed tool_name path (see runtime findings). |
| `cortex/core.py` | 68 | 4 | runtime | KEEP + HARDEN | Retry/blocklist integration is mission-critical. Harden input coercion and ensure retry budget cleanup retained. |
| `cortex/genome.py` | 25 | 0 | runtime | KEEP | Retry + blocklist config schema is minimal and required. |
| `cortex/retry.py` | 138 | 0 | runtime | KEEP + MINIFY | Core logic needed; can trim non-essential fields/duplication without behavior loss. |
| `cortex/blocklist.py` | 90 | 0 | runtime | KEEP + HARDEN | Deterministic deny gate is correct; harden against non-string tool names. |
| `cortex/repomap.py` | 38 | 0 | runtime | KEEP + HARDEN | Language expansion is high-value. Keep parity behavior; avoid fallback regressions. |
| `tests/conftest.py` | 10 | 0 | tests | KEEP | Shared config coverage for retry/blocklist; small and necessary. |
| `tests/test_adapters.py` | 167 | 0 | tests | KEEP | Good contract coverage for normalization aliases and malformed payloads. |
| `tests/test_retry.py` | 290 | 0 | tests | KEEP + MINIFY | Coverage valuable; can parameterize/reduce repetition. |
| `tests/test_blocklist.py` | 345 | 0 | tests | KEEP + MINIFY | Behavior coverage strong; file can be reduced with table-driven tests. |
| `tests/test_repomap.py` | 424 | 0 | tests | KEEP + MINIFY | Coverage breadth is useful; major candidate for parametrized compression. |
| `tests/test_store.py` | 128 | 1 | tests | KEEP | AW-5 stress/replay tests are directly tied to defer decision correctness. |
| `docs/evidence/aider-workflow/aw1-adapter-contract.md` | 79 | 0 | docs | DOC-KEEP | Required packet. |
| `docs/evidence/aider-workflow/aw2-retry-loop.md` | 106 | 0 | docs | DOC-KEEP | Required packet. |
| `docs/evidence/aider-workflow/aw3-tool-blocklist.md` | 119 | 0 | docs | DOC-KEEP | Required packet. |
| `docs/evidence/aider-workflow/aw4-language-pack.md` | 121 | 0 | docs | DOC-KEEP | Required packet. |
| `docs/evidence/aider-workflow/aw5-state-engine-decision.md` | 131 | 0 | docs | DOC-KEEP | Required packet; core decision evidence. |
| `docs/evidence/aider-workflow/aider-workflow-parity-exit-report.md` | 96 | 0 | docs | DOC-KEEP + HARDEN | Required exit packet; scrub local absolute paths. |
| `README.md` | 4 | 2 | status | DOC-KEEP | Required status synchronization. |
| `docs/SHARE_STATUS.md` | 12 | 4 | status | DOC-KEEP | Required status synchronization. |
| `todos.md` | 41 | 41 | status | DOC-KEEP | Authority file; atomic status updates required. |

## 3) Runtime File Audit (Detailed)

### `cortex/adapters.py` (+33/-3)

Added LOC accounting:
- `+6`: safer event normalization path (`_normalize_event_name_safe`).
- `+7`: malformed payload + `session_id` deterministic default handling.
- `+20`: expanded Aider event alias families.

Mission fit:
- Directly supports provider-agnostic event contract.
- Reduces undefined behavior on malformed payloads.

Brittleness / mistakes:
- In post-AW minification commit (`3630006`, outside AW1–6), non-string `tool_name` is not fully normalized upstream for blocklist path.

Action:
- Keep AW1–6 logic. Add explicit regression test for non-string `tool_name` at adapter+kernel boundary.

### `cortex/core.py` (+68/-4)

Added LOC accounting:
- `+4`: imports + retry budget state field.
- `+27`: pre-tool deterministic blocklist gate and deny warning path.
- `+29`: post-tool retry verdict envelope/hard-stop behavior.
- `+8`: `_get_retry_budget` helper.

Mission fit:
- Core quality/judgment enforcement happens here; added lines are on-mission.

Brittleness / mistakes:
- AW1–6 version normalizes `tool_name` safely via `str(...)`.
- Post-AW commit changed this and introduced crash for non-string tool values.
- Retry budgets should be cleaned at stop to avoid unbounded in-process growth.

Action:
- Preserve safe string coercion behavior.
- Ensure `self._retry_budgets.pop(session_id, None)` remains in `on_stop`.

### `cortex/genome.py` (+25/0)

Added LOC accounting:
- `+10`: `RetryConfig` + `BlocklistConfig` dataclasses.
- `+4`: `CortexGenome` fields + loader wiring.
- `+11`: `_load_retry` + `_load_blocklist`.

Mission fit:
- Explicit config-driven behavior for enforcement policy is correct.

Brittleness:
- Low. Configuration parsing follows existing idioms.

Action:
- Keep as-is.

### `cortex/retry.py` (+138/0)

Added LOC accounting:
- `+18`: constants for retryable statuses and non-retryable reason set.
- `+20`: `FailureVerdict` + classifier.
- `+41`: `RetryBudget` object and budget mechanics.
- `+31`: `RetryVerdict` and evaluator path.
- `+28`: module docs/comments.

Mission fit:
- Encapsulates retry policy cleanly away from kernel.

Minification opportunities:
- Remove non-essential per-tool attempt tracking unless used by policy/reporting.
- Collapse some doc/comment verbosity while preserving behavior clarity.

Action:
- Keep module; trim optional tracking and dead surface.

### `cortex/blocklist.py` (+90/0)

Added LOC accounting:
- `+27`: explicit default blocked tool families.
- `+18`: `BlockVerdict` + function signature.
- `+29`: deterministic evaluation flow.
- `+16`: module docs and comments.

Mission fit:
- Explicit denylist for hanging/interactive tools is a direct safety gain.

Brittleness:
- `tool_name` typing assumption can crash when kernel passes non-string values.

Action:
- Harden function to coerce non-strings safely (`str(...)` guard path) or enforce earlier coercion in kernel.

### `cortex/repomap.py` (+38/0)

Added LOC accounting:
- `+16`: tree-sitter suffix-to-language expansion.
- `+12`: additional symbol patterns.
- `+10`: additional import patterns.

Mission fit:
- Necessary for AW-4 language-pack parity.

Brittleness:
- Fallback import regexes need explicit tests for multiline/block variants.
- Post-AW minification changed one Go import regex; ensure no silent fallback quality loss.

Action:
- Keep expansion; add regression test coverage for Go import block fallback behavior.

## 4) Test File Audit (Detailed)

### `tests/conftest.py` (+10/0)
- Keep. Small fixture extension for `[retry]` and `[blocklist]` sections.

### `tests/test_adapters.py` (+167/0)
- Keep. High-value contract tests (alias families, malformed payloads, deterministic defaults).
- Minor minify possible by grouping equivalent alias assertions.

### `tests/test_retry.py` (+290/0)
- Keep behavior coverage.
- Minify by table-driven patterns for repeated kernel integration cases.
- Ensure retained coverage for hard-stop reasons + budget exhaustion semantics.

### `tests/test_blocklist.py` (+345/0)
- Keep coverage but minify structure.
- Most repeated session setup/assertions are good candidates for parametrization helper.
- Avoid losing tests that verify allow-overrides-deny precedence.

### `tests/test_repomap.py` (+424/0)
- Keep breadth; this file carried most AW-4 confidence.
- Minify with parametrized stress fixtures (already demonstrated in later self-audit commit).
- Preserve targeted tests for known regex-vs-tree-sitter gap behaviors.

### `tests/test_store.py` (+128/-1)
- Keep as-is. AW-5 decision gate depends on these stress/replay tests.
- Note run-to-run latency variance; assertions should stay threshold/range-based, not exact-value-based.

## 5) Docs/Status File Audit

Principle: These lines are not runtime bloat. They are evidence and release-truth controls.

### Evidence packets (AW1–AW5 + exit report)
- Keep all packet files.
- Hardening required: ensure no absolute local paths or personal identifiers.
- Keep checksum/provenance blocks so claims remain reproducible.

### `README.md`, `docs/SHARE_STATUS.md`, `todos.md`
- Keep synchronized status edits.
- Continue atomic updates only in final gate step.

## 6) Concrete Mistakes Found

1. Post-AW regression (outside AW1–6) allows non-string `tool_name` to crash blocklist path.
2. Exit report path hygiene needed normalization (fixed).
3. Evidence collection process originally under-counted new files when using unstaged `git diff --numstat`; corrected runbook now uses `--cached` after `git add -A`.

## 7) Merge-to-Main Gate (What must be true)

Before parity merge to `main`, require:
- [ ] Fix non-string `tool_name` crash path and add regression test.
- [ ] Confirm retry budget cleanup on stop persists.
- [ ] Confirm repomap fallback import tests still cover multiline/block cases.
- [ ] Full suite green (`pytest -q`, `ruff check cortex tests`).
- [ ] Evidence packets include provenance/checksum references for AW1–AW6.
- [ ] Status docs remain synchronized and path-hygiene clean.

## 8) Verdict

AW1–AW6 work is structurally strong and mission-aligned.
- Runtime additions are focused on enforcement contracts.
- Test additions are heavy but mostly justified by deterministic behavior guarantees.
- A small number of hardening fixes are required before merge-to-main to avoid brittle edge-case failures.

## 9) Hardening Pass Applied (Post-Audit)

Applied after initial ledger review:
- Non-string `tool_name` crash path fixed in kernel/blocklist path.
- Retry API surface minified (removed unused `tool_name` parameter from retry budget/evaluator).
- Go import-block fallback extraction added and minified to simple stateful parser.

Post-audit patch net delta (working tree vs pre-pass):
- Runtime: `+28 / -24` (net `+4`)
- Tests: `+49 / -7` (net `+42`)

Verification after hardening pass:
- `pytest -q`: pass
- `ruff check cortex tests`: pass
