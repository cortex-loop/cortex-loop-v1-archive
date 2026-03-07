# NQ-8 TODOs Spring-Clean Closure Packet

Status: PASS
Policy-ID: NQ8-TODOS-SPRING-CLEAN-V1

## Scope

This packet captures the `NQ-8a` doc-truth reconciliation pass:
- condense+archive completed `todos.md` detail,
- restore canonical `docs/KERNEL_MAP.md`,
- align `START_HERE.md` parity wording,
- add mechanical drift guards in status/truth tooling.

Out of scope:
- runtime changes under `cortex/`,
- pack runtime implementation,
- release tag mutation.

## Baseline Lock (Before Changes)

Captured at start of this pass:
- `git status -sb`: clean branch except in-progress spring-clean edits.
- `git rev-parse --short HEAD`: `680fd1e`
- `wc -l todos.md`: `1083`
- checkbox snapshot: `579 total / 126 open / 453 complete`

Baseline command gate results:
- `.venv/bin/pytest -q`: pass (`402 passed`)
- `.venv/bin/ruff check cortex tests tools`: pass
- `python3 tools/todos_contract_check.py --root .`: pass
- `python3 tools/truth_check.py --root .`: pass
- `python3 tools/status_consistency_check.py --root .`: pass

## Spring-Clean Actions

1. Completed detail archive:
- Created `docs/archive/plans/todos-completed-kernel-archive-2026-03-02.md`.
- Moved full completed detail blocks (`0`, `1`, `1A`, `1B`, `2`) from `todos.md` into archive.

2. Active authority condensation:
- Replaced completed blocks in `todos.md` with compact summaries + canonical evidence links.
- Preserved status/checker anchors required by maintainer gates.
- Added strict micro-batch protocol for future `NQ-*` execution.

3. Doc-truth reconciliation:
- Restored canonical module map at `docs/KERNEL_MAP.md`.
- Updated `START_HERE.md` parity wording to match parity-complete scope truth.

4. Mechanical drift guards:
- Added status-contract claims for:
  - `start_here_parity_consistency`
  - `kernel_map_authority_consistency`
- Added optional truth check that enforces `docs/KERNEL_MAP.md` existence when `todos.md` claims it is published.

## Before/After Snapshot

- `todos.md` before: `1083` lines, `579/126/453` (total/open/complete)
- `todos.md` after: `622` lines, `307/130/177` (total/open/complete)
- Runtime files changed in `cortex/`: `0`

## Before/After Section Map

- Before: `todos.md` carried full completion detail for sections `0`, `1`, `1A`, `1B`, `2`.
- After: those sections are condensed in `todos.md` and full detail is archived at `docs/archive/plans/todos-completed-kernel-archive-2026-03-02.md`.
- Active queue remains in `todos.md` with `NQ-8b`..`NQ-8e` open and kernel-first ordering preserved.

## Rollback

If rollback is required:

```bash
git checkout -- todos.md START_HERE.md tools/status_contract.py tools/truth_check.py \
  tests/status_doc_fixtures.py tests/test_status_contract.py \
  tests/test_status_consistency_check.py tests/test_truth_check.py
rm -f docs/KERNEL_MAP.md docs/evidence/kernel-magic/nq8-todos-spring-clean.md
rm -f docs/archive/plans/todos-completed-kernel-archive-2026-03-02.md
```

Then rerun:

```bash
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/status_consistency_check.py --root .
```

## Final Gate Transcript (Post-Change)

Scripted results after all edits:

- `.venv/bin/pytest -q tests/test_status_contract.py tests/test_status_consistency_check.py tests/test_truth_check.py`: pass (`52 passed`)
- `python3 tools/status_consistency_check.py --root .`: pass
- `python3 tools/truth_check.py --root .`: pass
- `python3 tools/todos_contract_check.py --root .`: pass
- `.venv/bin/pytest -q`: pass (`410 passed`)
- `.venv/bin/ruff check cortex tests tools`: pass

Post-change snapshot:
- `git rev-parse --short HEAD`: `680fd1e`
- `wc -l todos.md`: `622`
- checkbox snapshot: `307 total / 130 open / 177 complete`

Diff summary (`git diff --numstat`, tracked files only):
- `todos.md`: `+82/-543`
- `tools/status_contract.py`: `+62/-0`
- `tools/truth_check.py`: `+19/-1`
- `tests/status_doc_fixtures.py`: `+29/-0`
- `tests/test_status_contract.py`: `+53/-0`
- `tests/test_status_consistency_check.py`: `+34/-0`
- `tests/test_truth_check.py`: `+101/-0`
- `START_HERE.md`: `+2/-1`
- `docs/evidence/kernel-magic/km8-truth-automation.md`: `+3/-3`
- New files: `docs/KERNEL_MAP.md`, `docs/archive/plans/todos-completed-kernel-archive-2026-03-02.md`, `docs/evidence/kernel-magic/nq8-todos-spring-clean.md`

## Anti-Theatre Recheck

- `PASS_1_BUILDER`: Implement smallest doc+gate changes to reconcile truth drift and planning bloat.
- `BREATHER`: Verified checker anchors before adding new claims to avoid accidental contract breakage.
- `PASS_2_SENIOR`: Kept runtime untouched; guarded only status/truth surfaces that were demonstrably drifting.
- `PASS_3_DESTRUCTION`: Removed large completed checklist payload from active authority and archived it for reference.
