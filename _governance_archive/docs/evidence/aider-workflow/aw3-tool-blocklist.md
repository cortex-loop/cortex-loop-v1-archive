# Evidence Packet: AW-3 — Tool Blocklist

## Task scope

- AW step: `AW-3`
- Objective: Add deterministic denylist behavior for interactive/hanging tools with explicit config controls and regression tests.

## Files changed

| File | +lines | -lines | Purpose |
|------|--------|--------|---------|
| `cortex/blocklist.py` | 90 | 0 | New deterministic blocklist evaluator with explicit default denylist and fail-closed option. |
| `cortex/core.py` | 25 | 2 | Apply blocklist gate in `on_pre_tool_use`; set `proceed=false` with warning when denied. |
| `cortex/genome.py` | 16 | 0 | Add `BlocklistConfig` schema + loader from `cortex.toml`. |
| `tests/conftest.py` | 6 | 0 | Add `[blocklist]` defaults to shared test genome fixture. |
| `tests/test_blocklist.py` | 345 | 0 | Unit + integration tests for deny/allow/fail-closed semantics and kernel behavior. |

## `git diff --numstat`

```
90	0	cortex/blocklist.py
25	2	cortex/core.py
16	0	cortex/genome.py
6	0	tests/conftest.py
345	0	tests/test_blocklist.py
```

## Focused tests run

```
$ .venv/bin/pytest -q tests/test_blocklist.py
.........................................................                [100%]
57 passed in 0.68s
```

## Full regression run

### pytest -q

```
$ .venv/bin/pytest -q
........................................................................ [ 23%]
........................................................................ [ 47%]
........................................................................ [ 71%]
........................................................................ [ 95%]
...............                                                          [100%]
303 passed in 3.63s
```

### ruff check cortex tests

```
$ .venv/bin/ruff check cortex tests
All checks passed!
```

## Behavior outcome

`on_pre_tool_use` now enforces a deterministic blocklist gate:
- If tool is explicitly allowed, it proceeds.
- Else if tool is in denylist, it is blocked (`proceed=false`).
- Else if `fail_closed=true`, unknown tools are blocked.
- Else unknown tools proceed.

Defaults include explicit interactive/hanging tools only (e.g. `vim`, `nano`, `ipython`, `pdb`, `ssh`, `docker_exec_interactive`). No pattern matching or wildcard aliases are used.

## Blocked tools matrix

| Tool class | Example entries | Default decision |
|------------|-----------------|------------------|
| Interactive editors | `vim`, `nvim`, `nano`, `emacs` | Block |
| REPL shells | `python_repl`, `ipython`, `node_repl`, `irb` | Block |
| Debuggers | `gdb`, `lldb`, `pdb` | Block |
| Pagers | `less`, `more`, `man` | Block |
| Hanging subprocess tools | `ssh`, `docker_exec_interactive`, `kubectl_exec` | Block |
| Non-listed tools | `Edit`, `Write`, `Read`, `Bash` | Allow unless `fail_closed=true` |

## Runtime LOC justification

- `cortex/blocklist.py` centralizes policy and normalization so `core.py` stays thin.
- `cortex/core.py` change is one narrow pre-tool gate with no cross-hook side effects.
- `cortex/genome.py` change is minimal config plumbing.

This is the smallest surface that satisfies AW-3 requirements while keeping deterministic behavior explicit.

## Status drift check

- `todos.md`: unchanged
- `docs/SHARE_STATUS.md`: unchanged
- `README.md`: unchanged

## Residual risks

- Provider tool-name vocabularies may include aliases not in the default list; custom `blocked_tools`/`allowed_tools` is the mitigation path.
- `fail_closed=true` can block newly introduced safe tools unless explicitly added to allowlist.

## Sprint 4 audit

> "make sure that sprint four was implemented in full. does it take into account the bigger picture and what needs to be done? will it result in the most minified and optimal code big picture? is it and least brittle as possible?"

Yes for AW-3 scope. The implementation uses one isolated evaluator and one hook integration point, with explicit configuration and deterministic precedence. It is small enough to audit, avoids hidden alias behavior, and is covered by focused and integration tests.

## Provenance

Raw artifacts path: `.cortex/integration-runs/aw3-tool-blocklist/`

Checksum reference:

```
d221fe76f730ff2a2d5a0996e058a9f228c3b79d884fcbfe55581f30104292d7  changed-files.txt
5a79a0624ebd1752481fe1290991e1084f153be8b8b2d45d73b812f94831a050  diff-numstat.txt
233af5c3efe22387dc05eaf5d585c424d917138fc3f2ce04b70a7bab29f93bb0  pytest-focused.txt
bec41fd74976224745c1776a2815ba1092166ae8f9c793880c437612f23e44e2  pytest.txt
82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18  ruff.txt
```

## Decision

`pass`
