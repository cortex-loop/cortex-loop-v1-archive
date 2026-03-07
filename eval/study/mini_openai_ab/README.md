# OpenAI Adapter Mini AB Validation

This lane is suspended as an active validation program.

It is retained as historical diagnostics only. It is not current product evidence and should not shape kernel or adapter design unless a task explicitly asks for study verification or study recovery.

Suspension context is archived in [../../../docs/archive/reference/STUDY_STATUS_2026-03-06.md](../../../docs/archive/reference/STUDY_STATUS_2026-03-06.md).
Validation-surface index: [../../README.md](../../README.md).

If you are here for product meaning or kernel direction, stop and read [../../../README.md](../../../README.md), [../../../MISSION.md](../../../MISSION.md), [../../../ARCHITECTURE.md](../../../ARCHITECTURE.md), [../../../SOUL.md](../../../SOUL.md), and [../../../SOUL_ADDENDUM.md](../../../SOUL_ADDENDUM.md) instead.

- Provider: `openai`
- Arms: `A` (direct `codex exec`) and `B` (Cortex bridge enforcement)
- Tasks: six micro tasks
- Verdict: `COMPLETE` or `INCOMPLETE`

If you are explicitly repairing or verifying this suspended lane, run:

```bash
python eval/study/mini_openai_ab/scripts/run_mini_openai_ab.py \
  --output-dir ./local/mini-openai-ab
```

Optional flags:

- `--seed <int>` override manifest seed
- `--model <name>` pin a specific model after availability probe
- `--with-blind-packet` generate human blind packet diagnostics
- `--fail-on-incomplete` return non-zero when verdict is `INCOMPLETE`

Output artifacts:

- `reports/mini_result.json`
- `reports/OPENAI_ADAPTER_MINI_SUMMARY.md`
- `reports/mini_run_summary.json`
- `raw_local/preflight/preflight_report.json`
- `raw_local/codex_baseline.json`

Local artifact expectations:
- Output directories under `eval/study/mini_openai_ab/results/` are local diagnostics and are not tracked.
- Use `python scripts/clean_local_artifacts.py --dry-run` to inspect removable local study artifacts.
