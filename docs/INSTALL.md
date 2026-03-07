# Install

This file is the active install authority for Cortex.

It owns the live package-publication truth, the promoted public install
posture, update and uninstall commands, and the install proof record.

## Current Package Availability

As of 2026-03-07, `cortex-loop 0.1.0a1` is published on PyPI.

Current checks:

- `python3 -m pip index versions --pre cortex-loop` returns `0.1.0a1`
- `https://pypi.org/project/cortex-loop/0.1.0a1/` resolves to the live project page

`README.md` and `START_HERE.md` now promote the public install path.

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

`pipx install cortex-loop` or `uv tool install cortex-loop` installs the Cortex
CLI once for your user account. It does not write anything into the current
project yet.

First-run path in a project you trust on this machine:

```bash
cd my-project
cortex init --profile claude
cortex check
```

`cortex init --profile claude` writes only inside that project root, sets the
trusted-local baseline, and wires the strongest current runtime in one command.

If you want the stricter local container path instead:

```bash
cortex init --baseline untrusted-container --profile claude
```

Then ensure `docker` is on `PATH`.

Runtime prerequisites still matter:

- Claude Code: `claude` or `claude-code` should be installed and signed in
- Gemini CLI: `gemini` should be installed and signed in
- OpenAI Codex App Server: the bridge/runtime surface should be installed and reachable

If `cortex check` warns that your Python project is falling back to the Cortex
CLI's own test environment, activate the project's real environment or set
`[invariants].pytest_bin`.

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
  `cortex init --profile claude`, `cortex check`, and uninstall cleanup.
- Live-index proof: complete on 2026-03-07 for `cortex-loop 0.1.0a1`.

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
