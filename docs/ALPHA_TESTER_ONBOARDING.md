# Alpha Tester Onboarding

This file is the active onboarding packet for early Cortex evaluators.

It is not a second install authority and it is not the maintainer workflow. Use
[INSTALL.md](INSTALL.md) for package truth, update/uninstall commands, and live
install proof. Use [../START_HERE.md](../START_HERE.md) for the shortest bare
command path.

## Outcome

By the end of this path, you should have:

- installed Cortex from PyPI
- initialized one project
- installed one runtime profile
- chosen a truthful validation baseline
- run one truthful `cortex check`

## Default Evaluation Path

1. Install Cortex

```bash
pipx install cortex-loop
```

Advanced alternative:

```bash
uv tool install cortex-loop
```

If the shell says `pipx: command not found` and `uv: command not found`,
install one of those tool surfaces first, then return to this path.

2. Move into the project you want to govern, then initialize Cortex and the
strongest current runtime in one command:

```bash
cortex init --profile claude
```

3. Run the first check:

```bash
cortex check
```

The default local path is `trusted-local`, so the first check runs on this
machine without Docker.

If you want the stricter local container path instead, initialize with:

```bash
cortex init --baseline untrusted-container --profile claude
```

Then make sure `docker` is on `PATH`.

4. If the check still needs attention:

- if the runtime CLI is missing, install or sign in to that runtime and rerun
  `cortex check`
- if a Python project warns that Cortex is using its own fallback test runner,
  activate the project's real environment or set `[invariants].pytest_bin`

## Runtime Choice

- `claude`: strongest current runtime and the default evaluation path
- `gemini`: shipped with one named operational watchlist
- `openai`: experimental until positive strict close is stable

Full runtime status and evidence:

- [ADAPTERS.md](ADAPTERS.md)
- [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md)

## What Next

After the first truthful `cortex check`, the next useful branch is:

1. choose a different runtime if you are evaluating runtime asymmetry
2. optionally add one relevant pack under `[packs].paths`
3. rerun `cortex check`

## If This Path Breaks

If the promoted install path, first-run path, runtime truth, trust boundary, or
pack onboarding path breaks in a reproducible way, use the public hardening
lane in [HARDENING_INTAKE.md](HARDENING_INTAKE.md).

## Authority Links

- package/install truth: [INSTALL.md](INSTALL.md)
- minimal first-run path: [../START_HERE.md](../START_HERE.md)
- trusted vs untrusted defaults: [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- trust boundary: [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)
- runtime truth: [ADAPTERS.md](ADAPTERS.md)
- pack policy and author path: [PACK_POLICY.md](PACK_POLICY.md)
- public `0.1` hardening intake: [HARDENING_INTAKE.md](HARDENING_INTAKE.md)
