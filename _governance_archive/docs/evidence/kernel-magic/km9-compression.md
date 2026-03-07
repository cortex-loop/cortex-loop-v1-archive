# KM-9 Kernel Compression

Date: 2026-03-02  
Status: COMPLETE

## Completion scope

- `cortex/core.py` constrained to line budget target (`<= 580 LOC`) with guard test.
- Adapter alias surface narrowed to explicit parity-required event names.
- Long-tail repo-map suffix coverage moved behind opt-in profile defaults.
- Parser-language and parser-cache mutable global state removed from repo-map runtime path.

## Final line ledger

Baseline reference: `SC-0` frozen baseline from commit `10e28d5`.

### Core LOC

Formula:
- `core_reduction = core_loc_baseline - core_loc_now`
- `core_reduction_pct = core_reduction / core_loc_baseline`

Values:
- `core_loc_baseline = 670`
- `core_loc_now = 580`
- `core_reduction = 90`
- `core_reduction_pct = 13.43%`

### Alias-count reduction

Formula:
- `alias_reduction = len(AiderAdapter.EVENT_ALIASES_baseline) - len(AiderAdapter.EVENT_ALIASES_now)`
- `alias_reduction_pct = alias_reduction / len(AiderAdapter.EVENT_ALIASES_baseline)`

Values (baseline `10e28d5`):
- `len(AiderAdapter.EVENT_ALIASES_baseline) = 23`
- `len(AiderAdapter.EVENT_ALIASES_now) = 8`
- `alias_reduction = 15`
- `alias_reduction_pct = 65.22%`

Target check (`>= 30%`): PASS

### Default-language-count reduction

Formula:
- `default_language_total = default_rank_suffix_count + default_parser_suffix_count`
- `default_language_reduction = total_baseline - total_now`
- `default_language_reduction_pct = default_language_reduction / total_baseline`

Values (baseline `10e28d5`):
- `default_rank_suffix_count_baseline = 39` (`_CODE_LIKE_SUFFIXES`)
- `default_rank_suffix_count_now = 16` (`_CORE_CODE_LIKE_SUFFIXES`)
- `default_parser_suffix_count_baseline = 24` (`_TREE_SITTER_LANG_BY_SUFFIX`)
- `default_parser_suffix_count_now = 8` (`_CORE_TREE_SITTER_LANG_BY_SUFFIX`)
- `total_baseline = 63`
- `total_now = 24`
- `default_language_reduction = 39`
- `default_language_reduction_pct = 61.90%`

Target check (`>= 30%`): PASS

## Parity and operational fixture retention

- Repo-map focused suite PASS: `tests/test_repomap.py`.
- High-risk integration subset PASS: `tests/test_core.py tests/test_cli.py tests/test_store.py tests/test_integration.py`.
- Full suite PASS: `.venv/bin/pytest -q`.
- Lint/truth gates PASS: `ruff`, `todos_contract_check`, `truth_check`.

## Post-reset addendum (magic-kernel pass)

Scope:
- SessionStart repo-map execution removed from kernel path; policy metadata retained.
- Synthetic `RepoMap` event (`status=not_executed`) added for observability compatibility.
- Retry test-only APIs removed (`RetryBudget`, `evaluate_retry`).
- Repo-map CLI no-op flag removed (`--max-symbols`).

Measured deltas for touched runtime files:
- `cortex/core.py`: `580 -> 517`
- `cortex/retry.py`: `76 -> 41`
- `cortex/cli.py`: `960 -> 969`
- Runtime net delta: `-89 LOC`

Hard-floor check:
- Runtime net negative: PASS
- `core.py <= 540`: PASS (`517`)

## Profile-default minimization addendum (KM-0 closure)

Objective:
- Keep extended parser coverage as opt-in.
- Make default helper behavior core-only.
- Remove ambiguous default widening.

### Baseline lock (captured before this pass)

Commands:

```bash
git diff --numstat
wc -l cortex/repomap.py
python3 - <<'PY'
import ast, subprocess
from pathlib import Path
def counts(text):
    tree=ast.parse(text); out={}
    for n in tree.body:
        if isinstance(n, ast.Assign):
            for t in n.targets:
                if isinstance(t, ast.Name) and t.id in {'_CORE_TREE_SITTER_LANG_BY_SUFFIX','_EXTENDED_TREE_SITTER_LANG_BY_SUFFIX'}:
                    out[t.id]=len(ast.literal_eval(n.value))
    return out
head=counts(subprocess.check_output(['git','show','HEAD:cortex/repomap.py'],text=True))
now=counts(Path('cortex/repomap.py').read_text())
print(head, now)
PY
```

