# Install

This file is the active install authority for Cortex.

It owns the current package-publication truth, the staged public install
posture, update and uninstall commands, and the proof gate for flipping the
first-contact docs.

## Current Package Availability

As of 2026-03-07, `cortex-loop` is not yet published on PyPI.

Current checks:

- `python3 -m pip index versions cortex-loop` returns no matching distribution
- `https://pypi.org/simple/cortex-loop/` returns `404`

That means the public default does not flip yet. `README.md` and
`START_HERE.md` should stay on truthful repo or source paths until live package
publication is proven.

The public flip also stays blocked until the release surface is finalized:

- the GitHub repo home is final
- the release workflow uses GitHub OIDC Trusted Publishing
- the publish lane is configured from that final repo identity

The exact no-history org cutover sequence for that repo-home finalization lives
in [PUBLIC_REPO_CUTOVER.md](PUBLIC_REPO_CUTOVER.md).

## Current Truthful Repo Evaluation Path

From a repo checkout:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install . pytest
cortex init
cortex runtime install --profile claude
```

Before `cortex check`, choose the baseline that matches the repository:

- Trusted local repo: set `project.trust_profile = "trusted"` and
  `invariants.execution_mode = "host"` in `cortex.toml`.
- Untrusted or container baseline: keep the defaults and ensure `docker` is on
  `PATH`.

Then run:

```bash
cortex check
```

References:

- [../START_HERE.md](../START_HERE.md)
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)

## Public Install Posture After Publication Proof

Cortex flips to this public posture only after live PyPI publication is proven.

Default path:

```bash
pipx install cortex-loop
pipx upgrade cortex-loop
pipx uninstall cortex-loop
```

Supported advanced alternative:

```bash
uv tool install cortex-loop
uv tool upgrade cortex-loop
uv tool uninstall cortex-loop
```

Advanced or manual paths:

- raw `pip install`
- source checkout installs for maintainers or local evaluation

For a trusted-host `cortex check` without Docker on the promoted tool surfaces:

- `pipx inject cortex-loop pytest`
- `uv tool install --with pytest cortex-loop`

## PATH Troubleshooting

- If `pipx` installs but the shell cannot find `cortex`, run
  `pipx ensurepath`.
- If `uv tool` installs but the shell cannot find `cortex`, run
  `uv tool update-shell`.

## Proof Status

- Local-artifact proof: complete. [../tests/test_install_surfaces.py](../tests/test_install_surfaces.py)
  builds a local wheel, proves `pipx` and `uv tool` installs in isolated tool
  directories, validates `cortex --version`, `cortex-loop --version`,
  `cortex init`, `cortex runtime install --profile claude`, trusted-host
  `cortex check`, and uninstall cleanup.
- Live-index proof: pending. The public default does not flip until
  `pipx install cortex-loop` and `uv tool install cortex-loop` both succeed
  against the live index and are recorded here with version and date.

## Publication Gate Requirements

Before the public install path flips, all of the following must be true:

- GitHub repo home is final. If Cortex is moving into an organization, complete
  the transfer before configuring PyPI publication.
- GitHub release controls are hardened:
  - protected `main`
  - CI required before merge
  - linear history
  - auto-delete merged branches
  - secret scanning and push protection enabled
  - MFA required for privileged maintainers
- PyPI publication runs through `.github/workflows/publish.yml` using GitHub
  OIDC Trusted Publishing.
- Workflow permissions stay least-privilege:
  - read-only defaults for CI/build jobs
  - `id-token: write` only on the publish job
- No long-lived PyPI API token path is documented or used.

## Tier 2 Gate

When PyPI publication exists, record:

- verified package version
- verification date
- exact live commands run

Until then, this file is the staging authority, not a release claim.
