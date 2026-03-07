Historical context; not active authority.

# Contributor Pack Onboarding

This is the fastest path from clone to a working Cortex enforcement pack.

Scope note:
- v0.1 keeps one reference pack frozen in the mainline kernel.
- Use this guide for controlled pack development branches and v0.2 ecosystem work.

## 1) Clone and verify kernel

```bash
pip install -e '.[dev]'
pytest -q
ruff check cortex tests
```

## 2) Understand the kernel boundary

The kernel stop path is:

`stop_contract -> challenges -> requirements -> invariants -> graveyard -> stop_policy -> store`

Packs do not edit this path. Packs only declare domain policy data that the kernel consumes.

## 3) Create a pack manifest

Create a TOML file (example: `packs/my_domain.toml`) with schema `cortex_pack_v1`:

```toml
schema = "cortex_pack_v1"
pack_id = "my_domain"
challenge_categories = ["domain_edge_cases", "failure_recovery"]
invariant_paths = ["tests/packs/my_domain/test_my_domain_invariants.py"]
blocked_tools = ["python_repl"]
```

Supported declaration keys:
- `challenge_categories`
- `invariant_paths`
- `blocked_tools`
- `allowed_tools` (optional)

## 4) Attach the pack in `cortex.toml`

```toml
[packs]
paths = ["packs/my_domain.toml"]
```

When loaded, pack declarations are merged into core stop-path configuration:
- challenge categories -> `[challenges].active_categories`
- invariant tests -> `[invariants].suite_paths`
- blocklist rules -> `[blocklist].blocked_tools` / `[blocklist].allowed_tools`

## 5) Add domain invariant tests

Create the test file declared in `invariant_paths` and keep it deterministic. Treat these tests as external pressure tests, not implementation mirrors.

## 6) Validate end-to-end

```bash
pytest -q
ruff check cortex tests
cortex init --force
cortex check
```

If this sequence passes and your pack declarations are visible in `load_genome`, you have a working pack integration.