Observed:
- `repomap.py` line count: `1348` (HEAD baseline).
- parser map counts baseline: `core=8`, `extended=16`, effective default helper union `24`.
- behavior probe (monkeypatched deps/parser): core profile attempted `1`, extended profile attempted `2`.

### Changes

- Removed `_DEFAULT_TREE_SITTER_LANG_BY_SUFFIX` union default.
- Added `_resolve_tree_sitter_lang_map(...)` with core-only fallback.
- Updated parser helper call sites to use resolver.
- Kept `run_repomap()` explicit profile map threading unchanged.
- Tightened `_tree_sitter_parse_ok(...)` unsupported-suffix result to `(False, False)` for deterministic attempt semantics.
- Updated parser stress tests to pass explicit extended map only for extended suffix fixtures.

### Minification/result ledger

- Runtime (`cortex/repomap.py`) diff for this pass: `+12 / -13` (net `-1`).
- Current `repomap.py` line count: `1342` (after NQ-6 follow-up cuts).
- effective default helper map now: `8` (core-only).
- extended map remains: `16` (opt-in).

### Brittleness reduction

- No hidden extended-language parsing on default helper path.
- Mixed-profile concurrent runs continue to use request-scoped parser map/cache.
- Artifact and CLI contracts unchanged (`repomap_artifact_v1`, profile provenance fields preserved).

## Verification commands

```bash
wc -l cortex/core.py
.venv/bin/pytest -q tests/test_core_size_gate.py tests/test_core.py tests/test_adapters.py tests/test_repomap.py
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
```

## NQ-6 post-release compression closure

Scope:
- remove non-essential Aider-path runtime surface not needed by current parity claim;
- execute deferred split items as explicit no-safe-cut decisions;
- keep `core.py <= 540`.

Decisions and deltas:
- `cortex/core.py`: removed non-essential adapter alias fallback (`aider_adapter`) from `_resolve_adapter`.
- `cortex/repomap.py`: removed private `_pagerank_scores(...)` wrapper indirection.
- `DEF-CLI-SPLIT`: no-safe-cut in this cycle (split not justified by net runtime reduction or reliability gain).
- `DEF-REPOMAP-SPLIT`: no-safe-cut in this cycle (split risk > benefit; request-scoped deterministic parser architecture already in place).

Verification:
- `core.py`: `517` LOC (`<= 540` target PASS).
- full gates remain green (`pytest`, `ruff`, `todos_contract_check`, `truth_check`, `status_consistency_check`, `change_gate`).
- detailed packet: `docs/evidence/kernel-magic/nq6-kernel-compression-pass.md`.

## NQ-7 S-tier structural closure (runtime micro-compression + growth guards)

Scope:
- `repomap.py` failure-path deduplication with zero artifact/contract drift;
- `cli.py` command dispatch and check-warning path compression with stable CLI contracts;
- runtime hot-path size budget guard test added.

Line delta (NQ-7 baseline -> NQ-7 close):
- `cli.py`: `969 -> 975` (net `+6`)
- `repomap.py`: `1342 -> 1320` (net `-22`)

Formula:
- `runtime_net_nq7 = (cli_now - cli_baseline) + (repomap_now - repomap_baseline)`
- `runtime_net_nq7 = (975 - 969) + (1320 - 1342) = -16`

Result:
- `runtime_net_nq7 < 0` (PASS)
- `core.py` unchanged (`517` LOC)

Structural guard:
- `tests/test_runtime_size_budgets.py` enforces hard caps for `core.py`, `cli.py`, and `repomap.py`.
- Any future cap raise requires dedicated governance rationale + evidence update.

Disposition:
- `repomap.py`: measurable safe reduction completed.
- `cli.py`: explicit no-safe-cut for additional reductions in this pass due command contract density; growth is bounded by size guard test.

Canonical packet:
- `docs/evidence/kernel-magic/nq7-s-tier-closure.md`
