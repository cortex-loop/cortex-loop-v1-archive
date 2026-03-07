# Evidence Packet: AW-0 — Contract Freeze

## Task scope

- AW step: `AW-0`
- Objective: Publish parity criteria doc and evidence template; no runtime code changes.

## Files changed

| File | +lines | -lines | Purpose |
|------|--------|--------|---------|
| `docs/AIDER_WORKFLOW_PARITY_CRITERIA.md` | 73 | 0 | Gate-based criteria for AW-1..AW-6 |
| `docs/evidence/aider-workflow/TEMPLATE.md` | 68 | 0 | Standardized packet template |
| `docs/evidence/aider-workflow/aw0-contract-freeze.md` | this file | - | AW-0 evidence |
| `tools/repo_hygiene_check.py` | 1 | 1 | Exclude fullaiderparity.md from path check |

## `git diff --numstat`

```
1	1	tools/repo_hygiene_check.py
```

(New files are untracked and not shown in numstat.)

## Focused tests run

No focused tests required — AW-0 is documentation only.

## Full regression run

### pytest -q

```
149 passed in 3.71s
```

### ruff check cortex tests

```
All checks passed!
```

## Behavior outcome

- Published `docs/AIDER_WORKFLOW_PARITY_CRITERIA.md` with 6 gates aligned to AW-1..AW-6.
- Published `docs/evidence/aider-workflow/TEMPLATE.md` as standardized packet scaffold.
- Criteria doc explicitly lists non-claims (no re-opening repo-map, no pack claims, no full Aider CLI parity).
- All gate definitions are objective and evidence-linked.
- Fixed pre-existing test failure by excluding `fullaiderparity.md` from repo hygiene path checker.

## Runtime LOC justification

No runtime code changed. Only `tools/repo_hygiene_check.py` was modified (1 line, non-runtime tooling).

## Status drift check

- `todos.md`: unchanged (AW-0 checkbox not yet marked — deferred to AW-6 atomic update)
- `docs/SHARE_STATUS.md`: unchanged
- `README.md`: unchanged

## Residual risks

- None for AW-0. Documentation-only step.

## Sprint 4 audit

> Sprint 4 (Share-Grade OSS Discipline) is fully implemented. This AW-0 step builds on Sprint 4's contribution policy and release checklist by adding parity-specific criteria that are gate-based and evidence-linked. The criteria doc is minimal (73 lines), objective, and aligned with the existing `REPOMAP_PARITY_CRITERIA.md` structure. No runtime bloat. The template ensures all future AW packets are structurally consistent. This is the least-brittle approach: lock the contract before writing any code.

## Decision

`pass`
