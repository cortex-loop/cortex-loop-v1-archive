Historical context; not active authority.

# Cortex Share Status (Alpha)

Last updated: 2026-03-03

This file is the quick truth for external reviewers: what works today, what is still in progress, and what is explicitly not being claimed yet.

## Working now

| Area | Status |
| --- | --- |
| Hook kernel (`SessionStart`, `PreToolUse`, `PostToolUse`, `Stop`) | Working |
| Invariants + challenge gate + requirement audit | Working |
| Graveyard persistence + repeat-warning matching | Working |
| Foundation churn warnings | Working |
| Repo-map artifact output (`repomap_artifact_v1`) | Working |
| Adapter boundary (`claude`, `aider`) | Working (`aider` is contract-tested) |
| ACI retry loop (bounded + hard-stop) | Working |
| Tool blocklist (deterministic deny) | Working |
| Pack interface (`[packs].paths` -> challenges/invariants/blocklist overlays) | Working (reference pack frozen for v0.1) |
| Tree-sitter language-pack profile | Working |
| Secure default profile (`trust_profile=untrusted`, container invariants) | Working |

## Not claimed yet

| Area | Status |
| --- | --- |
| Pack ecosystem maturity (`PK-*` track) | Deferred to v0.2 |

## Recently completed

| Area | Status |
| --- | --- |
| Aider adapter maturity (contract-tested) | Complete |
| Non-repo-map Aider workflow parity | Complete |
| LangGraph shadow runtime path (`P6-C`) | Deferred out of kernel runtime (schema retained for future evaluation) |

## Repo-map parity status

Repo-map parity gates are complete:
- Criteria contract: `docs/REPOMAP_PARITY_CRITERIA.md`
- Active backlog for remaining work: `todos.md`

## Quick verification

```bash
pip install -e '.[dev,repomap]'
pytest -q
ruff check cortex tests
```

```bash
cortex check --root /path/to/project
cortex repomap --root /path/to/project --json
cortex repomap --root /path/to/project --parity-profile --json
```

Expected repo-map contract:
- `schema_version = "repomap_artifact_v1"`
- `provenance.method` in `{ "ast_pagerank", "heuristic_fallback", "none" }`
- when `provenance.method = "ast_pagerank"`, backend in `{ "networkx", "simple" }`
- parser metadata present in provenance (`parser_backend`, `parser_deps_missing`, `parser_stats`)

## Canonical pointers

- Start point: `START_HERE.md`
- Active backlog: `todos.md`
- Active architecture truth: `docs/CORTEX_CELL_ATLAS.md`
- Target architecture direction: `docs/TARGET_ARCHITECTURE_ATLAS.md`
- Atlas claim inventory + deltas: `docs/ATLAS_DELTA_LEDGER.md`
- Architecture overview: `ARCHITECTURE.md`
- Mission: `MISSION.md`
- Maintainer essay: `docs/WHY_CORTEX.md`
- Repro demo: `docs/DEMO.md`
- Release gate: `docs/RELEASE_CHECKLIST.md`
- Pack onboarding: `docs/CONTRIBUTOR_PACK_ONBOARDING.md`

## Alpha hardening intake (v0.1)

- Use one public "v0.1 hardening master list" issue as the intake queue.
- Require reports to include minimal repro, failing test when possible, smallest fix proposal, and validation command output.
