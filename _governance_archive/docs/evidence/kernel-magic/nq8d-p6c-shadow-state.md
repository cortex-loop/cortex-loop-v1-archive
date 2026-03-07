# NQ-8d P6-C Shadow-State Follow-Through

Status: PASS
Policy-ID: NQ8D-P6C-SHADOW-STATE-V1

## Scope

Close `NQ-8d` by shipping the minimum LangGraph-inspired primitive that fits Cortex kernel constraints:
- write-only SQLite shadow checkpoints for projected hooks,
- deterministic checkpoint IDs,
- parity verifier against live events,
- no control-path cutover and no graph runtime/orchestrator import.

Out of scope:
- any runtime read-path dependency on shadow checkpoints,
- orchestration or checkpoint runtime cutover,
- dependency additions.

## Implementation

1. Added shadow schema in `cortex/store.py`:
- table: `shadow_checkpoints`,
- deterministic id format: `<session_id>:<hook>:<source_event_id>`,
- projected hooks only: `SessionStart`, `PreToolUse`, `PostToolUse`, `Stop`.

2. Added write-only shadow writer:
- `record_event()` writes canonical `events` row first,
- shadow checkpoint insert is best-effort and cannot block event persistence,
- shadow-write database failures emit durable internal event `ShadowCheckpointWriteFailure` with compact error payload.

3. Added parity verifier:
- `verify_shadow_projection(session_id=?, limit=?)` compares projected live-event IDs with shadow checkpoint IDs,
- reports:
  - `projected_events`,
  - `shadow_rows`,
  - `consistent_rows`,
  - `consistency_rate`,
  - `write_amplification`,
  - missing checkpoint IDs,
  - orphan checkpoint IDs (`mismatched_checkpoint_ids`).

4. Added replay utility proof on failed session path:
- shadow checkpoints preserve ordered hook trace for failure lifecycle replay (`SessionStart -> PostToolUse -> Stop`),
- replay reads full payload from canonical `events` rows via `source_event_id` join; shadow payload stores only compact pointer/digest envelope.

## Post-Audit Hardening (S-tier Closure)

Closed issues:
1. Silent shadow-write degradation:
- fixed by durable failure signal event `ShadowCheckpointWriteFailure`.
2. Partial parity verification:
- fixed by bidirectional parity checks (`missing` + `orphan`) with exact-set `ok` semantics.
3. Shadow payload duplication overhead:
- fixed by compact envelope (`schema`, `event_ref`, `event_payload_sha256`) replacing full payload copy.

## Post-Audit Refinement (True S-tier Completion)

1. Failure signal dedup:
- `ShadowCheckpointWriteFailure` emission is deduplicated by `(session_id, source_hook, error_type)`.
- repeated shadow-write failures of the same class no longer spam events.
- dedup lookup is SQL-first (`json_extract` existence query) with parse-scan fallback only when JSON extraction is unavailable.

2. Failure payload hard-cap:
- failure payload now uses explicit bounded compaction for `error_message`,
- oversized values are truncated with deterministic metadata:
  - `error_message_meta.original_len`
  - `error_message_meta.truncated`
  - `error_message_meta.sha256`

3. Projection boundary lock:
- non-projected internal failure hooks are excluded from shadow parity projection counts.
- exact parity semantics (`missing` + `orphan`) remain unchanged.
- Scope reconciliation note: commit `914615e` rotated `docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt` as an isolated governance-only change to restore cumulative `change_gate` lock after NQ-8d reconciliation slices.

## Runtime Delta

- Runtime files touched:
  - `cortex/store.py`
- Runtime `git diff --numstat`:
  - `cortex/store.py`: `+128 / -13`
- Formula:
  - `runtime_net = 128 - 13 = +115`
- Runtime scope statement:
  - one runtime module changed,
  - no kernel control-path read from shadow state,
  - no new runtime dependency.
- NO_SAFE_CUT rationale for positive net:
  - durable failure signaling plus bidirectional parity plus deterministic dedup/bounded payload controls require additional explicit logic and tests to prevent silent corruption paths and event-spam drift.
  - reducing this logic further would remove observability or verifier correctness guarantees.

## Proof Metrics

From verifier + focused tests:
- consistency rate: `1.0` (projected events and shadow checkpoints align on deterministic IDs),
- write overhead metric (`write_amplification`): `1.0` on projected hooks,
- replay utility on failed session: ordered shadow hook trace preserved and queryable.

## Gate Transcript

Result summaries in this packet are pass/fail only; numeric totals are intentionally non-authoritative.

Focused:
- `.venv/bin/pytest -q tests/test_store.py` -> pass

Maintainer gates:
- `python3 tools/status_consistency_check.py --root .` -> pass
- `python3 tools/truth_check.py --root .` -> pass
- `python3 tools/todos_contract_check.py --root .` -> pass

Full:
- `.venv/bin/pytest -q` -> pass
- `.venv/bin/ruff check cortex tests tools` -> pass

## No-Cutover Enforcement

- Kernel decisions continue to use canonical live tables (`sessions`, `events`, `invariants`, `challenge_results`, `graveyard`).
- `shadow_checkpoints` is write-only learning/evidence surface in this phase.
- Any runtime cutover requires a separate gate packet and explicit promotion.

## Rollback

```bash
git restore cortex/store.py tests/test_store.py todos.md docs/evidence/kernel-magic/km8-truth-automation.md
rm -f docs/evidence/kernel-magic/nq8d-p6c-shadow-state.md
```

Re-verify:
- `.venv/bin/pytest -q tests/test_store.py`
- `python3 tools/status_consistency_check.py --root .`
- `python3 tools/truth_check.py --root .`
- `python3 tools/todos_contract_check.py --root .`

## Anti-Theatre Recheck

- `PASS_1_BUILDER`: shipped one schema extension + writer + verifier + focused tests.
- `BREATHER`: no runtime read-path cutover was introduced; shadow state is write-only.
- `PASS_2_SENIOR`: deterministic ID parity chosen over framework graft to keep kernel pressure model intact.
- `PASS_3_DESTRUCTION`: did not import graph runtime/orchestrator surfaces into kernel path.
