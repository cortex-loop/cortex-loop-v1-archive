# Start Here

This is the shortest truthful path from a repo checkout to a working Cortex
installation while the public package is not yet live on PyPI.

The staged public install posture and publication gate live in
[docs/INSTALL.md](docs/INSTALL.md).

## 1) Install from this repo checkout

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install . pytest
```

Expected: `cortex --version` prints a version string.

## 2) Initialize project-local state

Run in the project directory you want to govern:

```bash
cortex init
```

Expected files:
- `cortex.toml`
- `.cortex/cortex.db`
- `tests/invariants/example_invariant_test.py`

## 3) Install one runtime profile

If you are evaluating Cortex for the first time, start with Claude Code:

```bash
cortex runtime install --profile claude
```

Other runtime surfaces:

Gemini CLI (`Shipped with watchlist`):

```bash
cortex runtime install --profile gemini
```

OpenAI Codex App Server (`Experimental`):

```bash
cortex runtime install --profile openai
```

Expected: runtime profile files are written and `[runtime].adapter` is set in `cortex.toml`.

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

## 4) Choose validation baseline

For a trusted local repository without Docker, switch `cortex.toml` to the
trusted-host baseline by changing these existing values:

- `trust_profile = "untrusted"` -> `trust_profile = "trusted"`
- `execution_mode = "container"` -> `execution_mode = "host"`

For an untrusted or container baseline, keep the defaults and ensure `docker`
is on `PATH`.

Reference:
- [docs/SECURE_DEFAULTS.md](docs/SECURE_DEFAULTS.md)

## 5) Validate enforcement wiring

```bash
cortex check
```

Expected truthful pass signal once the chosen baseline is satisfied:
`Missing / Errors: (none)`.

If you keep the default untrusted/container baseline without Docker,
`cortex check` should fail truthfully until the container engine is available.

## 6) Optional smoke call

```bash
printf '{"session_id":"demo-session","objective":"verify hook path"}' | cortex hook session-start
```

Expected: JSON response with the same `session_id` and a session-start report payload.

## 7) Read next

- [ARCHITECTURE.md](ARCHITECTURE.md)
- [docs/README.md](docs/README.md)
- [docs/ADAPTERS.md](docs/ADAPTERS.md)

If you are maintaining Cortex itself rather than installing it into another project, continue with [CONTRIBUTING.md](CONTRIBUTING.md).
