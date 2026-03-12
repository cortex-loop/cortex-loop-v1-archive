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

Preferred setup:

- Use a fresh local clone of `github.com/cortex-loop/cortex-loop` for active development.
- Treat the personal `howaeri/cortex-loop` repo as private archive-only context, not as the normal editing remote.
- If you must reuse an old clone, rename the personal remote to a non-default archive name, set `origin` to the org repo, set `main` to track `origin/main`, and reconcile with `python scripts/repo_workflow.py sync-main` before starting work.

1. Install local hooks once per clone:

```bash
python scripts/repo_workflow.py install-hooks
```

2. Configure the repo-local public-safe git author identity once per canonical clone:

```bash
python scripts/repo_workflow.py configure-clone --name "<public-name>" --email "<public-email>"
```

Use a public-safe identity here, usually your GitHub noreply email rather than a private or employer email.

For the canonical maintainer setup in this workspace, use:

```bash
python scripts/repo_workflow.py configure-clone --name "howaeri" --email "32343362+howaeri@users.noreply.github.com"
```

Canonical maintainer identity in this workspace: `howaeri <32343362+howaeri@users.noreply.github.com>`.

Do not use `erika504` or a private/employer email for public Cortex work.

3. Make sure local `main` is clean and reconciled with `origin/main`:

```bash
python scripts/repo_workflow.py sync-main
```

If you accidentally changed tracked files on `main` before starting a session, do not keep working there. Either discard the accidental edit and return to synced `main`, or move it immediately to an explicit manual branch such as `maint/manual-task-name` and finish with `python scripts/repo_workflow.py finalize --message "<scope>: <end-state summary>"`.

4. Start work from synced `main`:

```bash
python scripts/repo_workflow.py start-session --agent maint --slug task-name
```

5. Implement the smallest change that makes the failing test or bug reproduction pass.
6. End the session and return the repo to clean local `main`:

```bash
python scripts/repo_workflow.py close-session --message "docs: tighten workflow wording"
```

7. Publish the landed local `main` commit for review:

```bash
git push origin HEAD:refs/heads/review/<slug>
```

Open a PR from `review/<slug>` to `main`.

8. After the PR is merged, reconcile local `main` to the protected org branch:

```bash
python scripts/repo_workflow.py sync-main --adopt-origin
```

9. Run the canonical repo verification command any time you want a clean-tree check without closing the session:

```bash
python scripts/repo_workflow.py check
```

`finalize` still exists for intentional review/manual branch work, but it is not the normal path. Managed session branches created by `start-session` must use `close-session`; `finalize` is only for explicit existing non-session review/manual branches. If a task explicitly requires staying on one of those branches, follow the manual-branch exception in `REPO_WORKFLOW.md`, keep implementation and verification on that same branch, and only reconcile elsewhere if the task owner explicitly says to; otherwise use `start-session` and `close-session`.

Scratch or exploratory work that is not ready for the canonical repo belongs in a disposable clone or an explicitly manual branch, not on canonical local `main`.

The managed-session workflow and the installed hooks will refuse commits or pushes if the canonical clone git identity no longer matches the repo-local `configure-clone` values.

## Release boundary

- Ordinary merged PRs do not bump the package version.
- Ordinary merged PRs stay under `CHANGELOG.md` `Unreleased`.
- Ordinary merged PRs do not create GitHub Releases.
- Only explicit release-prep work may bump the package version, move notes from `Unreleased` into a version section, update release-facing docs for changed public truth, and prepare the next public tag.
- Public release happens only when a tag `v<package-version>` is pushed from org `main`.
- Tag publication creates the PyPI release through Trusted Publishing and the matching GitHub Release from `CHANGELOG.md`.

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
- [ ] Release classification is explicit: ordinary change or release-prep.
- [ ] Tests added/updated and passing.
- [ ] `python scripts/repo_workflow.py check` passed.
- [ ] Work followed the `REPO_WORKFLOW.md` managed-session path or the explicit manual-branch `finalize` exception.
- [ ] Docs updated for user-visible changes.
- [ ] Package version unchanged for ordinary work, or release-prep surfaces updated intentionally.
- [ ] Validation commands and outcomes included for any performance/parity/reliability claim.
- [ ] `PHILOSOPHY_AUDIT` included in PR summary.

## Fastest way to help

- Reproduce and minimize an open issue.
- Add a failing regression test first.
- Submit the smallest patch that fixes it.
- For repo-map changes, attach baseline vs enabled artifacts and top-file relevance notes.
