# SC4 Runtime Audit (Files 1–9)

## Scope

- `cortex/adapters.py`
- `cortex/cli.py`
- `cortex/core.py`
- `cortex/foundation.py`
- `cortex/genome.py`
- `cortex/invariants.py`
- `cortex/repomap.py`
- `cortex/stop_contract.py`
- `cortex/store.py`

## File-by-file assessment

### 1) `cortex/adapters.py`
- Quality: Alias surface is intentionally narrowed and deterministic; payload normalization keeps unknown fields intact.
- Minification: No safe cut candidate beyond cosmetic rewrites; file is already compact (77 LOC).
- Bug risk: Low. Session IDs are no longer defaulted to `"unknown"`, which removes cross-session collision risk.
- Required tests: Existing adapter alias + payload normalization tests cover current behavior.

### 2) `cortex/cli.py`
- Quality: Starter config and `check` enforcement now align with secure defaults (`trust_profile=untrusted`, container invariants).
- Minification candidate: No further safe cut in this delta; trust-profile validation is fail-closed and explicit.
- Bug risk: Low. Invalid raw trust-profile tokens now fail check and are treated as untrusted in host-execution path.
- Required tests: Trust profile + execution mode matrix tests are present, including invalid token coverage.

### 3) `cortex/core.py`
- Quality: Stop contract source propagation, strict fallback rejection, and atomic retry integration are coherent.
- Minification candidate: Replace one-line `_session_id` expression with a small helper for clarity (no material LOC gain; readability-only).
- Bug risk: Low after `_response_path` switched to `Path.is_relative_to()` gating.
  - Follow-up fix applied: external config/db paths now return absolute strings instead of raising.
- Required tests:
  - Regression test added for external config path with shared-prefix sibling.
  - Response path now returns absolute string when outside root.

### 4) `cortex/foundation.py`
- Quality: Missing-git and timeout degradation now stays advisory and non-throwing.
- Minification candidate: No further safe cut in this delta; timeout normalization is centralized via helper.
- Bug risk: Low. Return contracts are consistent.
- Required tests: Missing git, timeout, and subprocess failure are covered.

### 5) `cortex/genome.py`
- Quality: New schema fields load with validation and sane defaults.
- Minification candidate: Reformat one-line dataclass/function blocks for maintainability (not size-oriented).
- Bug risk: Low. Invalid values cleanly fall back to defaults.
- Required tests: Added coverage for `trust_profile`, `git_timeout_ms`, `extended_language_profile`, `minimal_response`.

### 6) `cortex/invariants.py`
- Quality: `untrusted + host` hard block is deterministic and strict-mode revert-aware.
- Minification candidate: Policy-error result construction could be a tiny private helper if this branch grows.
- Bug risk: Low. Behavior is explicit and tested.
- Required tests: Untrusted-host block test present.

### 7) `cortex/repomap.py`
- Quality: Core vs extended language profile split is functionally clear and backward-compatible.
- Minification candidate: No further safe cut in this delta; language-profile threading is request-scoped and minimal.
- Bug risk: Low. Parser-language profile and parser-cache state are now passed through call stack as request-scoped data; no runtime global profile/cache mutation.
- Required tests:
  - Added concurrent dual-profile run test (core profile + extended profile in parallel) and deterministic attempted-count assertions.
  - Added concurrent parser-cache isolation test to prove per-run cache object separation.

### 8) `cortex/stop_contract.py`
- Quality: `stop_source` mapping and failed-approach normalization are coherent and explicit.
- Minification candidate: Flatten alias loops into a shared helper if more aliases are added.
- Bug risk: Low. Current behavior covered by stop-contract tests.
- Required tests: Existing tests cover native/payload/message source mapping.

### 9) `cortex/store.py`
- Quality: Atomic retry slot consumption and payload compaction are implemented correctly and test-backed.
- Minification candidate: None remaining in this delta after removing unused `count_events()`.
- Bug risk: Low for current scope; lock retry behavior is stress-tested.
- Required tests: Thread + multiprocess atomicity and payload compaction tests are present.

## Severity-ranked runtime findings

### P3
1. `genome.py` formatting remains highly compressed and harder to maintain.
   - File: `cortex/genome.py`

## Runtime audit result

- Runtime behavior is largely coherent and test-backed.
- No unresolved P2 runtime hardening item remains in this phase.
- No unresolved P1 runtime blocker remains in this phase.
