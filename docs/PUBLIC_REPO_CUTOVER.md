# Public Repo Cutover

This file is the exact cutover sequence for moving Cortex from the current
private-history working repo into a new public GitHub repository with no prior
history.

Use this file only for the public-home cutover. It is not a generic release
process and it is not a replacement for [LAUNCH_PLAN.md](LAUNCH_PLAN.md),
[INSTALL.md](INSTALL.md), or [REPO_WORKFLOW.md](../REPO_WORKFLOW.md).

## Purpose

The goal is narrow:

- keep the current full-history repo as a private archive
- create a brand-new public repo from the already-sanitized current tree
- preserve product truth while removing old history exposure
- finalize GitHub repo identity before PyPI publication

This cutover exists because the remaining public-privacy risk is no longer in
the current tracked tree. It is in the old git history and the still-personal
repo home.

## Preconditions

Do not start this cutover until all of the following are true:

- the source repo working tree is clean
- launch authority is current in `docs/LAUNCH_PLAN.md`
- install authority is current in `docs/INSTALL.md`
- current tracked files have passed the repo hygiene and privacy checks
- you have decided whether the first package release is:
  - `0.1.0` as a final release line, or
  - a true pre-release such as `0.1.0a1`

Do not use this cutover to hide unresolved product truth.

Default recommendation for the current repo state:

- use `0.1.0a1` for the first public package release

Reason:

- Cortex is still described throughout the active docs as an alpha product
- the package has not yet been published on PyPI
- install Phase 2 is not yet complete
- runtime support is intentionally asymmetric, with OpenAI still experimental

If that truth changes before public publication, update this recommendation and
the active package metadata together.

## Target State

After cutover, all of the following should be true:

- the old repo remains private as the historical archive
- the new repo lives under the final GitHub organization
- the new public repo starts from one clean initial commit
- package metadata and support links point at the new repo home
- GitHub release controls are hardened on the new repo
- PyPI Trusted Publishing is configured from the new repo identity
- Phase 2 live install proof can proceed without further repo-home churn

## Phase 1. Freeze The Archive

Keep the current repository as the private archive of record.

Requirements:

- do not make the old full-history repo public
- do not transfer the old repo into the public org as the launch repo
- keep at least one local or private remote backup before the new public seed

Minimum backup options:

- private GitHub repo
- local bare mirror
- encrypted disk/archive copy

## Phase 2. Create The Public Home

1. Create the final GitHub organization.
2. Create a brand-new empty repository in that organization.
3. Do not import history from the current repo.
4. Do not enable PyPI publishing yet.

Recommended repo naming:

- org: the final long-term Cortex org
- repo: `cortex-loop`

## Phase 3. Seed A New Repo With No History

From the sanitized source repo, create a clean export without `.git/`:

```bash
mkdir -p /tmp/cortex-loop-public-seed
git archive --format=tar HEAD | tar -xf - -C /tmp/cortex-loop-public-seed
```

Or copy the current tracked tree into a fresh directory without carrying local
state:

```bash
mkdir -p /tmp/cortex-loop-public
rsync -a \
  --exclude '.git' \
  --exclude '.venv' \
  --exclude '.cortex' \
  --exclude 'dist' \
  --exclude 'build' \
  --exclude '*.egg-info' \
  /path/to/current/cortex-loop/ /tmp/cortex-loop-public/
```

Then initialize the new public repo:

```bash
cd /tmp/cortex-loop-public
git init -b main
git remote add origin git@github.com:<org>/cortex-loop.git
git config user.name "<pen-name>"
git config user.email "<github-noreply-or-pen-name-email>"
git add .
git commit -m "repo: initial public snapshot"
git push -u origin main
```

Rules:

- use a pen-name or GitHub noreply identity for the first public commit
- do not reuse a personal email address
- do not copy local caches, local build outputs, or local runtime state

## Phase 4. Update Repo Identity In The New Public Repo

Once the new public repo exists, update the repo-home surfaces that were left
pointing at the old private repo on purpose:

- `pyproject.toml`
- `.github/CODEOWNERS`
- `.github/ISSUE_TEMPLATE/config.yml`

Expected changes:

- package URLs point at `https://github.com/<org>/cortex-loop`
- `CODEOWNERS` points at the org-maintained owner or team
- issue-template links point at the new repo's advisories and discussions

Then run:

```bash
python3 -m pytest -q tests/test_docs_hygiene.py tests/test_repo_hygiene.py
python3 -m pytest -q
python3 scripts/repo_workflow.py check
```

## Phase 5. Harden The New GitHub Repo

Before PyPI publication, enable the release controls required by
[INSTALL.md](INSTALL.md) and [SECURITY.md](../SECURITY.md):

- protect `main`
- require CI before merge
- require linear history
- auto-delete merged branches
- secret scanning enabled
- push protection enabled
- MFA required for privileged maintainers
- workflow permissions read-only by default

Also create any environments needed for gated release jobs before publication.

## Phase 6. Configure Trusted Publishing

Public package publication must use GitHub OIDC Trusted Publishing.

Requirements:

- use `.github/workflows/publish.yml`
- keep default workflow permissions read-only
- grant `id-token: write` only to the publish job
- do not configure a long-lived PyPI API token as the primary path

Sequence:

1. Create the pending Trusted Publisher on PyPI using the new org/repo identity.
2. Confirm the workflow, environment, and tag policy match that identity.
3. Publish only after the new repo home and release controls are stable.

## Phase 7. Finish Phase 2 Install Proof

After the package is live on PyPI, run the exact public install proof:

```bash
pipx install cortex-loop
pipx upgrade cortex-loop
pipx uninstall cortex-loop
uv tool install cortex-loop
uv tool upgrade cortex-loop
uv tool uninstall cortex-loop
cortex --version
cortex-loop --version
cortex init
cortex runtime install --profile claude
cortex check
```

Then update:

- `docs/INSTALL.md` with verified version and date
- `README.md`
- `START_HERE.md`

Only after that proof exists should the first-contact docs flip to the public
`pipx`-first posture.

## Cutover Refusals

Do not do any of the following:

- do not publish the old full-history repo
- do not rewrite the current private repo unless you explicitly want to
  preserve only one line of history
- do not transfer the old repo into the org as the public launch repo if the
  goal is a clean no-history public start
- do not document or rely on long-lived PyPI API tokens
- do not flip first-contact install docs before live package proof exists
- do not treat Homebrew as part of this cutover

## Completion Gate

The cutover is complete only when:

- the public repo has one clean post-seed history line
- the old repo remains private
- the new repo identity is reflected in package/support metadata
- GitHub release controls are hardened
- PyPI Trusted Publishing is configured from the final repo identity
- live `pipx` and `uv tool` proof has passed
- first-contact docs tell the same install story as the live package surface
