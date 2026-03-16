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

Expected: `cortex --version` prints a version string.

Supported advanced alternative:

```bash
uv tool install cortex-loop
```

If the shell says `pipx: command not found` and `uv: command not found`,
install one of those tool surfaces first, then return here.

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

OpenAI Codex App Server assisted (`Experimental`):

```bash
cortex runtime install --profile openai-assisted
```

Expected: runtime profile files are written and `[runtime].adapter` is set in `cortex.toml`.

Current runtime posture:
- `claude` is the strongest current runtime path.
- `gemini` is shipped with one named operational watchlist: blocked malformed stops can leave Gemini CLI resident until operator termination.
- `openai` remains the honest experimental native surface until positive strict close is stable on the latest stable surface.
- `openai-assisted` is the current explicit bounded assisted mode on OpenAI: session-start context with a short kernel-owned completion preview, one short evidence-expectation line, and one kernel-derived corrective turn aimed at the unresolved completion gap, without repeated runtime retries. A current shared-harness pair now exists, but the lane remains supplemental-only rather than native-substitutive proof.

Current product-proof boundary:
- Cortex is strong on truthful completion boundaries.
- The repo still truthfully withholds a net-positive product claim over the raw model.

This install path now points at the final archival v1 package line:
`cortex-loop 0.1.0a2`.

Status labels:
- `Shipped`: live-proven on the shared harness; remaining caveats are non-critical.
- `Shipped with watchlist`: live-proven, but one named runtime quirk still creates real operator risk.
- `Experimental`: several important paths are proven, but one boundary-critical guarantee remains unproven or unstable.

Full status and evidence:
- [docs/ADAPTERS.md](docs/ADAPTERS.md)
- [docs/ADAPTER_VALIDATION.md](docs/ADAPTER_VALIDATION.md)

## 4) Choose validation baseline

For a trusted local repository without Docker, first add `pytest` to the tool
surface:

- `pipx inject cortex-loop pytest`
- `uv tool install --with pytest cortex-loop`

Then switch `cortex.toml` to the trusted-host baseline by changing these
existing values:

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

If you are maintaining Cortex itself from a source checkout rather than
installing the published package into another project, continue with
[CONTRIBUTING.md](CONTRIBUTING.md).
