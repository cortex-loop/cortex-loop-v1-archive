# Step 1 Packet — project_a_frontend

Use `../TEMPLATE.md` as the completion contract.

## Status

- Completeness: `PASS`
- Ready to link in parity exit report: `yes`

## Packet Metadata

- Project label: `project_a`
- Repo class: `frontend-heavy`
- Upstream URL: `https://github.com/withastro/starlight`
- Frozen commit SHA: `a73f104bd73d9101181af3347163b5935329e1ae`
- Cortex commit: `ff9fd48`
- Evaluator date (UTC): `2026-02-28`
- Raw-run provenance (local-only): `bundle_id=parity_raw_20260228_project_a_frontend.raw.tgz`, `sha256=9b09bd7b91f0c963fb9c7d9b311629eb927089873b16c816663dcf729486d196`

## Environment Fingerprint

- OS: `Darwin 25.3.0 (arm64)`
- Python: `Python 3.13.6`
- Cortex version/commit: `ff9fd48`
- Parser deps:
  - `tree_sitter`: `true`
  - `tree_sitter_language_pack`: `true`
- Ranking dep:
  - `networkx`: `true`

## Representative Task (Required)

- Task statement: `Improve Starlight UI navigation and user-component behavior in integration/runtime paths.`
- Expected path prefixes (predeclared before scoring):
  - `packages/starlight/components/`
  - `packages/starlight/user-components/`
  - `packages/starlight/utils/`
  - `packages/starlight/integrations/`


Scoring rule (objective):
- Let `Top10` be the top-10 ranked paths from the parity run extract in this packet.
- Let `Expected` be the declared path-prefix set.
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

- Baseline durations (ms): `[634, 482, 487]`
- Baseline median/worst: `487 / 634`
- Parity durations (ms): `[483, 488, 486]`
- Parity median/worst: `486 / 488`

## Parser Integrity Checks

From the parity run extract in this packet:

- `provenance.parser_backend = "tree_sitter"`
- `provenance.parser_deps_missing = []`
- `provenance.parser_stats.tree_sitter_files_attempted = 333`
- `provenance.parser_stats.tree_sitter_files_parsed = 330`
- `provenance.parser_stats.tree_sitter_files_fallback = 3`

Required pass conditions:
- Parser backend is `tree_sitter`: `PASS`
- Parsed files count is `> 0`: `PASS`
- Dependency missing list is empty: `PASS`

## Baseline vs Parity Comparison

- Baseline method/backend: `ast_pagerank` / `tree_sitter`
- Parity method/backend: `ast_pagerank` / `tree_sitter`
- Top-10 baseline: ['packages/starlight/user-components/rehype-file-tree.ts', 'packages/starlight/components/Search.astro', 'packages/starlight/components/ThemeSelect.astro', 'packages/starlight/user-components/file-tree-icons.ts', 'packages/starlight/utils/navigation.ts', 'packages/starlight/user-components/Tabs.astro', 'packages/starlight/utils/routing/index.ts', 'packages/starlight/utils/plugins.ts', 'packages/starlight/utils/i18n.ts', 'packages/starlight/integrations/asides.ts']
- Top-10 parity: ['packages/starlight/user-components/rehype-file-tree.ts', 'packages/starlight/components/Search.astro', 'packages/starlight/components/ThemeSelect.astro', 'packages/starlight/user-components/file-tree-icons.ts', 'packages/starlight/utils/navigation.ts', 'packages/starlight/user-components/Tabs.astro', 'packages/starlight/utils/routing/index.ts', 'packages/starlight/utils/plugins.ts', 'packages/starlight/utils/i18n.ts', 'packages/starlight/integrations/asides.ts']
- Lockfile/vendor/build noise in top-10: `no`
- Notes: `Top-10 remained in task-relevant modules under expected prefixes.`

## Regex Miss vs Tree-Sitter Parse Success (Real Repo Snippet)

- File path: `packages/starlight/index.ts`
- Snippet type: `multiline import`
- Snippet:

```text
import {
	starlightRehypePlugins,
	starlightRemarkPlugins,
	type RemarkRehypePluginOptions,
} from './integrations/remark-rehype';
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
