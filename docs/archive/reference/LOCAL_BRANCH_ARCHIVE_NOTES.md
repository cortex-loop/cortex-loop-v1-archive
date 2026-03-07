# Local Branch Archive Notes

These notes record one-time local branch archive actions that were taken to keep the working repo aligned with the clean-`main` session workflow.

## 2026-03-06 local branch sweep

Historical local branches were replaced with annotated `archive/*` tags during zero-thought session workflow normalization.

| Former local branch | Archive tag | Head commit |
| --- | --- | --- |
| `codex/main-premerge-snapshot-20260301` | `archive/codex-main-premerge-snapshot-20260301` | `aef2a2a` |
| `codex/private-history-backup-20260228` | `archive/codex-private-history-backup-20260228` | `647a764` |
| `codex/public-ready-privacy-hardening` | `archive/codex-public-ready-privacy-hardening` | `ce50dc4` |
| `codex/readme-generic-proof-tone` | `archive/codex-readme-generic-proof-tone` | `f6ab32e` |
| `codex/s-tier-convergence` | `archive/codex-s-tier-convergence` | `38b34e6` |
| `codex/safety-repo-state-2026-03-02` | `archive/codex-safety-repo-state-2026-03-02` | `6ebadab` |
| `scrub-work` | `archive/scrub-work` | `c0cfde2` |

These tags are provenance only. Active local workflow should keep `main` as the resting branch and rely on managed session branches created by `start-session`.
