# Contributing

Thanks for helping. Cortex benefits most from narrow, test-backed changes that improve reliability without adding avoidable complexity.

## Repository layout

- Root is reserved for first-stop product, contributor, and philosophy documents.
- Active maintainer docs live in `docs/`.
- Internal validation lives in `eval/` and is not a downstream product interface or product/kernel design authority.
- Maintainer research inputs live in `research/`.
- Historical material lives in `docs/archive/` and `_governance_archive/`.
- Root `cortex.toml` is this repo's self-hosting development config.
- `examples/cortex.toml` is the downstream sample genome.
- Workflow authority for branch/commit/session-close behavior lives in `REPO_WORKFLOW.md`.

If you need the repo to teach you what Cortex is before contributing, start with the reading path in `docs/README.md`: `README.md`, `ARCHITECTURE.md`, `MISSION.md`, `SOUL.md`, and `SOUL_ADDENDUM.md`.

## Maintainer source install

If you are working from a repo checkout, install the maintainer toolchain with:

```bash
python -m pip install -e '.[dev]'
```

This is maintainer bootstrap only. Public install posture and the package
publication gate live in `docs/INSTALL.md`.

## Session workflow

1. Install local hooks once per clone:

```bash
python scripts/repo_workflow.py install-hooks
```

2. Start work from clean `main`:

```bash
python scripts/repo_workflow.py start-session --agent maint --slug task-name
```

3. Implement the smallest change that makes the failing test or bug reproduction pass.
4. End the session and return the repo to clean `main`:

```bash
python scripts/repo_workflow.py close-session --message "docs: tighten workflow wording"
```

5. Run the canonical repo verification command any time you want a clean-tree check without closing the session:

```bash
python scripts/repo_workflow.py check
```

`finalize` still exists for intentional review/manual branch work, but it is not the normal path. Managed session branches created by `start-session` must use `close-session`; `finalize` is only for explicit existing non-session review/manual branches. If a task explicitly requires staying on one of those branches, follow the manual-branch exception in `REPO_WORKFLOW.md`; otherwise use `start-session` and `close-session`.

## Required updates per behavior change

If behavior, contracts, or repo doctrine changed, update the meaning surfaces:
- `README.md`
- `MISSION.md` when product identity or engineering doctrine changed
- `ARCHITECTURE.md`
- `docs/README.md` when the maintainer doc map changed
- `docs/LAUNCH_PLAN.md` when launch posture, launch gates, or launch sequencing changed
- `docs/INSTALL.md` when install/publication posture changed
- `docs/ADAPTERS.md` when runtime status or adapter boundary wording changed
- `docs/ADAPTER_VALIDATION.md` when shared runtime proof or release-contract wording changed
- `SECURITY.md` when reporting policy or public release controls changed
- `AGENTS.md` / `REPO_WORKFLOW.md` when the repo agent or workflow contract changed

If you make reliability/performance claims, include commands and observed outputs in the PR so someone else can reproduce your claim.

## Contract safety rules

Do not silently break these interfaces:
- hook JSON request/response shape
- `repomap_artifact_v1` schema
- stop-path policy semantics in strict mode

If a contract must change, document compatibility impact and migration steps in the PR.

## Repository hygiene rules

These checks govern work on Cortex itself (not runtime behavior in downstream projects):

- No personal/client names, domains, account handles, or absolute local paths in committed files.
- Keep commit messages and docs neutral and technical ("adjusted wording" style).
- No persona/branding language in project docs or PR summaries.
- Keep the repo root curated; move broader research or historical material into `research/` or `docs/archive/`.
- Write commit titles as end-state statements, not process narration.
  - Good: `Initial snapshot`, `docs: adjust testing terminology`
  - Avoid: `Initial scrubbed public snapshot`, `final polish pass`

Use `REPO_WORKFLOW.md` for the exact managed session workflow, commit format, allowed ignored roots, and remote publication guidance. Do not restate that workflow elsewhere.

## PR checklist

- [ ] Scope is narrow and reversible.
- [ ] Tests added/updated and passing.
- [ ] `python scripts/repo_workflow.py check` passed.
- [ ] Work followed the `REPO_WORKFLOW.md` managed-session path or the explicit manual-branch `finalize` exception.
- [ ] Docs updated for user-visible changes.
- [ ] Validation commands and outcomes included for any performance/parity/reliability claim.
- [ ] `PHILOSOPHY_AUDIT` included in PR summary.

## Fastest way to help

- Reproduce and minimize an open issue.
- Add a failing regression test first.
- Submit the smallest patch that fixes it.
- For repo-map changes, attach baseline vs enabled artifacts and top-file relevance notes.
