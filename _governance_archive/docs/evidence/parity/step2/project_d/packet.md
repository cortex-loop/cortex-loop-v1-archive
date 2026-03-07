# Step 2 Packet — project_d

Use `../PLAN.md` and Step 1 template contract for completion criteria.

## Status

- Completeness: `PASS`
- Ready to link in parity exit report: `yes`

## Packet Metadata

- Project label: `project_d`
- Repo class: `frontend-heavy`
- Upstream URL: `https://github.com/vitejs/vite`
- Frozen commit SHA: `9ed2b43d16a7b36a849a87e6a7ee2facc243f70f`
- Cortex commit: `4dbc85f`
- Evaluator date (UTC): `2026-02-28`
- Raw-run provenance (local-only): `bundle_id=parity_raw_20260228_project_d.raw.tgz`, `sha256=37bb0ab08a3456b08fd954aded949c19f8b31fac58dbccc7fdc8078a46801266`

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

- Task statement: `Improve Vite core server/build pipeline behavior and plugin integration paths.`
- Expected path prefixes (predeclared before scoring):
  - `packages/vite/src/node/`
  - `packages/vite/src/shared/`
  - `packages/plugin-legacy/src/`
  - `packages/create-vite/src/`


Scoring rule (objective):
- A path is relevant iff it starts with one of the expected prefixes.
- Score = `|Top10 ∩ Expected| / 10`.
- Pass threshold for this repo: `>= 0.80`.

## Commands Run

```bash
# Baseline (operational)
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --scope packages --scope docs > /tmp/baseline-runN.json

# Parity profile
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --parity-profile --scope packages --scope docs > /tmp/parity-runN.json
```

## Timing Summary (3 runs per mode)

- Baseline durations (ms): `[806, 578, 565]`
- Baseline median/worst: `578 / 806`
- Parity durations (ms): `[550, 551, 553]`
- Parity median/worst: `551 / 553`

## Parser Integrity Checks

From the parity run extract in this packet:

- `provenance.parser_backend = "tree_sitter"`
- `provenance.parser_deps_missing = []`
- `provenance.parser_stats.tree_sitter_files_attempted = 412`
- `provenance.parser_stats.tree_sitter_files_parsed = 412`
- `provenance.parser_stats.tree_sitter_files_fallback = 0`

Pass conditions:
- Parser backend is `tree_sitter`: `PASS`
- Parsed files count is `> 0`: `PASS`
- Dependency missing list is empty: `PASS`

## Baseline vs Parity Comparison

- Baseline method/backend: `ast_pagerank` / `tree_sitter`
- Parity method/backend: `ast_pagerank` / `tree_sitter`
- Top-10 baseline: ['packages/vite/src/node/server/index.ts', 'packages/vite/src/node/utils.ts', 'packages/vite/src/node/index.ts', 'packages/vite/src/node/config.ts', 'packages/vite/src/shared/utils.ts', 'packages/vite/src/node/optimizer/index.ts', 'packages/vite/src/node/server/environment.ts', 'packages/plugin-legacy/src/index.ts', 'packages/create-vite/src/index.ts', 'packages/vite/src/node/build.ts']
- Top-10 parity: ['packages/vite/src/node/server/index.ts', 'packages/vite/src/node/utils.ts', 'packages/vite/src/node/index.ts', 'packages/vite/src/node/config.ts', 'packages/vite/src/shared/utils.ts', 'packages/vite/src/node/optimizer/index.ts', 'packages/vite/src/node/server/environment.ts', 'packages/plugin-legacy/src/index.ts', 'packages/create-vite/src/index.ts', 'packages/vite/src/node/build.ts']
- Lockfile/vendor/build noise in top-10: `no`
- Notes: `Top-10 remained in task-relevant modules under expected prefixes.`

## Regex Miss vs Tree-Sitter Parse Success (Real Repo Snippet)

- File path: `packages/vite/src/node/build.ts`
- Snippet type: `multiline import`
- Snippet:

```text
import {
  DEFAULT_ASSETS_INLINE_LIMIT,
  ESBUILD_BASELINE_WIDELY_AVAILABLE_TARGET,
  ROLLUP_HOOKS,
  VERSION,
} from './constants'
```

- Regex extraction result (`_extract_import_targets`): `[]`
- Tree-sitter parse result (`_tree_sitter_parse_ok`): `attempted=True, parsed=True`
- Interpretation: `Regex fallback missed this snippet while tree-sitter parse succeeded.`

## Relevance Score

- Relevant count in top-10: `10`
- Score: `1.00`
- Gate result for this repo: `PASS`

## Artifacts Policy

- In git: packet markdown with normalized extracts.
- Out of git: raw run JSON artifacts are retained locally or in release bundles.

## Final Packet Status

- Completeness: `PASS`
- Ready to link in `docs/evidence/parity/parity-exit-report.md`: `yes`
