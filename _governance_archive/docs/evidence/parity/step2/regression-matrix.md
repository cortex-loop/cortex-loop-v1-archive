# Step 2 Regression Coverage Matrix

Scope: map observed Step 1 + Step 2 risks to existing automated coverage, and identify any required additions.

Status rule:
- `covered`: existing test(s) directly protect behavior.
- `add test`: missing coverage; add the smallest targeted test before code change.

| Risk / Outlier | Evidence Packets | Automated Coverage | Action | Status |
|---|---|---|---|---|
| Parity runs must fail when parser deps are missing | step1 + step2 parity packets (parser metadata contract) | `tests/test_repomap.py::test_run_repomap_parity_profile_fails_when_parser_deps_missing`, `tests/test_cli.py::test_repomap_cli_parity_profile_fails_without_parser_deps` | none | covered |
| Parity runs must fail when tree-sitter parses zero files in scope | step1 parser integrity checks | `tests/test_repomap.py::test_run_repomap_parity_profile_fails_when_tree_sitter_not_used` | none | covered |
| Parser metadata must be emitted for parity evidence | step1 + step2 packet parity extracts | `tests/test_repomap.py::test_run_repomap_parity_profile_reports_parser_metadata` | none | covered |
| Regex fallback misses multiline TS import/export constructs | step1 `project_a_frontend`; step2 `project_d` snippets | `tests/test_repomap.py::test_regex_fallback_misses_multiline_ts_import_but_tree_sitter_parses` | none | covered |
| Regex fallback misses Python import forms (`from ... import ...`) | step1 `project_b_backend`/`project_c_mixed`; step2 `project_e` snippets | `tests/test_repomap.py::test_regex_fallback_misses_multiline_python_from_import_but_tree_sitter_parses` | none | covered |
| Tree-sitter mode must not regress dependency edges for Python imports | historical regression + parity packet contract | `tests/test_repomap.py::test_run_repomap_tree_sitter_mode_keeps_python_import_edges` | none | covered |
| Tree-sitter mode must not regress dependency edges for CommonJS require | historical regression + parity packet contract | `tests/test_repomap.py::test_run_repomap_tree_sitter_mode_keeps_require_edges` | none | covered |
| Ranking should avoid lockfile dominance in top results | step1 quality packets (no lockfile noise) | `tests/test_repomap.py::test_rank_files_penalizes_lockfiles_and_boosts_astro_components` | none | covered |
| SessionStart must remain non-blocking when repo-map times out | step1 stability evidence + explicit timeout run | `tests/test_core.py::test_on_session_start_repomap_timeout_is_non_blocking` | none | covered |

Conclusion:
- No unmapped risk rows remain.
- No additional kernel changes required for Step 2 closeout.
