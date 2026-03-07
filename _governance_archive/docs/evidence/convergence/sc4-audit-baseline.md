# SC4 Audit Baseline

Date (UTC): 2026-03-01T11:37:21Z  
Commit: `10e28d5`  
Scope lock: 32 modified tracked files

## Commands

### 1) `git diff --name-only`
```text
cortex/adapters.py
cortex/cli.py
cortex/core.py
cortex/foundation.py
cortex/genome.py
cortex/invariants.py
cortex/repomap.py
cortex/stop_contract.py
cortex/store.py
docs/RELEASE_CHECKLIST.md
docs/SECURE_DEFAULTS.md
docs/evidence/aider-workflow/aider-workflow-parity-exit-report.md
docs/evidence/aider-workflow/aw1-6-file-audit-loc-ledger.md
docs/evidence/aider-workflow/aw2-retry-loop.md
docs/evidence/aider-workflow/aw3-tool-blocklist.md
docs/evidence/aider-workflow/aw4-language-pack.md
docs/evidence/aider-workflow/aw5-state-engine-decision.md
docs/evidence/aider-workflow/import-manifest-main.md
examples/cortex.toml
tests/test_adapters.py
tests/test_cli.py
tests/test_core.py
tests/test_foundation.py
tests/test_genome.py
tests/test_graveyard.py
tests/test_hooks.py
tests/test_integration.py
tests/test_invariants.py
tests/test_stop_contract.py
tests/test_store.py
todos.md
tools/repo_hygiene_check.py
```

### 2) `git diff --numstat`
```text
9	17	cortex/adapters.py
18	3	cortex/cli.py
92	137	cortex/core.py
46	24	cortex/foundation.py
41	3	cortex/genome.py
28	0	cortex/invariants.py
62	22	cortex/repomap.py
8	1	cortex/stop_contract.py
86	1	cortex/store.py
1	0	docs/RELEASE_CHECKLIST.md
3	0	docs/SECURE_DEFAULTS.md
4	4	docs/evidence/aider-workflow/aider-workflow-parity-exit-report.md
1	1	docs/evidence/aider-workflow/aw1-6-file-audit-loc-ledger.md
1	1	docs/evidence/aider-workflow/aw2-retry-loop.md
1	1	docs/evidence/aider-workflow/aw3-tool-blocklist.md
1	1	docs/evidence/aider-workflow/aw4-language-pack.md
1	1	docs/evidence/aider-workflow/aw5-state-engine-decision.md
4	5	docs/evidence/aider-workflow/import-manifest-main.md
9	3	examples/cortex.toml
27	31	tests/test_adapters.py
32	12	tests/test_cli.py
101	0	tests/test_core.py
31	1	tests/test_foundation.py
36	0	tests/test_genome.py
44	0	tests/test_graveyard.py
21	0	tests/test_hooks.py
2	0	tests/test_integration.py
28	0	tests/test_invariants.py
6	0	tests/test_stop_contract.py
62	1	tests/test_store.py
297	34	todos.md
0	1	tools/repo_hygiene_check.py
```

Derived totals:
- Runtime (`cortex/`): `+390 / -208` (net `+182`)
- Tests (`tests/`): `+390 / -45` (net `+345`)
- Docs/examples/todos/tools: `+323 / -52` (net `+271`)
- Full diff total: `+1103 / -305` (net `+798`)

### 3) `wc -l cortex/core.py`
```text
580 cortex/core.py
```

### 4) `python3 tools/todos_contract_check.py --root .`
```text
todos contract check passed
```

### 5) `python3 tools/truth_check.py --root .`
```text
truth check passed
```

### 6) `.venv/bin/pytest -q`
```text
326 passed in 4.74s
```

### 7) `.venv/bin/ruff check cortex tests tools`
```text
All checks passed!
```

## Baseline Conclusion

- Scope lock is intact and matches the requested 32-file list.
- `core.py` meets the explicit size gate at `580` LOC.
- Mechanical gates are green at baseline (`todos`, `truth`, `pytest`, `ruff`).
