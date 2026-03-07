# NQ-8h Closeout Cutover

Status: PASS
Policy-ID: NQ8H-CLOSEOUT-CUTOVER-V1

## Summary

This pass removes the duplicate legacy PR-7 snapshot/evaluate CI step from `maintainer-gates` and keeps the consolidated closeout path as the only CI authority for packet-coupled PR-7 SLO validation.

## Scope

- tooling + CI + tests + status docs only
- no edits under `cortex/`
- no new executable or subsystem

## Cutover

- Removed from `.github/workflows/ci.yml`:
  - `python3 tools/pr7_slo_check.py snapshot --repo example-org/cortex-loop --out /tmp/pr7-slo-snapshot.json`
  - `python3 tools/pr7_slo_check.py evaluate --snapshot /tmp/pr7-slo-snapshot.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md --json`
- Retained in `.github/workflows/ci.yml`:
  - `python3 tools/status_consistency_check.py --root . --closeout-profile pr7 --repo example-org/cortex-loop --window-days 30 --snapshot-out /tmp/pr7-closeout-snapshot.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md`

PR-7 closeout path is now the sole CI authority for packet-coupled SLO validation.

Post-cutover reconciliation:
- Completed-item command transcripts in `todos.md` were minified to historical evidence pointers.
- Active authority now points to evidence packets plus closeout-only CI checks.

## Validation

- `.venv/bin/pytest -q tests/test_ci_workflow_gates.py tests/test_status_contract.py tests/test_status_consistency_check.py`: pass
- `python3 tools/status_consistency_check.py --root .`: pass
- `python3 tools/truth_check.py --root .`: pass
- `python3 tools/todos_contract_check.py --root .`: pass
- `python3 tools/change_gate.py --root . --numstat-file /dev/null --runtime-threshold 40 --cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt --cumulative-runtime-cap 120`: pass
- `.venv/bin/pytest -q`: pass
- `.venv/bin/ruff check cortex tests tools`: pass

Runtime delta remained zero (`cortex/` unchanged).

## Non-Claims

- This pass does not change PR-7 SLO thresholds.
- This pass does not execute PR-8 publish-tag work.

## Anti-Theatre Recheck

- PASS_1_BUILDER: removed duplicate legacy PR-7 CI validation path.
- BREATHER: retained existing closeout orchestration and did not add new tooling surface.
- PASS_2_SENIOR: contract/tests now fail if legacy PR-7 CI step reappears.
- PASS_3_DESTRUCTION: cutover is mechanical (workflow + status-contract enforced), not prose-only.
