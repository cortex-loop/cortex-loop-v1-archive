# Repo Workflow

This file is the maintainer workflow contract for this repository.
It governs how humans and AI agents should work in the canonical org repo, how
they should leave the repo after each work session, and where public releases
actually come from.

## Canonical Repo Home

Active development and public releases belong in:

- `github.com/cortex-loop/cortex-loop`

The personal `howaeri/cortex-loop` repo is private archive-only context.

Recommended local setup:

- use a fresh local clone of `github.com/cortex-loop/cortex-loop`

Fallback for reusing an old private-history clone:

```bash
git remote rename origin archive-howaeri
git remote add origin git@github.com:cortex-loop/cortex-loop.git
git fetch origin
git branch --set-upstream-to=origin/main main
python scripts/repo_workflow.py sync-main --adopt-origin
```

Use the fallback only from a clean tree and only if you understand that local
unpublished `main` history may be discarded by `--adopt-origin`.

## Goal

Managed sessions must end in one of these states:

- clean `main` with no tracked changes
- clean `main` with a verified local commit landed from a managed session branch

`main` is the resting state of the repository.

Intentional review/manual branch work is the narrow exception:

- clean non-session branch with a verified local commit finalized for manual merge
- no `start-session` / `close-session` used in that chat
- the exception is chosen explicitly up front because the task requires staying on that branch

## Branch model

- `main` is the releasable branch and the default resting branch.
- Active work happens on fresh managed session branches created by `start-session`.
- `close-session` verifies the work, lands it onto local `main`, and deletes the session branch.
- Historical local branch lines are preserved with annotated `archive/*` tags, not lingering working branches.

Managed session branch format:

- `codex/<YYYYMMDD-HHMMSS>-<slug>`
- `claude/<YYYYMMDD-HHMMSS>-<slug>`
- `maint/<YYYYMMDD-HHMMSS>-<slug>`

Temporary remote PR publication branches:

- `review/<slug>`

These are not managed session branches. They exist only to carry a landed local
`main` commit through org PR review and CI.

## Canonical commands

Install local hooks once per clone:

```bash
python scripts/repo_workflow.py install-hooks
```

Configure the repo-local public-safe git author identity once per canonical
clone:

```bash
python scripts/repo_workflow.py configure-clone --name "<public-name>" --email "<public-email>"
```

Use a public-safe identity here, usually your GitHub noreply email rather than
private or employer email.

For the canonical maintainer setup in this workspace, use:

```bash
python scripts/repo_workflow.py configure-clone --name "howaeri" --email "32343362+howaeri@users.noreply.github.com"
```

Do not use `erika504` or a private/employer email for public Cortex work.

Start a fresh managed work session from clean `main`:

```bash
python scripts/repo_workflow.py start-session --agent codex --slug task-name
```

Reconcile local `main` with the protected org branch:

```bash
python scripts/repo_workflow.py sync-main
```

Adopt `origin/main` after a merged PR rewrites or supersedes local landed
history:

```bash
python scripts/repo_workflow.py sync-main --adopt-origin
```

Run the full repo verification contract on a clean tree:

```bash
python scripts/repo_workflow.py check
```

`check --phase test-lint` still runs the runtime latency regression suite, but
that suite is advisory rather than blocking because its subprocess and host
envelope is intentionally tracked as host-sensitive evidence, not as a hard
workflow gate for unrelated kernel slices.

Close a work session and return the repo to clean `main`:

```bash
python scripts/repo_workflow.py close-session --message "docs: tighten workflow wording"
```

## Session workflow

1. Start from clean `main` that matches `origin/main`.
2. If this is a new canonical clone, run `python scripts/repo_workflow.py configure-clone --name "<public-name>" --email "<public-email>"` once.
3. If needed, run `python scripts/repo_workflow.py sync-main`.
4. Run `python scripts/repo_workflow.py start-session --agent <codex|claude|maint> [--slug <text>]`.
5. Do the work on the managed session branch.
6. End the session with `python scripts/repo_workflow.py close-session --message "<scope>: <end-state summary>"`.
7. After `close-session` succeeds, the repo is back on clean local `main` and the session branch is gone.
8. Push the landed local `main` commit to a temporary review branch, open the PR, then reconcile local `main` with `python scripts/repo_workflow.py sync-main --adopt-origin` after the PR merges.

`start-session` rules:

