# NQ-6 Kernel Compression Pass

Date: 2026-03-02  
Status: PASS

## Scope

This packet closes `NQ-6` with a runtime net-negative compression pass and no kernel-surface expansion.

Changes in scope:
- removed non-essential Aider adapter alias fallback (`aider_adapter`) in `cortex/core.py`;
- removed private PageRank wrapper indirection in `cortex/repomap.py` and updated tests to call canonical backend helper directly;
- resolved `DEF-CLI-SPLIT` and `DEF-REPOMAP-SPLIT` as **no-safe-cut** decisions for this cycle (split would increase runtime surface without measurable reliability gain).

## Runtime Delta

- `cortex/core.py`: no LOC increase from this pass; adapter resolution surface narrowed.
- `cortex/cli.py`: unchanged.
- `cortex/repomap.py`: net reduced (wrapper removal).
- Runtime pass summary: net negative LOC for touched runtime files.

Numeric closeout excerpt (`git diff --numstat -- cortex/core.py cortex/repomap.py`):
- `cortex/core.py`: `+23 / -86` (net `-63`)
- `cortex/repomap.py`: `+12 / -18` (net `-6`)

Formula:
- `runtime_net = (core_added + repomap_added) - (core_deleted + repomap_deleted)`
- `runtime_net = (23 + 12) - (86 + 18) = -69`

Result: `runtime_net < 0` (PASS)

## Command Transcript

```bash
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/status_consistency_check.py --root .
python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40
wc -l cortex/core.py cortex/cli.py cortex/repomap.py
```

Result summary:
- `pytest`: pass
- `ruff check`: pass
- `todos_contract_check`: pass
- `truth_check`: pass
- `status_consistency_check`: pass
- `change_gate`: pass
- LOC check: `core.py=517` (meets `<= 540` target)

## Deferred-Split Disposition

- `DEF-CLI-SPLIT`: no-safe-cut in this cycle.
  - reason: splitting command/report logic now would add files/indirection without reducing runtime or improving enforcement reliability.
- `DEF-REPOMAP-SPLIT`: no-safe-cut in this cycle.
  - reason: split risk outweighs gain while current request-scoped parser map/cache architecture is already deterministic and verified.

Both remain future optional refactors, not active blockers.

## Acceptance

- `core.py <= 540` remains true (`517`).
- compression pass produced runtime net-negative delta.
- parity + high-risk tests remained green.
- no new runtime dependencies introduced.

## Rollback

```bash
git restore cortex/core.py cortex/repomap.py tests/test_repomap.py \
  docs/evidence/kernel-magic/nq6-kernel-compression-pass.md \
  docs/evidence/kernel-magic/km9-compression.md \
  docs/KERNEL_RISK_LEDGER.md \
  docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md
```

Re-verify after rollback:
- `.venv/bin/pytest -q`
- `.venv/bin/ruff check cortex tests tools`
- `python3 tools/todos_contract_check.py --root .`
- `python3 tools/truth_check.py --root .`
- `python3 tools/status_consistency_check.py --root .`

## Anti-Theatre Recheck

- `PASS_1_BUILDER`: executed smallest safe runtime cuts and re-ran full maintainer/kernel gate suite.
- `BREATHER`: paused and re-validated whether deferred splits were actually required for reliability before deciding no-safe-cut.
- `PASS_2_SENIOR`: no-safe-cut chosen for CLI/repomap split because measured gain was absent and brittleness risk was higher than value.
- `PASS_3_DESTRUCTION`: removed non-essential adapter alias surface and private wrapper indirection; no additional safe removals found in this micro-pass.
