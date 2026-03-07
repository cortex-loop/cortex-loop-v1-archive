# Step 1 Packet — project_c_mixed

Use `../TEMPLATE.md` as the completion contract.

## Status

- Completeness: `PASS`
- Ready to link in parity exit report: `yes`

## Packet Metadata

- Project label: `project_c`
- Repo class: `mixed`
- Upstream URL: `https://github.com/psf/requests`
- Frozen commit SHA: `4bd79e397304d46dfccd76f36c07f66c0295ff82`
- Cortex commit: `ff9fd48`
- Evaluator date (UTC): `2026-02-28`
- Raw-run provenance (local-only): `bundle_id=parity_raw_20260228_project_c_mixed.raw.tgz`, `sha256=0d5c1345eacef048f83a85155aefa37cc5dd57d426ed6083649644d0c80390e9`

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

- Task statement: `Refine requests transport/session behavior with docs-visible API constraints.`
- Expected path prefixes (predeclared before scoring):
  - `src/requests/`
  - `docs/`


Scoring rule (objective):
- Let `Top10` be the top-10 ranked paths from the parity run extract in this packet.
- Let `Expected` be the declared path-prefix set.
- A path is relevant iff it starts with one of the expected prefixes.
- Score = `|Top10 ∩ Expected| / 10`.
- Pass threshold for this repo: `>= 0.80`.

## Commands Run

```bash
# Baseline (operational)
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --scope src --scope docs --scope tests > /tmp/baseline-runN.json

# Parity profile
.venv/bin/cortex repomap --root <project_repo_root> --debug-json --parity-profile --scope src --scope docs --scope tests > /tmp/parity-runN.json
```

## Timing Summary (3 runs per mode)

- Baseline durations (ms): `[176, 168, 173]`
- Baseline median/worst: `173 / 176`
- Parity durations (ms): `[169, 172, 172]`
- Parity median/worst: `172 / 172`

## Parser Integrity Checks

From the parity run extract in this packet:

- `provenance.parser_backend = "tree_sitter"`
- `provenance.parser_deps_missing = []`
- `provenance.parser_stats.tree_sitter_files_attempted = 34`
- `provenance.parser_stats.tree_sitter_files_parsed = 34`
- `provenance.parser_stats.tree_sitter_files_fallback = 0`

Required pass conditions:
- Parser backend is `tree_sitter`: `PASS`
- Parsed files count is `> 0`: `PASS`
- Dependency missing list is empty: `PASS`

## Baseline vs Parity Comparison

- Baseline method/backend: `ast_pagerank` / `tree_sitter`
- Parity method/backend: `ast_pagerank` / `tree_sitter`
- Top-10 baseline: ['src/requests/api.py', 'src/requests/sessions.py', 'src/requests/cookies.py', 'src/requests/utils.py', 'src/requests/models.py', 'src/requests/auth.py', 'src/requests/adapters.py', 'src/requests/compat.py', 'src/requests/structures.py', 'src/requests/exceptions.py']
- Top-10 parity: ['src/requests/api.py', 'src/requests/sessions.py', 'src/requests/cookies.py', 'src/requests/utils.py', 'src/requests/models.py', 'src/requests/auth.py', 'src/requests/adapters.py', 'src/requests/compat.py', 'src/requests/structures.py', 'src/requests/exceptions.py']
- Lockfile/vendor/build noise in top-10: `no`
- Notes: `Top-10 remained in task-relevant modules under expected prefixes.`

## Regex Miss vs Tree-Sitter Parse Success (Real Repo Snippet)

- File path: `src/requests/adapters.py`
- Snippet type: `multiline import`
- Snippet:

```text
from urllib3.exceptions import (
    ClosedPoolError,
    ConnectTimeoutError,
    LocationValueError,
    MaxRetryError,
    NewConnectionError,
    ProtocolError,
    ReadTimeoutError,
    ResponseError,
)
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
