# Step 1 Parity Packet Template

Use this template for each repo packet in `docs/evidence/parity/step1/`.

## Packet Metadata

- Project label: `project_a|project_b|project_c`
- Repo class: `frontend-heavy|backend-heavy|mixed`
- Upstream URL: `...`
- Frozen commit SHA: `...`
- Cortex commit: `...`
- Evaluator date (UTC): `YYYY-MM-DD`
- Raw-run provenance (local-only): `bundle_id=...`, `sha256=...`

## Environment Fingerprint

- OS: `...`
- Python: `...`
- Cortex version/commit: `...`
- Parser deps:
  - `tree_sitter`: `true|false`
  - `tree_sitter_language_pack`: `true|false`
- Ranking dep:
  - `networkx`: `true|false`

## Representative Task (Required)

- Task statement: `...`
- Expected path prefixes (predeclared before scoring):
  - `src/...`
  - `...`

Scoring rule (objective):
- Let `Top10` be the top-10 ranked paths from the parity run extract recorded in this packet.
- Let `Expected` be the declared path-prefix set.
- A path is relevant iff it starts with one of the expected prefixes.
- Score = `|Top10 ∩ Expected| / 10`.
- Pass threshold for this repo: `>= 0.80`.

## Commands Run

Use identical scope in both modes.

```bash
# Baseline (operational)
cortex repomap --root <repo_root> --scope <scope> --debug-json > /tmp/baseline-runN.json

# Parity profile
cortex repomap --root <repo_root> --scope <scope> --parity-profile --debug-json > /tmp/parity-runN.json
```

Run each mode 3 times. Keep compact extracts in this packet; raw JSON stays local/out-of-git.

## Timing Summary (3 runs per mode)

- Baseline durations (ms): `[...,...,...]`
- Baseline median/worst: `... / ...`
- Parity durations (ms): `[...,...,...]`
- Parity median/worst: `... / ...`

## Parser Integrity Checks

From the parity run extract recorded in this packet:

- `provenance.parser_backend = "tree_sitter"`
- `provenance.parser_deps_missing = []`
- `provenance.parser_stats.tree_sitter_files_attempted = ...`
- `provenance.parser_stats.tree_sitter_files_parsed = ...`
- `provenance.parser_stats.tree_sitter_files_fallback = ...`

Required pass conditions:
- Parser backend is `tree_sitter`.
- Parsed files count is `> 0`.
- Dependency missing list is empty.

## Baseline vs Parity Comparison

- Baseline method/backend: `...`
- Parity method/backend: `...`
- Top-10 baseline: `[...]`
- Top-10 parity: `[...]`
- Lockfile/vendor/build noise in top-10: `yes|no`
- Notes: `...`

## Regex Miss vs Tree-Sitter Parse Success (Real Repo Snippet)

- File path: `...`
- Snippet type: `multiline import|multiline export|other`
- Regex extraction result (`_extract_import_targets`): `...`
- Tree-sitter parse result (`_tree_sitter_parse_ok`): `attempted=..., parsed=...`
- Interpretation: `...`

## Relevance Score

- Relevant count in top-10: `...`
- Score: `...`
- Gate result for this repo: `PASS|FAIL`

## Artifacts Policy

- In git: packet markdown with normalized extracts (durations, parser metadata, top-10 lists, score).
- Out of git: raw run JSON files (`baseline/parity runN`) retained locally or in release artifacts when needed.

## Final Packet Status

- Completeness: `PASS|FAIL`
- Ready to link in `docs/evidence/parity/parity-exit-report.md`: `yes|no`
