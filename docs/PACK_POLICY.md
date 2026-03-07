# Pack Policy (`0.1`)

Japanese: [ja/PACK_POLICY.md](ja/PACK_POLICY.md)

This file is the active authority for pack trust posture and pack-author
workflow.

Use [../packs/README.md](../packs/README.md) for the manifest format and loader
mechanics. Use this file for the narrow `0.1` answer to:

- what packs are allowed to be
- what official review means
- what risk moves to the user for local/private packs
- how to author a pack without turning Cortex into a plugin platform

## `0.1` Posture

Packs are manifest-first stop-path extensions. They are not plugins.

For `0.1`, Cortex keeps the pack surface intentionally small:

- official packs are curated, manually reviewed, and few
- local/private packs are supported for power users
- there is no public registry or marketplace story
- there is no arbitrary lifecycle-code or plugin hook story

Today, the shipped pack surface in this repo stays small on purpose:

- `packs/python_service.toml`
  reference fixture for validation
- `packs/python_library.toml`
  real domain pack example

If a pack story requires new engines, dynamic hooks, or open-ended extension
power, it is outside `0.1`.

## What Official Review Means

An official pack is a pack maintained in this repo and shipped through the
normal release process.

Official review means a maintainer has reviewed the pack in one sitting:

- manifest shape and paths
- referenced invariant files
- temporal protocol examples, if present
- validation coverage
- security checklist compliance

For `0.1`, official packs should meet these review constraints:

- no network access in invariant code
- no secret scraping or credential harvesting
- no imports from kernel internals such as `cortex.store`
- no hidden subprocess behavior unless it is narrow, justified, and obvious in
  the source
- no side-effect-heavy invariants outside the repository under validation
- deterministic checks preferred over environment-dependent magic

Official review does not mean the pack can safely run on every repository. Host
versus container trust still depends on the repository and invariant execution
mode.

## What Local Or Private Means

Local/private packs are valid for teams and power users who want to encode
domain judgment without changing the kernel.

They are not reviewed by Cortex unless you review them yourself.

If you load a local/private pack, you are choosing to trust:

- the manifest paths it points to
- the invariant code those paths execute
- any temporal protocol logic those tests depend on

Local/private packs are the right place for:

- internal team conventions
- domain-specific invariant suites
- private stop-path extensions you do not want in the public release surface

They are not a back door to arbitrary plugin behavior. Cortex still only reads
the manifest fields the kernel understands.

## Pack Author Path

### 1. Start From A Reference Manifest

Use one of these as the starting point:

- `packs/python_service.toml`
- `packs/python_library.toml`

Schema remains:

```toml
schema = "cortex_pack_v1"
```

Supported declaration types are documented in [../packs/README.md](../packs/README.md).

### 2. Start From A Reference Invariant Example

Use one of these as the style baseline:

- `tests/packs/python_service/test_python_service_pack_invariants.py`
- `examples/packs/python_library/test_python_library_pack_invariants.py`

### 3. Start From A Reference Temporal Protocol Example

If the pack needs session-order enforcement, use:

- `examples/packs/python_library/test_temporal_protocol.py`

This example uses the public `cortex session-events` surface rather than
importing private store internals.

### 4. Validate The Pack End To End

Minimum validation checklist:

1. add the manifest under `[packs].paths` in `cortex.toml`
2. run `cortex check`
3. verify the extra challenge category appears as missing when omitted
4. verify invariant results include the referenced pack test path
5. verify blocklist changes surface through the pre-tool gate if used
6. run the relevant repo tests when authoring inside this repo:

```bash
python3 -m pytest -q tests/test_packs.py
```

### 5. Pass The Security Checklist

Before treating a pack as ready, confirm:

- invariant files do not make network calls
- invariant files do not read secrets or home-directory credentials
- invariant files do not import kernel internals
- subprocess usage is narrow and obvious, or absent
- checks stay scoped to the repository under validation
- host execution is used only for trusted repositories
- container execution is used for untrusted repositories

## What Packs Are Not

Packs are not:

- a plugin API
- a generic automation framework
- a marketplace ecosystem
- a way to bypass the kernel stop path

The pack story stays compelling by staying bounded: install a manifest, point to
domain invariants, run `cortex check`, and let the kernel enforce that domain
expectation through the existing stop path.
