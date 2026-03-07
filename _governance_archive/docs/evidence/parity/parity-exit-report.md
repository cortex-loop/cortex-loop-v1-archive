# Repo-Map Parity Exit Report

Status: `parity-complete`
Date: `2026-02-28`
Evaluator: `maintainer`

## Gate Summary

- Contract gate: `PASS`
- Parser integrity gate: `PASS`
- Quality gate: `PASS` (3 repo classes scored >= 0.80 relevance)
- Stability gate: `PASS` (median/p95 budget met; timeout returns structured non-crash error)
- Regression gate: `PASS` (risk/outlier matrix mapped to automated coverage; no unmapped rows)
- Testing gate: `PASS` (5 comparable baseline-vs-enabled packets committed)

Overall decision: `parity-complete`

## Parser Integrity Metadata (Required)

- Parity profile command/config:
  - Command: `cortex repomap --root <tmp_repo> --scope src --parity-profile --json`
  - Config (optional): `[repomap].parity_profile = true`
- Parser backend reported in artifact provenance:
  - `provenance.parser_backend = "tree_sitter"`
- Parser dependency state:
  - `provenance.parser_deps_missing = []`
- Parser stats:
  - `provenance.parser_stats.tree_sitter_files_attempted = 2`
  - `provenance.parser_stats.tree_sitter_files_parsed = 2`
  - `provenance.parser_stats.tree_sitter_files_fallback = 0`

## Syntax-Stress Fixture Results (Required)

- TS fixture result:
  - Path: `tests/test_repomap.py::test_tree_sitter_syntax_stress_typescript_parses`
  - Outcome: `PASS`
  - Notes: `.venv/bin/pytest -q tests/test_repomap.py -k "syntax_stress"` returned `3 passed`.
- Python fixture result:
  - Path: `tests/test_repomap.py::test_tree_sitter_syntax_stress_python_parses`
  - Outcome: `PASS`
  - Notes: Same run as above.
- Mixed fixture result:
  - Path: `tests/test_repomap.py::test_tree_sitter_syntax_stress_astro_frontmatter_parses`
  - Outcome: `PASS`
  - Notes: Same run as above (Astro frontmatter parse path).

## Regex/Fallback Miss Cases vs Tree-Sitter Success Cases

Evidence command:

```bash
.venv/bin/python - <<'PY'
from cortex.repomap import _extract_import_targets, _tree_sitter_parse_ok

cases = {
    "multiline_import_from": '''
import {
  alpha,
  beta,
} from "./shared";
'''.strip(),
    "multiline_export_from": '''
export {
  alpha,
  beta as gamma,
} from "./shared";
'''.strip(),
}
for name, source in cases.items():
    regex_imports = _extract_import_targets(source)
    attempted, parsed = _tree_sitter_parse_ok("src/demo.ts", source)
    print(name)
    print("regex_imports=", regex_imports)
    print("tree_sitter_attempted=", attempted)
    print("tree_sitter_parsed=", parsed)
PY
```

Observed output:

```text
multiline_import_from
regex_imports= []
tree_sitter_attempted= True
tree_sitter_parsed= True
multiline_export_from
regex_imports= []
tree_sitter_attempted= True
tree_sitter_parsed= True
```

Interpretation:
- Regex fallback misses multi-line `import/export ... from` targets.
- Tree-sitter parser successfully parses the same constructs.
- Current design keeps ranking/import extraction on builtin logic for stability, while parity profile now enforces parser readiness and records parser usage metadata.

## Quality Gate Evidence

For each required repo type, include top-10 relevance score and notes:

1. Frontend-heavy repo:
   - Packet: `docs/evidence/parity/step1/project_a_frontend/packet.md`
   - Top-10 relevance: `100%`
   - Notes: `Top-10 paths landed in Starlight component/user-component/utils/integration prefixes; no lockfile/vendor/build noise.`
2. Backend-heavy repo:
   - Packet: `docs/evidence/parity/step1/project_b_backend/packet.md`
   - Top-10 relevance: `100%`
   - Notes: `Top-10 paths landed in core Flask runtime modules under src/flask/.`
3. Mixed repo:
   - Packet: `docs/evidence/parity/step1/project_c_mixed/packet.md`
   - Top-10 relevance: `100%`
   - Notes: `Top-10 paths landed in requests core modules under src/requests/ with objective prefix scoring.`

## Stability Metrics

- Median runtime: `486ms` (n=15 parity runs across 5 repos)
- p95 runtime: `1368ms` (n=15 parity runs across 5 repos)
- SessionStart timeout behavior: `PASS`  
  Evidence: `python -m cortex.hooks.session_start` with `[repomap].session_start_timeout_ms = 0` returned `ok=true` and nested `repomap.error.code="timeout"` without hook crash.

## Baseline-vs-Enabled Packets

List at least 5 packet links:

1. `docs/evidence/parity/step1/project_a_frontend/packet.md`
2. `docs/evidence/parity/step1/project_b_backend/packet.md`
3. `docs/evidence/parity/step1/project_c_mixed/packet.md`
4. `docs/evidence/parity/step2/project_d/packet.md`
5. `docs/evidence/parity/step2/project_e/packet.md`

## Regression Coverage Summary

- Matrix: `docs/evidence/parity/step2/regression-matrix.md`
- Result: all observed parity risks/outliers are mapped to existing automated tests.
- Additional kernel changes required: `none`.
