# Step 2 Packet — project_e

Use `../PLAN.md` and Step 1 template contract for completion criteria.

## Status

- Completeness: `PASS`
- Ready to link in parity exit report: `yes`

## Packet Metadata

- Project label: `project_e`
- Repo class: `backend-heavy`
- Upstream URL: `https://github.com/fastapi/fastapi`
- Frozen commit SHA: `48d58ae3b6ef4ded5a4794618c00345667256d98`
- Cortex commit: `4dbc85f`
- Evaluator date (UTC): `2026-02-28`
- Raw-run provenance (local-only): `bundle_id=parity_raw_20260228_project_e.raw.tgz`, `sha256=ddf666fb2fddc033c78243053f7e77c0ce9aec6ce4c54060c9f990a5e759d1c8`

## Environment Fingerprint

- OS: `Darwin 25.3.0 (arm64)`
- Python: `Python 3.13.6`
- Cortex version/commit: `4dbc85f`
- Parser deps:
  - `tree_sitter`: `true`
  - `tree_sitter_language_pack`: `true`
- Ranking dep:
  - `networkx`: `true`

## Representative Task

- Task statement: `Refine FastAPI request routing/dependency behavior in core runtime modules.`
- Expected path prefixes (predeclared before scoring):
  - `fastapi/routing.py`
  - `fastapi/dependencies/`
  - `fastapi/security/`
  - `fastapi/applications.py`
  - `fastapi/param_functions.py`
  - `fastapi/params.py`
  - `fastapi/exceptions.py`
  - `fastapi/openapi/`


Scoring rule (objective):
- A path is relevant iff it starts with one of the expected prefixes.
- Score = `|Top10 ∩ Expected| / 10`.
- Pass threshold for this repo: `>= 0.80`.

## Commands Run

```bash
# Baseline (operational)
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --scope fastapi --scope docs --scope tests > /tmp/baseline-runN.json

# Parity profile
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --parity-profile --scope fastapi --scope docs --scope tests > /tmp/parity-runN.json
```

## Timing Summary (3 runs per mode)

- Baseline durations (ms): `[1546, 1470, 1569]`
- Baseline median/worst: `1546 / 1569`
- Parity durations (ms): `[1367, 1368, 1373]`
- Parity median/worst: `1368 / 1373`

## Parser Integrity Checks

From the parity run extract in this packet:

- `provenance.parser_backend = "tree_sitter"`
- `provenance.parser_deps_missing = []`
- `provenance.parser_stats.tree_sitter_files_attempted = 534`
- `provenance.parser_stats.tree_sitter_files_parsed = 534`
- `provenance.parser_stats.tree_sitter_files_fallback = 0`

Pass conditions:
- Parser backend is `tree_sitter`: `PASS`
- Parsed files count is `> 0`: `PASS`
- Dependency missing list is empty: `PASS`

## Baseline vs Parity Comparison

- Baseline method/backend: `ast_pagerank` / `tree_sitter`
- Parity method/backend: `ast_pagerank` / `tree_sitter`
- Top-10 baseline: ['fastapi/security/api_key.py', 'fastapi/exceptions.py', 'fastapi/_compat/v2.py', 'fastapi/routing.py', 'fastapi/param_functions.py', 'fastapi/applications.py', 'fastapi/openapi/models.py', 'fastapi/params.py', 'fastapi/security/http.py', 'fastapi/dependencies/utils.py']
- Top-10 parity: ['fastapi/security/api_key.py', 'fastapi/exceptions.py', 'fastapi/_compat/v2.py', 'fastapi/routing.py', 'fastapi/param_functions.py', 'fastapi/applications.py', 'fastapi/openapi/models.py', 'fastapi/params.py', 'fastapi/security/http.py', 'fastapi/dependencies/utils.py']
- Lockfile/vendor/build noise in top-10: `no`
- Notes: `9/10 entries map to task-scoped runtime prefixes; one _compat helper sits outside the declared scope.`

## Regex Miss vs Tree-Sitter Parse Success (Real Repo Snippet)

- File path: `fastapi/routing.py`
- Snippet type: `python multiline from-import`
- Snippet:

```text
from collections.abc import (
    AsyncIterator,
    Awaitable,
    Callable,
    Collection,
    Coroutine,
    Generator,
    Iterator,
    Mapping,
    Sequence,
)
```

- Regex extraction result (`_extract_import_targets`): `[]`
- Tree-sitter parse result (`_tree_sitter_parse_ok`): `attempted=True, parsed=True`
- Interpretation: `Regex fallback missed this snippet while tree-sitter parse succeeded.`

## Relevance Score

- Relevant count in top-10: `9`
- Score: `0.90`
- Gate result for this repo: `PASS`

## Artifacts Policy

- In git: packet markdown with normalized extracts.
- Out of git: raw run JSON artifacts are retained locally or in release bundles.

## Final Packet Status

- Completeness: `PASS`
- Ready to link in `docs/evidence/parity/parity-exit-report.md`: `yes`
