# Trust Boundary

Japanese: [ja/TRUST_BOUNDARY.md](ja/TRUST_BOUNDARY.md)

This file is the launch-facing trust posture for local Cortex evaluation.

It answers four narrow questions:

- what Cortex executes
- what Cortex stores
- what stays local
- what Cortex itself never uploads

Use [../SECURITY.md](../SECURITY.md) for vulnerability reporting and release
controls. Use [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md) for the recommended
trusted and untrusted configuration baselines. Use [PACK_POLICY.md](PACK_POLICY.md)
for official-pack review meaning and the local/private pack risk boundary.

## What Cortex Executes

Local Cortex commands execute local code in the current workspace:

- `cortex init` writes local config and initializes `.cortex/cortex.db`
- `cortex check` loads `cortex.toml`, runtime wiring, and configured invariant
  suites
- hook entrypoints dispatch normalized runtime events through the kernel stop
  path
- `cortex runtime install --profile <runtime>` writes local runtime settings and
  local instruction files
- `cortex session-events --session-id <id> --json` reads local event history

Invariant execution is the main trust boundary:

- `execution_mode = "host"` runs configured invariant tests directly on the
  host machine
- `execution_mode = "container"` runs those tests through the configured
  container engine against the mounted repository
- if `trust_profile = "untrusted"` and `execution_mode = "host"`, Cortex blocks
  that configuration by policy

Packs do not add a second execution engine. They extend the existing stop path
by declaring more challenge categories, invariant paths, tool allow/block
entries, and optional temporal protocol patterns. If you load a pack, Cortex
will execute the invariant files that pack points to during validation.

## What Cortex Stores

By default, Cortex writes local state under `.cortex/` in the repository:

- `.cortex/cortex.db`
  local SQLite state for sessions, hook events, invariant results, challenge
  results, retry state, graveyard entries, and executive memory
- `.cortex/status.json`
  optional check artifact written by `cortex check --write-status`
- `.cortex/artifacts/repomap/latest.json`
  optional repo-map artifact when repo-map generation is enabled or run

Runtime installation also writes local runtime wiring files:

- Claude: `.claude/settings.json`, `.claude/CLAUDE.md`
- Gemini: `.gemini/settings.json`, `.gemini/GEMINI.md`
- OpenAI: `.codex/cortex_openai_bridge.json`, `.codex/OPENAI.md`

If hook payloads or invariant output contain sensitive text, that text is still
local state. Cortex does not scrub private content out of `.cortex/cortex.db`
for you. Keep `.cortex/` out of git unless you are intentionally creating
sanitized test fixtures.

## What Stays Local

The normal local enforcement path keeps these surfaces on the machine running
Cortex:

- hook payloads stored in `.cortex/cortex.db`
- `cortex check` status artifacts
- repo-map artifacts
- runtime wiring files created by `cortex runtime install`
- pack manifests and invariant files loaded from the local repository

`cortex session-events` is a local read surface over the same stored event data.
It does not publish events anywhere by itself.

## What Cortex Itself Never Uploads

The local Cortex enforcement path does not include built-in telemetry, cloud
sync, or automatic upload of:

- `.cortex/cortex.db`
- `.cortex/status.json`
- repo-map artifacts
- hook/session payloads
- pack manifests or invariant code

In particular, `cortex init`, `cortex check`, local hook entrypoints, and
`cortex session-events` do not send Cortex-managed artifacts to a Cortex-run
service.

Important boundary:

- package install and upgrade commands can use package indexes because that is
  how package managers work
- container execution can cause the configured container engine to pull images
- the installed runtime itself may contact its vendor or maintain its own state

Those network behaviors belong to the package manager, container engine, or
runtime you chose, not to a separate Cortex telemetry path.

## Host Versus Container

Use host execution only when you trust the repository and the invariant code it
will run.

Use container execution when you want a stronger boundary around invariant test
execution. Container mode is stronger isolation than host mode, but it is still
the configured local container runtime with the repository mounted into the
container workdir. It is not a remote sandbox service.

Recommended baselines:

- trusted local repo: [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- untrusted repo: [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)

## What Reviewed Means For Packs

For `0.1`, official packs are the short list of manifests shipped in this repo
and released under `cortex-loop/cortex-loop`.

Official review means a maintainer has reviewed:

- the manifest itself
- the referenced invariant files
- any temporal protocol example or helper those invariants rely on
- the validation path and security checklist in [PACK_POLICY.md](PACK_POLICY.md)

Local or private packs are supported, but Cortex does not treat them as
reviewed. If you load one, you are choosing to trust the invariant code it
points to.

## Proof Path

- [../SECURITY.md](../SECURITY.md)
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- [PACK_POLICY.md](PACK_POLICY.md)
- [AGENT_EVENT_SCHEMA.md](AGENT_EVENT_SCHEMA.md)
- [../claude/CLAUDE.md](../claude/CLAUDE.md)
- [../gemini/GEMINI.md](../gemini/GEMINI.md)
- [../openai/OPENAI.md](../openai/OPENAI.md)
