# SC4 Docs / Evidence / Truth Audit (Files 10–19, 31–32)

## Scope

- `docs/RELEASE_CHECKLIST.md`
- `docs/SECURE_DEFAULTS.md`
- `docs/evidence/aider-workflow/*.md` (modified set)
- `examples/cortex.toml`
- `todos.md`
- `tools/repo_hygiene_check.py`

## Mechanical checks

- `python3 tools/todos_contract_check.py --root .` -> pass
- `python3 tools/truth_check.py --root .` -> pass
- `python3 tools/repo_hygiene_check.py` -> pass

## File-level review

### `docs/RELEASE_CHECKLIST.md`
- Added explicit KM packet gate for tiny-kernel/deterministic-hardening release claims.
- Alignment: good, supports claim discipline.

### `docs/SECURE_DEFAULTS.md`
- Adds explicit `trust_profile` guidance and policy statement for untrusted-host blocking.
- Alignment: good, matches runtime and check behavior.

### `docs/evidence/aider-workflow/*`
- Branch/workspace/provenance labels normalized to integration branch/workspace naming.
- Hygiene: no private path leakage in modified lines.
- Reproducibility: references historical replay counts tied to specific commits; acceptable as historical evidence, not current-suite claims.

### `examples/cortex.toml`
- Secure defaults and new fields (`trust_profile`, `git_timeout_ms`, `extended_language_profile`) documented inline.
- Alignment: good with CLI starter.

### `todos.md`
- Adds stronger owner-boundary, status-term, and duplication rules.
- Adds `1A` and `1B` tracks with explicit gates.
- Risk: baseline narrative line says `core.py` is "above compression target" while current measured value is exactly `580` (target boundary).

### `tools/repo_hygiene_check.py`
- No behavior change except unused import removal.
- Hygiene checks remain coherent with contributor policy text.

## Truth/consistency findings by severity

### P2
1. `todos.md` baseline wording on core compression is stale/misleading (`above target` vs actual `== 580`).
   - Impact: status drift risk in planning authority doc.

### P3
1. Historical wording in some aider-workflow evidence packets can be further tightened to clearly separate historical replay metrics from current-suite metrics.

## Docs/truth audit result

- Mechanical truth gates pass.
- No privacy/hygiene violations detected.
- One non-blocking wording drift issue in `todos.md` should be corrected in next docs pass.
