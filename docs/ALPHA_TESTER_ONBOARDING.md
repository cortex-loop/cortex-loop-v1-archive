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

2. Initialize the project:

```bash
cortex init
```

3. Start with the strongest current runtime:

```bash
cortex runtime install --profile claude
```

4. Choose a validation baseline:

- trusted local repository without Docker:
  - `pipx inject cortex-loop pytest`
  - `uv tool install --with pytest cortex-loop`
  - switch `trust_profile = "trusted"` and `execution_mode = "host"` in
    `cortex.toml`
- untrusted or container baseline:
  - keep the defaults
  - ensure `docker` is on `PATH`

5. Run the check:

```bash
cortex check
```

Expected truthful pass signal once the chosen baseline is satisfied:
`Missing / Errors: (none)`.

## Runtime Choice

- `claude`: strongest current runtime and the default evaluation path
- `gemini`: shipped with one named operational watchlist
- `openai`: experimental until positive strict close is stable
- `openai-assisted`: explicit bounded assisted OpenAI lane with session-start context, short kernel-owned completion preview, one short evidence-expectation line, and one kernel-derived corrective pass aimed at the unresolved completion gap, plus one current shared-harness pair that still remains supplemental-only

Current product-proof boundary:
- Cortex is strong on truthful completion boundaries.
- The repo still truthfully withholds a net-positive product claim over the raw model.

This onboarding path now targets the frozen final v1 package line:
`cortex-loop 0.1.0a2`.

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
