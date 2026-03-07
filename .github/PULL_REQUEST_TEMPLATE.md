## Summary

## Release Classification
- [ ] ordinary change (package version unchanged, release stays under `Unreleased`)
- [ ] release-prep (package version, changelog version section, and release-note surfaces updated intentionally)

## Scope and Mission Fit
- PHI_MINIFY:
- PHI_MISSION:
- PHI_NICHE:

## Behavioral Impact
- [ ] Hook response contract changed
- [ ] `repomap_artifact_v1` changed
- [ ] stop payload/strict gate behavior changed
- [ ] none of the above

If any box above is checked, explain compatibility/migration impact.

## Verification
- [ ] `python scripts/repo_workflow.py check`
- [ ] docs updated (`README.md`, `MISSION.md`, `ARCHITECTURE.md`, `docs/README.md`, `docs/LAUNCH_PLAN.md`, `docs/INSTALL.md`, `docs/ADAPTERS.md`) if behavior or repo doctrine changed
- [ ] `REPO_WORKFLOW.md` followed for the managed `start-session` / `close-session` path or the explicit non-session manual-branch `finalize` exception (`finalize` is not for managed session branches)
- [ ] package version unchanged for ordinary work, or release-prep surfaces updated intentionally
- [ ] validation commands and outcomes included for behavioral claims

## PHILOSOPHY_AUDIT
- PHI_MINIFY: pass|fail + one-line evidence
- PHI_MISSION: pass|fail + one-line evidence
- PHI_NICHE: pass|fail + one-line evidence
- CUT_LIST: removed code or reason nothing removable remained
