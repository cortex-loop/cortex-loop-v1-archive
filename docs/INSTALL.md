# Install

This file is the active install authority for Cortex.

It owns the live package-publication truth, the promoted public install
posture, update and uninstall commands, and the install proof record.

## Current Package Availability

As of 2026-03-16, `cortex-loop 0.1.0a2` is the published final archival v1 release on PyPI.

Current checks:

- `python3 -m pip index versions --pre cortex-loop` returns `0.1.0a2`
- `https://pypi.org/project/cortex-loop/0.1.0a2/` resolves to the live project page

`README.md` and `START_HERE.md` now promote the public install path.
This package version is the frozen v1 archive point for the enforcement-layer line, not an earned product-proof win over raw models.

## Public Install Posture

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

Before `cortex check`, choose the baseline that matches the repository:

- Trusted local repo: set `project.trust_profile = "trusted"` and
  `invariants.execution_mode = "host"` in `cortex.toml`.
- Untrusted or container baseline: keep the defaults and ensure `docker` is on
  `PATH`.

Then run:

```bash
cortex check
```

Supported runtime profiles after `cortex init`:

- `claude`: strongest current runtime and the default public evaluation path
- `gemini`: shipped with one named operational watchlist
- `openai`: experimental native App Server surface
- `openai-assisted`: experimental bounded assisted OpenAI surface with session-start context, short kernel-owned completion preview, one short evidence-expectation line, and one kernel-derived corrective pass aimed at the unresolved completion gap, plus one current shared-harness pair that remains supplemental-only rather than native-substitutive proof

Source-checkout maintainer path:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install . pytest
```

## PATH Troubleshooting

- If the shell says `pipx: command not found` and `uv: command not found`,
  neither tool surface is installed yet. Install one first, then retry the
  commands above.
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
- Live-index proof: complete on 2026-03-16 for `cortex-loop 0.1.0a2`.
  Verified commands:
  - `pipx install cortex-loop`
  - `pipx inject cortex-loop pytest`
  - `cortex --version`
  - `cortex-loop --version`
  - `cortex init`
  - `cortex runtime install --profile claude`
  - trusted-host `cortex check`
  - `pipx upgrade cortex-loop`
  - `pipx uninstall cortex-loop`
  - `uv tool install cortex-loop`
  - `uv tool install --with pytest cortex-loop`
  - `uv tool upgrade cortex-loop`
  - `uv tool uninstall cortex-loop`

## Final V1 Archive Note

`cortex-loop 0.1.0a2` is the final archival v1 enforcement-layer release.
It preserves the current March 16 repo truth:

- Phase 8 remains `blocked`
- Phase 9 is `landed`
- Phase 10 remains `blocked`
- the product claim remains `withheld_not_yet_earned`

## Release Controls In Force

The current release surface is:

- GitHub repo home finalized at `cortex-loop/cortex-loop`
- GitHub release controls are hardened:
  - protected `main`
  - CI required before merge
  - linear history
  - auto-delete merged branches
  - secret scanning and push protection enabled
  - MFA required for privileged maintainers
- PyPI publication runs through `.github/workflows/publish.yml` using GitHub
  OIDC Trusted Publishing.
- Tag publication also creates the GitHub Release from the matching
  `CHANGELOG.md` version section.
- Workflow permissions stay least-privilege:
  - read-only defaults for CI/build jobs
  - `id-token: write` only on the publish job
  - `contents: write` only on the release-creation job
- No long-lived PyPI API token path is documented or used.