- Always creates a fresh managed session branch.
- Refuses unless `origin` points at `github.com/cortex-loop/cortex-loop`.
- Refuses unless the canonical clone has an explicit repo-local public-safe git author identity configured with `configure-clone`.
- Refuses unless local `main` tracks `origin/main` and exactly matches it.
- If run on `main`, it creates the new branch immediately.
- If run on an already-merged managed session branch, it deletes that old branch and creates a fresh one.
- If run on a dirty tree or an unmerged branch, it refuses and tells you to reconcile manually.

If you accidentally edit `main` before starting a managed session:

- If the edit should be discarded, restore the tracked changes, run `python scripts/repo_workflow.py sync-main`, and then start the session normally.
- If the edit should be kept, do not continue on dirty `main`. Immediately move the work to an explicit manual branch, for example:

```bash
git switch -c maint/manual-task-name
python scripts/repo_workflow.py finalize --message "docs: preserve manual branch work"
```

- Use that manual-branch path only for the already-started accidental work. The next normal task should start from clean synced `main` with `start-session`.

`sync-main` rules:

- Requires a clean tree and canonical `origin`.
- Fetches `origin` before comparing refs.
- If local `main` is already synced, prints a no-op result.
- If local `main` is behind only, fast-forwards it to `origin/main`.
- If local `main` is ahead or diverged, refuses and tells you to either publish the landed commit under a review branch or run `python scripts/repo_workflow.py sync-main --adopt-origin` only after a merged PR or deliberate abandonment.
- `--adopt-origin` is the explicit repair path for local landed history after merge. It resets local `main` to `origin/main` and should be used only on a clean tree.

`close-session` rules:

- If the session branch is empty, it switches to `main`, deletes the branch, and prints `no-op clean tree`.
- If tracked files changed, it runs cleanup, verification, creates the commit, fast-forwards local `main`, deletes the branch, and prints the landed commit hash.
- Refuses if the current git author identity no longer matches the repo-local public-safe identity configured for the canonical clone.
- If `main` moved and a fast-forward is no longer possible, it switches back to the session branch and refuses deletion.
- After a successful close, local `main` is intentionally ahead of `origin/main` until you publish the review branch or deliberately abandon that landed local history.

`finalize` remains available as the manual branch closeout command:

```bash
python scripts/repo_workflow.py finalize --message "docs: manual branch closeout"
```

Use it only when you are intentionally working on an existing non-session branch and plan to merge manually.
Managed session branches created by `start-session` must use `close-session`. `finalize` refuses managed session branches and is only for explicit non-session review/manual branches.

Intentional review/manual branch workflow:

1. Confirm the task explicitly requires staying on the current non-session branch.
2. Do not run `start-session`.
3. Do the work on that branch.
4. End with `python scripts/repo_workflow.py finalize --message "<scope>: <end-state summary>"`.
5. Report that the branch remains in place for manual merge/reconciliation.
6. Keep implementation, verification, and handoff on that same branch unless the task owner explicitly approves branch reconciliation; same-task work that lands on another branch is unreconciled drift until it is moved back or the branch binding is explicitly changed.

For AI agents:

- If the clone `origin` is not the canonical org repo, stop immediately unless the task explicitly targets archive recovery or historical reference.
- If the canonical clone public identity is not configured or does not match the repo-local `configure-clone` values, stop immediately and fix that before editing.
- In this maintainer workspace, the expected public identity is `howaeri <32343362+howaeri@users.noreply.github.com>`.
- Before the first repo-editing step of a chat, make sure local `main` is reconciled with `origin/main`.
- At the first repo-editing step of a chat, if `HEAD` is `main` and local `main` matches `origin/main`, run `start-session --agent codex`.
- If tracked edits already exist on `main`, do not keep working there. Either discard them and restart from synced `main`, or move them immediately to an explicit manual branch and use `finalize`.
- If `HEAD` is not `main` and not a managed branch created for the current chat, say so immediately and reconcile before editing unless the task explicitly requires staying on that existing non-session review/manual branch.
- If the task explicitly requires that existing non-session branch, do not run `start-session` or `close-session`; use `python scripts/repo_workflow.py finalize --message "<scope>: <end-state summary>"` and leave the branch in place for manual merge.
- If the task is explicitly bound to an existing non-session branch, keep implementation, verification, and handoff on that same branch unless the user explicitly approves branch reconciliation. Treat same-task work that lands on another branch as unreconciled drift until it is moved back or the branch binding is explicitly changed.
- Before final handoff on a managed session branch, run `close-session`.
- Do not bump versions, move `CHANGELOG.md` release headings, or create tags unless the task explicitly says release-prep or release.
- Final handoff must report the ending branch, commit hash or `no commit`, verification summary, and `PHILOSOPHY_AUDIT`.
- If the change should land publicly, also report the landed local commit, whether a review branch was pushed, the PR URL if one exists, and whether local `main` was resynced after merge.
- Never end a managed repo-editing session on a lingering session branch.

