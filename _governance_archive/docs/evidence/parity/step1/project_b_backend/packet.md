# Step 1 Packet — project_b_backend

Use `../TEMPLATE.md` as the completion contract.

## Status

- Completeness: `PASS`
- Ready to link in parity exit report: `yes`

## Packet Metadata

- Project label: `project_b`
- Repo class: `backend-heavy`
- Upstream URL: `https://github.com/pallets/flask`
- Frozen commit SHA: `c34d6e81fd8e405e6d4178bf24b364918811ef17`
- Cortex commit: `ff9fd48`
- Evaluator date (UTC): `2026-02-28`
- Raw-run provenance (local-only): `bundle_id=parity_raw_20260228_project_b_backend.raw.tgz`, `sha256=a257412e700875df41b155c87b5938a8b67ea102c79957ac985348f0e2a7aef5`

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

- Task statement: `Adjust Flask app/context/session plumbing in core request lifecycle modules.`
- Expected path prefixes (predeclared before scoring):
  - `src/flask/`


Scoring rule (objective):
- Let `Top10` be the top-10 ranked paths from the parity run extract in this packet.
- Let `Expected` be the declared path-prefix set.
- A path is relevant iff it starts with one of the expected prefixes.
- Score = `|Top10 ∩ Expected| / 10`.
- Pass threshold for this repo: `>= 0.80`.

## Commands Run

```bash
# Baseline (operational)
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --scope src --scope tests > /tmp/baseline-runN.json

# Parity profile
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --parity-profile --scope src --scope tests > /tmp/parity-runN.json
```

## Timing Summary (3 runs per mode)

- Baseline durations (ms): `[219, 211, 207]`
- Baseline median/worst: `211 / 219`
- Parity durations (ms): `[212, 211, 209]`
- Parity median/worst: `211 / 212`

## Parser Integrity Checks

From the parity run extract in this packet:

- `provenance.parser_backend = "tree_sitter"`
- `provenance.parser_deps_missing = []`
- `provenance.parser_stats.tree_sitter_files_attempted = 62`
- `provenance.parser_stats.tree_sitter_files_parsed = 62`
- `provenance.parser_stats.tree_sitter_files_fallback = 0`

Required pass conditions:
- Parser backend is `tree_sitter`: `PASS`
- Parsed files count is `> 0`: `PASS`
- Dependency missing list is empty: `PASS`

## Baseline vs Parity Comparison

- Baseline method/backend: `ast_pagerank` / `tree_sitter`
- Parity method/backend: `ast_pagerank` / `tree_sitter`
- Top-10 baseline: ['src/flask/sansio/app.py', 'src/flask/app.py', 'src/flask/wrappers.py', 'src/flask/globals.py', 'src/flask/helpers.py', 'src/flask/sessions.py', 'src/flask/ctx.py', 'src/flask/cli.py', 'src/flask/sansio/scaffold.py', 'src/flask/debughelpers.py']
- Top-10 parity: ['src/flask/sansio/app.py', 'src/flask/app.py', 'src/flask/wrappers.py', 'src/flask/globals.py', 'src/flask/helpers.py', 'src/flask/sessions.py', 'src/flask/ctx.py', 'src/flask/cli.py', 'src/flask/sansio/scaffold.py', 'src/flask/debughelpers.py']
- Lockfile/vendor/build noise in top-10: `no`
- Notes: `Top-10 remained in task-relevant modules under expected prefixes.`

## Regex Miss vs Tree-Sitter Parse Success (Real Repo Snippet)

- File path: `src/flask/globals.py`
- Snippet type: `python import statement`
- Snippet:

```text
from contextvars import ContextVar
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
