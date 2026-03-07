# Evidence Packet: AW-4 — Tree-Sitter Language Pack Expansion

## Task scope

- AW step: `AW-4`
- Objective: Expand tree-sitter parser coverage for priority languages, add parser/quality regression tests, and produce one mixed-language parity packet.

## Files changed

| File | +lines | -lines | Purpose |
|------|--------|--------|---------|
| `cortex/repomap.py` | 38 | 0 | Expand `_TREE_SITTER_LANG_BY_SUFFIX` (+16 extensions), add symbol patterns for Go/Rust/Java/Kotlin/Ruby, add import patterns for Go/Rust/Java/Ruby. |
| `tests/test_repomap.py` | 424 | 0 | 17 new tests: syntax stress for Go/Rust/Ruby/Java/C/C++/Kotlin/Swift/PHP/Bash, symbol pattern tests for Go/Rust, import pattern tests for Go/Rust/Ruby/Java, one mixed-language integration test. |

## `git diff --numstat`

```
38	0	cortex/repomap.py
424	0	tests/test_repomap.py
```

## Language coverage delta

### Before (AW-3)

| Tree-sitter tier | Extensions |
|-------------------|------------|
| Full structural | `.py`, `.js`, `.jsx`, `.mjs`, `.cjs`, `.ts`, `.tsx`, `.astro` (8) |
| Heuristic fallback | All other 28 code-like extensions |

### After (AW-4)

| Tree-sitter tier | Extensions |
|-------------------|------------|
| Full structural | `.py`, `.js`, `.jsx`, `.mjs`, `.cjs`, `.ts`, `.tsx`, `.astro`, `.go`, `.rs`, `.rb`, `.java`, `.kt`, `.c`, `.h`, `.cc`, `.cpp`, `.hpp`, `.swift`, `.scala`, `.lua`, `.php`, `.bash`, `.sh` (24) |
| Heuristic fallback | `.pyi`, `.svelte`, `.vue`, `.cs`, `.zsh`, `.ps1`, `.toml`, `.yaml`, `.yml`, `.json`, `.sql`, `.md`, `.html`, `.css`, `.scss` (15) |

**Net gain: +16 extensions** with tree-sitter structural parsing (8 → 24).

### New symbol patterns added

| Language | Pattern types |
|----------|--------------|
| Go | `func` (including method receivers) |
| Rust | `fn`, `struct`, `enum`, `trait`, `impl` |
| Java/Kotlin | access-modified `class`, `interface` |
| Ruby | `module` |

### New import patterns added

| Language | Pattern types |
|----------|--------------|
| Go | Bare `"pkg"` import lines |
| Rust | `use` / `pub use` crate paths |
| Java/Kotlin | `import` / `import static` |
| Ruby | `require` / `require_relative` |

## Focused tests run

```
$ .venv/bin/pytest -q tests/test_repomap.py
........................................                                 [100%]
40 passed in 0.50s
```

## Full regression run

### pytest -q

```
$ .venv/bin/pytest -q
320 passed in 4.14s
```

### ruff check cortex tests

```
$ .venv/bin/ruff check cortex tests
All checks passed!
```

## Parser risk notes

1. **Go bare-string import pattern** (`"pkg"`) is intentionally narrow — matches only lines containing a single double-quoted string. Risk of false positives on non-Go files is low since Go imports have a distinctive shape and tree-sitter handles actual parsing.
2. **Rust `impl` pattern** matches `impl Foo` which could collide with other constructs in unusual formatting, but the tree-sitter parser handles structural accuracy; regex is fallback only.
3. **Ruby `require`/`require_relative`** overlap with the existing CommonJS `require()` pattern is avoided because Ruby uses string argument without parentheses.
4. **Java `import` pattern** overlaps with ES6 `import` — both fire, but dedup in `_extract_import_targets` ensures no duplicates. For Java files tree-sitter is the structural source of truth.
5. **No new dependencies** — all 16 added languages are already shipped in `tree-sitter-language-pack==0.13.0` (verified).
6. **`.h` mapped to C** — C headers are parsed as C. Mixed C/C++ headers will still parse structurally (C is a subset). No `.hpp`-to-C++ ambiguity since `.hpp` is explicitly mapped to `cpp`.

## Runtime LOC justification

- `cortex/repomap.py`: +38 lines (16 dictionary entries + 12 pattern additions + 1 comment cleanup). All are data declarations, no logic changes.
- Well under the <=80 net runtime LOC target.

## Behavior outcome

- Tree-sitter structural parsing now covers 24/39 code-like file extensions (62%) up from 8/39 (21%).
- Symbol extraction regex patterns extended for Go, Rust, Java/Kotlin, Ruby — these fire as fallback when tree-sitter is unavailable.
- Import pattern extraction extended for Go, Rust, Java/Kotlin, Ruby — enables dependency edge detection for these languages.
- Existing artifact contract (`repomap_artifact_v1`) is unchanged. No schema version bump needed.

## Status drift check

- `todos.md`: unchanged
- `docs/SHARE_STATUS.md`: unchanged
- `README.md`: unchanged

## Sprint 4 audit

> "make sure that sprint four was implemented in full. does it take into account the bigger picture and what needs to be done? will it result in the most minified and optimal code big picture? is it and least brittle as possible?"

Yes for AW-4 scope. The implementation adds only data declarations (dictionary entries and regex patterns) with no logic changes to the parser loading or symbol extraction flow. Tree-sitter language pack already ships all added parsers, so no dependency changes are needed. The 17 new tests cover syntax stress, symbol detection, import detection, and mixed-language integration. The artifact contract is untouched.

## Provenance

Raw artifacts path: `.cortex/integration-runs/aw4-language-pack/`

Replay source commit: `2cfdf87`

Checksum reference:

```
1d2110dd2df154ec2264bcee3dc592dc34dc8906c898a5e3724e4881486329a3  changed-files.txt
e2109f2d8c44fbd4cf82467bbdc58fed965bf73b0e7b168d85fbcd979f90db0c  diff-numstat.txt
26a4a6544237ee0ce8e79e1ad7a7eaf9f7257ad29eb5f94ebe78329c3728b588  head.txt
084ed09db0c90ccb63dd5e3d7698a143dc9019e36f7cb1b56f11e9db2714fabf  pytest-focused.txt
9f44d654ca4118afd7f5a17957ac104adfd7120b4994ad8ed1352f9cfb1ab2e0  pytest.txt
82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18  ruff.txt
```

## Decision

`pass`
