# Repo Workflow

This file is the maintainer workflow contract for this repository.
It governs how humans and AI agents should leave the repo after each work session.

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

## Canonical commands

Install local hooks once per clone:

```bash
python scripts/repo_workflow.py install-hooks
```

Start a fresh managed work session from clean `main`:

```bash
python scripts/repo_workflow.py start-session --agent codex --slug task-name
```

Run the full repo verification contract on a clean tree:

```bash
python scripts/repo_workflow.py check
```

Close a work session and return the repo to clean `main`:

```bash
python scripts/repo_workflow.py close-session --message "docs: tighten workflow wording"
```

## Session workflow

1. Start from clean `main`.
2. Run `python scripts/repo_workflow.py start-session --agent <codex|claude|maint> [--slug <text>]`.
3. Do the work on the managed session branch.
4. End the session with `python scripts/repo_workflow.py close-session --message "<scope>: <end-state summary>"`.
5. After `close-session` succeeds, the repo is back on clean `main` and the session branch is gone.

`start-session` rules:

- Always creates a fresh managed session branch.
- If run on `main`, it creates the new branch immediately.
- If run on an already-merged managed session branch, it deletes that old branch and creates a fresh one.
- If run on a dirty tree or an unmerged branch, it refuses and tells you to reconcile manually.

`close-session` rules:

- If the session branch is empty, it switches to `main`, deletes the branch, and prints `no-op clean tree`.
- If tracked files changed, it runs cleanup, verification, creates the commit, fast-forwards local `main`, deletes the branch, and prints the landed commit hash.
- If `main` moved and a fast-forward is no longer possible, it switches back to the session branch and refuses deletion.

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

For AI agents:

- At the first repo-editing step of a chat, if `HEAD` is `main`, run `start-session --agent codex`.
- If `HEAD` is not `main` and not a managed branch created for the current chat, say so immediately and reconcile before editing unless the task explicitly requires staying on that existing non-session review/manual branch.
- If the task explicitly requires that existing non-session branch, do not run `start-session` or `close-session`; use `python scripts/repo_workflow.py finalize --message "<scope>: <end-state summary>"` and leave the branch in place for manual merge.
- Before final handoff on a managed session branch, run `close-session`.
- Final handoff must report the ending branch, commit hash or `no commit`, verification summary, and `PHILOSOPHY_AUDIT`.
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

`close-session` lands work onto local `main`. Remote publication is separate:

- If the remote allows direct updates to `main`, publish local `main`.
- If the remote requires pull requests, publish the landed local `main` commit under a temporary remote branch name and open the PR from that remote branch.
- Do not keep extra local working branches around just to satisfy remote PR mechanics.

If the repository is moving from a personal account into an organization, finish
that transfer before configuring PyPI publication or GitHub-based package
publisher identity.

## PyPI publication

Public package publication must use GitHub OIDC Trusted Publishing.

- Build artifacts in GitHub Actions.
- Publish via `.github/workflows/publish.yml`.
- Keep default workflow permissions read-only.
- Grant `id-token: write` only to the publish job.
- Do not use or document long-lived PyPI API tokens as the primary path.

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
- auto-delete merged branches
- enable secret scanning and push protection
- require MFA for privileged maintainers
- keep workflow permissions read-only by default
- use environment-gated Trusted Publishing for PyPI release
