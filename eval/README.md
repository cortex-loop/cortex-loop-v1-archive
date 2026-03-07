# Evaluation Surfaces

`eval/` contains internal and historical validation surfaces. It is not a downstream product interface and it is not product or kernel design authority.

## Current lanes

| Path | Purpose |
| --- | --- |
| [study/README.md](study/README.md) | Suspended historical study lane retained for future study recovery or verification tasks. |
| [study/mini_openai_ab/README.md](study/mini_openai_ab/README.md) | Suspended historical OpenAI adapter validation lane. |
If you are here for product meaning or kernel doctrine, go back to [../README.md](../README.md), [../MISSION.md](../MISSION.md), [../ARCHITECTURE.md](../ARCHITECTURE.md), [../SOUL.md](../SOUL.md), and [../SOUL_ADDENDUM.md](../SOUL_ADDENDUM.md).

## Local artifact policy

- Local run outputs under `eval/study/results/` and `eval/study/mini_openai_ab/results/` are intentionally local diagnostics.
- Use `python scripts/clean_local_artifacts.py --dry-run` to inspect cleanup candidates.
- Use `python scripts/clean_local_artifacts.py --apply` to remove local caches and study output artifacts.
