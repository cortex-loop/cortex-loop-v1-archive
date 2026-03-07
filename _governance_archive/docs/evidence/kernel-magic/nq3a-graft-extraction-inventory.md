# NQ-3a Graft Extraction Inventory

Date: 2026-03-02  
Status: PASS

## Objective

Map every currently retained graft surface to mission-fit evidence for:
- Aider stream
- SWE-agent ACI stream
- LangGraph stream

This packet is inventory-only (no runtime behavior change).
Authority-Ref: NQ3-CANONICAL-KM0
This packet is inventory-only; decision authority is KM0 (`docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md`).

## Mission Lock

Cortex remains a deterministic pressure kernel.  
Any graft surface is valid only if it makes bluffing harder and first-pass correctness easier without adding generic framework mass.

## Inventory Matrix (Retained Surfaces)

| Stream | Retained surface (now) | Cortex location | Why retained (mission fit) | Evidence |
| --- | --- | --- | --- | --- |
| Aider | Adapter normalization seam | `cortex/adapters.py` | Keeps kernel provider-agnostic and prevents provider-specific drift in core contracts | `docs/evidence/aider-workflow/aw1-adapter-contract.md`, `tests/test_adapters.py` |
| Aider | Deterministic bounded retry classifier path | `cortex/retry.py`, `cortex/core.py`, `cortex/store.py` (`consume_retry_slot`) | Allows recoverable correction without softening hard gates; retries remain bounded and auditable | `docs/evidence/aider-workflow/aw2-retry-loop.md`, `docs/evidence/kernel-magic/km2-retry-atomicity.md`, `tests/test_retry.py`, `tests/test_store.py` |
| Aider | Deterministic tool blocklist gate | `cortex/blocklist.py`, `cortex/core.py` (`PreToolUse`) | Blocks known high-risk/interactive tool paths predictably | `docs/evidence/aider-workflow/aw3-tool-blocklist.md`, `tests/test_blocklist.py` |
| SWE-agent ACI | Corrective retry semantics only for recoverable classes | `cortex/retry.py`, `cortex/core.py` | Keeps “corrective loop” value while preserving strict failure boundaries | `docs/evidence/aider-workflow/aw2-retry-loop.md`, `tests/test_retry.py`, `tests/test_core.py` |
| SWE-agent ACI | Hard-gate non-retry contract | `cortex/retry.py` non-retryable classes, stop/invariant flow in `cortex/core.py` | Ensures invariants/strict stop failures do not get hidden by generic retry loops | `docs/evidence/kernel-magic/km3-stop-source-robustness.md`, `docs/evidence/kernel-magic/km4-secure-defaults.md`, `tests/test_core.py` |
| LangGraph | Evidence-first SQLite state authority (no graph runtime cutover) | `cortex/store.py`, `docs/SQLITE_SUPPORT_ENVELOPE.md` | Retains state durability and deterministic accounting without importing orchestration frameworks | `docs/evidence/aider-workflow/aw5-state-engine-decision.md`, `docs/evidence/kernel-magic/km5-sqlite-envelope.md`, `tests/test_store.py` |

## Keep/Cut Discipline Check (NQ-3a)

- Keep only load-bearing primitives with measurable enforcement value.
- Defer or reject all architecture-scale imports.
- Preserve runtime minimality: no `cortex/` changes in this substep.

## Command Transcript

```bash
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
python3 tools/status_consistency_check.py --root .
python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40
```

Result summary:
- `pytest`: pass
- `ruff`: pass
- `todos_contract_check`: pass
- `truth_check`: pass
- `status_consistency_check`: pass
- `change_gate`: pass (`runtime_added=0`)

## Runtime Delta

- Runtime files touched in `cortex/`: `0`
- Runtime LOC delta in `cortex/`: `0`

## Anti-Theatre Recheck Block

- `PASS_1_BUILDER`: built full stream-by-stream inventory with explicit retained surfaces and evidence mapping.
- `BREATHER`: re-read mission lock and removed any “possible future” items that lacked current evidence.
- `PASS_2_SENIOR`:
  - Smallest reliable implementation: one inventory packet + evidence links, no runtime mutation.
  - Top brittleness risks: ambiguous stream ownership of retained primitives; stale evidence references. Mitigated with explicit module/evidence mapping.
  - Simpler alternative considered: only update `km0` table now; rejected because `NQ-3a` requires three-stream inventory, not only Aider.
- `PASS_3_DESTRUCTION`: no safe cuts in this packet without losing required mapping coverage for one or more streams.
