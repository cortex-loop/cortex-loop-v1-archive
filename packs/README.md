# Packs: Minimal Guide

A pack is a TOML manifest that declares domain extensions for the kernel stop path.

Policy and review boundary live in [../docs/PACK_POLICY.md](../docs/PACK_POLICY.md).
This file stays focused on manifest shape and loader behavior.

## `0.1` Boundary

- packs are manifest-first stop-path extensions, not plugins
- official packs are curated and manually reviewed
- local/private packs are supported, but user-reviewed
- there is no public registry or marketplace story in `0.1`

## What a pack can declare

- `challenge_categories`: extra stop-coverage keys that must be present in `challenge_coverage`
- `invariant_paths`: pytest path entries merged into `[invariants].suite_paths`
- `blocked_tools`: extra denylist tool names merged into `[blocklist].blocked_tools`
- `allowed_tools` (optional): allowlist tool names merged into `[blocklist].allowed_tools`
- `temporal_protocol.phase_gate_pattern` (optional): regex used by temporal-order invariants in the pack

Schema is required: `schema = "cortex_pack_v1"`.

## Where packs live

- Pack manifests live in `packs/*.toml` in this repo.
- This repo's validation suites for those manifests live in `tests/packs/`.
- Shipped downstream example invariant files live under `examples/packs/` when they should not be collected by this repo's own test suite.

## How the kernel discovers and loads packs

1. Add manifest paths under `[packs].paths` in `cortex.toml`.
2. Run `cortex check` to confirm manifests are readable.
3. At runtime, pack declarations are merged into active challenge, invariant, and blocklist inputs.

Path behavior:
- pack manifest paths are resolved relative to the directory containing `cortex.toml` (unless absolute)
- `invariant_paths` are treated as repo-root-relative first; if missing there, manifest-relative fallback is used
- downstream projects may choose either repo-root-relative or manifest-relative invariant paths, but this repo keeps its own examples repo-root-relative for consistency

## What packs do not support

- Packs do not define new enforcement engines.
- Packs do not define arbitrary lifecycle hooks or plugin entrypoints.
- Packs do not directly declare shell commands as a separate command list.
  Use `invariant_paths` pytest files and run any command checks inside those tests.
- Packs do not define AST or code-pattern block rules today.
  If you need rules like "no `shell=True`", enforce them via invariant tests.
- Packs should not import kernel internals (for example `cortex.store`) from invariants.
  If session history is needed, use `cortex session-events --session-id <id> --json`.

## Minimum viable pack

```toml
schema = "cortex_pack_v1"
pack_id = "my_domain"
challenge_categories = ["domain_edges"]
```

This is enough to extend stop challenge coverage.

## Step-by-step verification

1. `cortex init`
2. Register the pack in `cortex.toml`:

```toml
[packs]
paths = ["packs/my_domain.toml"]
```

3. `cortex check`
4. Verify challenge extension via stop hook response (`challenge_report.missing_categories` includes your category when omitted).
5. Verify invariant extension via stop hook response (`invariant_report.results` includes your path).
6. Verify blocklist extension via pre-tool hook response (`proceed=false` for blocked tool names).

## Reference packs

- `packs/python_service.toml` (v0.1 reference fixture)
- `packs/python_library.toml` (real domain pack example)
- `tests/packs/python_service/test_python_service_pack_invariants.py` (reference-pack validation suite)
- `examples/packs/python_library/test_python_library_pack_invariants.py` (shipped downstream example invariant suite)
- `examples/packs/python_library/test_temporal_protocol.py` (shipped session-order invariant using `session-events`)
- `tests/test_packs.py` (repo-owned validation of pack manifests and example invariant references)