## Commit message contract

Commit subject format:

`<scope>: <end-state summary>`

Allowed scopes:

- `repo`
- `docs`
- `kernel`
- `adapter`
- `pack`
- `eval`
- `tests`
- `build`
- `release`

Reject process-noise and transitional narration in commit subjects:

- `scrubbed`
- `final polish`
- `quick fix`
- `temp`
- `WIP`
- `public-ready`

## Allowed local ignored roots

Only these ignored roots are allowed to persist between sessions:

- `.venv/`
- `.cortex/`

Everything else ignored by the repo should be treated as transient and removable:

- `dist/`
- `build/`
- `*.egg-info/`
- `.pytest_cache/`
- `.ruff_cache/`
- `__pycache__/`
- `*.pyc`
- `.DS_Store`
- study result directories under `eval/study/results/` and `eval/study/mini_openai_ab/results/`

## Remote publication

`close-session` lands work onto local `main`. Remote publication in the
canonical org repo is separate and PR-based:

- Push the landed local `main` commit under a temporary remote review branch name, for example:

```bash
git push origin HEAD:refs/heads/review/<slug>
```

- Open the PR from `review/<slug>` to `main`.
- After the PR merges, run `python scripts/repo_workflow.py sync-main --adopt-origin`.
- Do not keep extra local working branches around just to satisfy remote PR mechanics.

## PyPI publication

Public package publication must use GitHub OIDC Trusted Publishing.

- Build artifacts in GitHub Actions.
- Publish via `.github/workflows/publish.yml`.
- Create the GitHub Release from the matching `CHANGELOG.md` version section in the same tag-triggered workflow.
- Keep default workflow permissions read-only.
- Grant `id-token: write` only to the publish job.
- Do not use or document long-lived PyPI API tokens as the primary path.

## Release boundary

Ordinary development and public release are intentionally different events.

- Ordinary merged PRs do not bump the package version.
- Ordinary merged PRs stay under `CHANGELOG.md` `Unreleased`.
- Ordinary merged PRs do not create GitHub Releases.
- Only explicit release-prep work may:
  - bump the package version
  - move notes from `Unreleased` into a version heading
  - update release-facing docs for changed public truth
  - prepare the next public tag

Public release path:

1. Land the release-prep change on org `main`.
2. Tag `v<package-version>` from org `main`.
3. Let `.github/workflows/publish.yml` publish to PyPI through Trusted Publishing.
4. Let the same workflow create the GitHub Release from the matching `CHANGELOG.md` section.

## Branch pruning rule

- Managed session branches should disappear automatically through `close-session`.
- Do not keep stale local working branches once their work has landed or been archived.
- Preserve historical provenance with annotated `archive/*` tags plus archive notes, not extra local branches.

## Recommended local helpers

The repo cannot detect chat boundaries by itself. For zero-thought local start commands, define user-local launchers outside git:

```bash
export REPO_ROOT=/path/to/cortex-loop

cortex-codex-start() {
  cd "$REPO_ROOT" || return 1
  python scripts/repo_workflow.py start-session --agent codex
}

cortex-claude-start() {
  cd "$REPO_ROOT" || return 1
  python scripts/repo_workflow.py start-session --agent claude
}
```

These helpers are local-only. Do not commit personal launcher scripts or absolute paths.

## GitHub settings

Repo admin settings should match this contract:

- protect `main`
- require CI before merge
- require linear history
- block direct pushes to `main`
- protect `v*` release tags
- auto-delete merged branches
- enable secret scanning and push protection
- require MFA for privileged maintainers
- keep workflow permissions read-only by default
- use environment-gated Trusted Publishing for PyPI release

Local canonical-clone setup should also match this contract:

- `python scripts/repo_workflow.py install-hooks`
- `python scripts/repo_workflow.py configure-clone --name "<public-name>" --email "<public-email>"`
- `git config user.name` and `git config user.email` should match the configured public-safe identity
- for the canonical maintainer setup on this machine, that identity is `howaeri <32343362+howaeri@users.noreply.github.com>`
