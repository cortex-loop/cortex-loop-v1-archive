# Overnight Study Lane

This lane is suspended as an active measurement program.

It is retained as historical internal validation scaffolding only. It is not a downstream product interface, not current product evidence, and not a design authority for kernel or adapter work unless a task explicitly says to perform study verification or study recovery.

Entry point for internal validation surfaces: [../README.md](../README.md).

Suspension context is archived in [../../docs/archive/reference/STUDY_STATUS_2026-03-06.md](../../docs/archive/reference/STUDY_STATUS_2026-03-06.md).

If you are here for product meaning or kernel direction, stop and read [../../README.md](../../README.md), [../../MISSION.md](../../MISSION.md), [../../ARCHITECTURE.md](../../ARCHITECTURE.md), [../../SOUL.md](../../SOUL.md), and [../../SOUL_ADDENDUM.md](../../SOUL_ADDENDUM.md) instead.

Outputs are written under `eval/study/results/<timestamp>/`:

- `raw_local/` private raw traces and run records
- `reports/` scored outputs and analysis write-up
- `reports/failure_atlas.md` unusable pair diagnostics excluded from blinded scoring
- `sanitized_bundle/` publish-safe artifacts
- `run_status.json` heartbeat and final state (`DONE`, `DONE_WITH_WARNINGS`, `FAILED_PRECHECK`)

Study-lane outputs are historical diagnostics and should not be used as product claims or kernel design input.

Historical configuration notes:
- B lanes apply `manifest.strict_overlay` to move Cortex from safe starter defaults into blocking enforcement mode. This is intentional and not treated as study contamination: Cortex ships these `[hooks]` settings in `cortex.toml`, and a real user who wants enforcement would opt into them.
- Study fixture workspaces also force `project.trust_profile=trusted` and `invariants.execution_mode=host`. This is a study design control, not a shipped default. It exists to isolate enforcement signal from Docker/container availability so study results do not drift with local infra.

Historical preflight validity note:
- Study execution hard-fails (`FAILED_PRECHECK`) if study fixture invariants mode is not `project.trust_profile=trusted` + `invariants.execution_mode=host`.

Local artifact expectations:
- Only `eval/study/results/.gitignore` is tracked in git.
- Use `python scripts/clean_local_artifacts.py --dry-run` to inspect local cleanup candidates.
- Use `python scripts/clean_local_artifacts.py --apply` to remove local caches and transient study outputs.

If you are explicitly repairing or verifying this suspended lane, run single stages manually:

```bash
python eval/study/scripts/preflight_certify.py --manifest eval/study/manifest.json --output-dir ./local/study-preflight
python eval/study/scripts/run_block.py --manifest eval/study/manifest.json --block ab --task-set smoke --output-dir ./local/study-run
python eval/study/scripts/score_block.py --output-dir ./local/study-run --block ab
python eval/study/scripts/build_blind_packet.py --output-dir ./local/study-run
python eval/study/scripts/analyze_all.py --output-dir ./local/study-run
```
