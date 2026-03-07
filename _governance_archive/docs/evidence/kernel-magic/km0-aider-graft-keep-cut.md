# KM-0 Graft Extraction Keep/Cut Report (Consolidated)

Date: 2026-03-02  
Status: PASS

## Objective

Consolidate extraction decisions across all three graft streams (`Aider`, `SWE-agent ACI`, `LangGraph`) and keep only load-bearing kernel primitives that improve deterministic enforcement.

## Scope Boundary

- Runtime expansion is out of scope.
- This report consolidates:
  - `NQ-3a` inventory mapping,
  - `NQ-3b` keep/cut/defer execution.
- Net runtime LOC impact for the `NQ-3` review packet sequence: `0` in `cortex/`.

## Authority Contract

- KM0 is the sole keep/cut/defer decision authority for `NQ-3`.
- `NQ-3a` and `NQ-3b` are evidence packets; if wording conflicts with KM0, KM0 wins.
Authority-ID: NQ3-CANONICAL-KM0

## Final Keep/Cut/Defer Table

| Stream | Surface | Decision | Kernel location | Why |
| --- | --- | --- | --- | --- |
| Aider | Provider event normalization seam | Keep | `cortex/adapters.py` | Preserves provider-agnostic kernel contracts; avoids provider logic in `core.py`. |
| Aider | Deterministic bounded retry classifier path | Keep | `cortex/retry.py`, `cortex/store.py`, `cortex/core.py` | Maintains corrective retries for recoverable failures with hard bounds and auditability. |
| Aider | Deterministic tool blocklist gate | Keep | `cortex/blocklist.py`, `cortex/core.py` (`PreToolUse`) | Enforces deterministic deny behavior for risky tools. |
| Aider | SessionStart repo-map execution coupling | Cut (already executed) | removed from `cortex/core.py` | SessionStart now returns explicit `not_executed` policy metadata and synthetic observability event. |
| Aider | RetryBudget + evaluate_retry APIs | Cut (already executed) | removed from `cortex/retry.py` | Test-only runtime surface removed; classifier-only module retained. |
| Aider | `cortex repomap --max-symbols` no-op flag | Cut (already executed) | removed from `cortex/cli.py` | Removed non-functional CLI surface. |
| SWE-agent ACI | Corrective retry semantics for recoverable classes | Keep | `cortex/retry.py`, `cortex/core.py` | Keeps high-value corrective loop behavior without relaxing strict failure classes. |
| SWE-agent ACI | Auto-retry on hard gates | Reject | n/a | Would weaken strict enforcement and hide real failures. |
| SWE-agent ACI | Full ACI command/environment layer | Reject | n/a | Over-broad architecture import for kernel scope. |
| LangGraph | SQLite state authority + evidence-first durability | Keep | `cortex/store.py`, `docs/SQLITE_SUPPORT_ENVELOPE.md` | Keeps deterministic state authority without orchestration framework bloat. |
| LangGraph | Runtime checkpoint orchestrator cutover | Defer | `P6-C` | Requires shadow-mode evidence before any runtime adoption. |
| LangGraph | External graph runtime integration in kernel path | Reject (current) | n/a | Violates minimal kernel constraint at current maturity. |

## Consolidated Evidence Links

- `NQ-3a` inventory packet: `docs/evidence/kernel-magic/nq3a-graft-extraction-inventory.md`
- `NQ-3b` execution packet: `docs/evidence/kernel-magic/nq3b-keep-cut-defer-execution.md`
- Aider workflow evidence:
  - `docs/evidence/aider-workflow/aw1-adapter-contract.md`
  - `docs/evidence/aider-workflow/aw2-retry-loop.md`
  - `docs/evidence/aider-workflow/aw3-tool-blocklist.md`
  - `docs/evidence/aider-workflow/aw5-state-engine-decision.md`
- Kernel magic evidence:
  - `docs/evidence/kernel-magic/km2-retry-atomicity.md`
  - `docs/evidence/kernel-magic/km3-stop-source-robustness.md`
  - `docs/evidence/kernel-magic/km4-secure-defaults.md`
  - `docs/evidence/kernel-magic/km5-sqlite-envelope.md`

## Gate Transcript (`NQ-3c`)

```bash
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/status_consistency_check.py --root .
python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40
```

Result summary:
- `pytest`: pass (`344 passed`)
- `ruff`: pass
- `todos_contract_check`: pass
- `truth_check`: pass
- `status_consistency_check`: pass
- `change_gate`: pass (`runtime_added=0`, `runtime_deleted=0`, `runtime_files_touched=0`)

## Runtime Delta

- Runtime files touched in `cortex/` for this substep: `0`
- Runtime LOC delta in `cortex/` for this substep: `0`
- Constraint `net runtime LOC <= 0`: satisfied

## Risk Notes

- `DEF-CLI-SPLIT` and `DEF-REPOMAP-SPLIT` were executed in `NQ-6` as explicit no-safe-cut decisions; see `docs/evidence/kernel-magic/nq6-kernel-compression-pass.md`.
- No rejected surface is required to satisfy the current kernel mission, parity scope, or release gates.

## Rollback

```bash
git restore docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md todos.md docs/evidence/kernel-magic/km8-truth-automation.md
```

Re-verify rollback state:
- `.venv/bin/pytest -q`
- `.venv/bin/ruff check cortex tests tools`
- `python3 tools/todos_contract_check.py --root .`
- `python3 tools/truth_check.py --root .`

## Anti-Theatre Recheck Block

- `PASS_1_BUILDER`: merged inventory and decision execution into one canonical keep/cut/defer report with explicit stream boundaries.
- `BREATHER`: paused to re-check whether any deferred item should be forced into current runtime scope; rejected because it would violate queue sequencing and no-bloat constraint.
- `PASS_2_SENIOR`:
  - Smallest reliable implementation: document consolidation only, zero runtime changes.
  - Top brittleness risks: stale references between queue packets and km0, and status drift in `todos.md` snapshot counts.
  - Simpler alternative considered: keep separate `NQ-3a`/`NQ-3b` packets only; rejected because `NQ-3c` requires one canonical table.
- `PASS_3_DESTRUCTION`: no additional safe runtime deletions in `NQ-3c`; only documentation consolidation required for closure.
