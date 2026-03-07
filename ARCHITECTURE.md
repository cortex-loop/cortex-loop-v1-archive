# Cortex Architecture

Cortex keeps one job in the kernel: deterministic completion-time enforcement.

"The stop path is the product" means Cortex is defined by what happens when an agent claims completion. The kernel normalizes the claim, checks challenge coverage, validates evidence, runs external invariants, carries forward prior failure memory, and produces a deterministic verdict. Adapters, CLI wiring, packs, and evaluation tools exist to feed that path or connect it to runtimes; they are not the core product themselves.

That is why the kernel stays small. Adapters translate runtime payloads into canonical inputs. CLI/profile wiring installs and checks those integrations. Packs declare domain expectations. Evaluation lanes validate behavior from outside. None of those layers should become the center of gravity or a substitute for the stop path itself.

## Kernel Boundary

```mermaid
flowchart LR
    A[Runtime Hook Event] --> B[Adapter Normalization]
    B --> C[CortexKernel Dispatch]
    C --> D[Stop Contract]
    D --> E[Challenges]
    E --> F[Requirements]
    F --> G[Invariants]
    G --> H[Graveyard]
    H --> I[Stop Policy]
    I --> J[Store]
    J --> K[Structured Verdict]
```

## Kernel Role Map

- `cortex/core.py` keeps the public kernel entrypoint, event dispatch, and session lifecycle orchestration.
- `cortex/stop_contract.py` parses and normalizes completion-time claims into a canonical stop contract.
- `cortex/stop_runtime.py` assembles stop-time evidence, diagnostics, persistence metadata, and response payloads, including deterministic escalation when the unresolved objective gap stays unchanged across failed stops.
- `cortex/stop_signals.py` owns loop-signal normalization, unresolved-objective-gap signatures, and strategic-escalation helper logic.
- `cortex/stop_policy.py` stays pure and decides verdicts only from already-assembled signals.

## Public Interfaces

- CLI entrypoints: `cortex init`, `cortex runtime install`, `cortex check`, `cortex hook <event>`, `cortex memory ...`
- Adapter path in config: `[runtime].adapter = "module:Class"`
- Hook event schema: [docs/AGENT_EVENT_SCHEMA.md](docs/AGENT_EVENT_SCHEMA.md)
- Runtime adapter behavior and runtime status: [docs/ADAPTERS.md](docs/ADAPTERS.md)
- Runtime profile templates: [claude/CLAUDE.md](claude/CLAUDE.md), [gemini/GEMINI.md](gemini/GEMINI.md), [openai/OPENAI.md](openai/OPENAI.md)
- Pack manifests: `packs/*.toml`
- This repo's pack validation suites: `tests/packs/`

## Enforcement Flow

1. Runtime payload is normalized by an adapter.
2. Kernel dispatch routes by canonical event name.
3. Stop path evaluates contract, coverage, evidence, invariants, prior failures, and policy.
4. Store persists evidence, events, and session state.
5. Bridge returns deterministic allow/deny/halt output.

## What Is Outside The Kernel

- `cortex_ops_cli/`: operational CLI wiring and runtime profile installation
- `cortex_repomap/`: repomap generation engine
- `packs/`: shipped/example domain declarations
- `tests/packs/`: in-repo validation suites for shipped/example packs
- `claude/`, `gemini/`, and `openai/`: runtime profile templates installed by `cortex runtime install`

These can evolve without changing stop-path policy modules when boundaries are respected.

## Internal And Historical Surfaces

- `eval/`: internal and historical validation harnesses. It is not a downstream product interface or product/kernel design authority.
- `docs/archive/` and `_governance_archive/`: retained historical context.

## Compatibility Surfaces

- Canonical event vocabulary and payload conventions
- `cortex.toml` config schema
- SQLite storage contract used by kernel subsystems
- Adapter interface contract (`normalize_event`, payload normalization semantics)
