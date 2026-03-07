Historical context; not active authority.

# Repo-Map Parity Criteria

This document defines when Cortex can claim repo-map parity quality.

Parity means practical file-discovery usefulness on real tasks, not source-level implementation matching.

## Required gates

1. Contract gate
- Artifact remains `repomap_artifact_v1` compatible.
- `provenance.method` is explicit (`ast_pagerank`, `heuristic_fallback`, or `none`).
- Fallback behavior remains deterministic and non-blocking.

2. Parser integrity gate
- Parity runs require tree-sitter-backed parsing.
- Missing parser dependencies invalidate parity claims (fallback remains operational).
- Enforce via `cortex repomap --parity-profile` or `[repomap].parity_profile = true`.

3. Quality gate
- On representative frontend/backend/mixed repos, top-ranked files are consistently task-relevant.
- Lockfiles/vendor/build outputs are suppressed unless explicitly focused.

4. Stability gate
- `cortex repomap` remains bounded on medium repos (target median <=2s, p95 <=5s).
- `SessionStart` integration stays non-blocking (timeouts honored, no hook crashes).

5. Regression gate
- Ranking regressions are captured as tests.
- Language/repo-shape fixtures remain green in CI.

## Current status

Repo-map parity is currently treated as complete for the maintained gate scope.
