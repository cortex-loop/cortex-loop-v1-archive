Historical context; not active authority.

# Dependency Profiles

## Core runtime

Install the kernel only:

```bash
pip install -e .
```

This supports hooks, stop-path gating, storage, and CLI checks.

## Repo-map profile

Install optional repo-map dependencies:

```bash
pip install -e '.[repomap]'
```

Extra packages include:
- `grep-ast`
- `networkx`
- `numpy`
- `tree-sitter`
- `tree-sitter-language-pack`

Notes:
- Repo-map still runs without optional parser deps using deterministic fallback paths.
- Use `--parity-profile` when you need strict tree-sitter-backed parity behavior.

## Dev profile

Install test/lint tooling:

```bash
pip install -e '.[dev]'
```

## Full local profile

Install both dev and repo-map extras:

```bash
pip install -e '.[dev,repomap]'
```

## Verify

```bash
pytest -q
ruff check cortex tests
cortex check --root /path/to/project
```
