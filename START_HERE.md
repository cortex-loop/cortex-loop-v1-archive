# Start Here

This is the shortest truthful path from a live package install to a working
Cortex setup.

Install, update, uninstall, and live proof details live in
[docs/INSTALL.md](docs/INSTALL.md).
If you want the guided evaluator packet rather than the bare command path, use
[docs/ALPHA_TESTER_ONBOARDING.md](docs/ALPHA_TESTER_ONBOARDING.md).

## 1) Install Cortex

```bash
pipx install cortex-loop
```

This installs the Cortex CLI once for your user account.

Expected: `cortex --version` prints a version string.

Supported advanced alternative:

```bash
uv tool install cortex-loop
```

If the shell says `pipx: command not found` and `uv: command not found`,
install one of those tool surfaces first, then return here.

## 2) Move into the project you want to govern

Run the remaining commands inside the project directory you want Cortex to
govern.

## 3) Initialize project-local state and runtime in one command

```bash
cortex init --profile claude
```

Expected files:
- `cortex.toml`
- `.cortex/cortex.db`
- `tests/invariants/example_invariant_test.py`
- `.claude/settings.json`
- `.claude/CLAUDE.md`

If you accidentally run `cortex init` from a general-purpose directory such as
your home folder or `Documents`, Cortex now refuses unless you pass
`--allow-nonproject-root`.

Expected: runtime profile files are written and `[runtime].adapter` is set in
`cortex.toml`.

Current runtime posture:
- `claude` is the strongest current runtime path.
- `gemini` is shipped with one named operational watchlist: blocked malformed stops can leave Gemini CLI resident until operator termination.
- `openai` remains experimental until positive strict close is stable on the latest stable surface.

Status labels:
- `Shipped`: live-proven on the shared harness; remaining caveats are non-critical.
- `Shipped with watchlist`: live-proven, but one named runtime quirk still creates real operator risk.
- `Experimental`: several important paths are proven, but one boundary-critical guarantee remains unproven or unstable.

Full status and evidence:
- [docs/ADAPTERS.md](docs/ADAPTERS.md)
- [docs/ADAPTER_VALIDATION.md](docs/ADAPTER_VALIDATION.md)

## 4) Run the first check

```bash
cortex check
```

`cortex init --profile claude` defaults to the trusted-local baseline. That
means the first check runs invariants on this machine, inside the current
project, without Docker.

If you want the stricter local container path instead, initialize with:

```bash
cortex init --baseline untrusted-container --profile claude
```

Then make sure `docker` is on `PATH`.

Reference:
- [docs/SECURE_DEFAULTS.md](docs/SECURE_DEFAULTS.md)

Expected truthful pass signal once the chosen baseline is satisfied:
`Missing / Errors: (none)`.

If `cortex check` says the runtime CLI is missing, install or sign in to that
runtime and rerun it. If it warns that your Python project is using the Cortex
CLI fallback test runner, activate the project's own environment or set
`[invariants].pytest_bin`.

Need a different runtime later?

- `cortex runtime install --profile gemini`
- `cortex runtime install --profile openai`

## 5) Optional smoke call

```bash
printf '{"session_id":"demo-session","objective":"verify hook path"}' | cortex hook session-start
```

Expected: JSON response with the same `session_id` and a session-start report payload.

## 6) Read next

- [ARCHITECTURE.md](ARCHITECTURE.md)
- [docs/README.md](docs/README.md)
- [docs/ADAPTERS.md](docs/ADAPTERS.md)

If you are maintaining Cortex itself from a source checkout rather than
installing the published package into another project, continue with
[CONTRIBUTING.md](CONTRIBUTING.md).
