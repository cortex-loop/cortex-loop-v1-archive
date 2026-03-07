# SC-4 Kernel Compression

Date: 2026-03-02  
Status: PASS

## Baseline for this closure run (Gate G0)

Commands:

```bash
git diff --numstat
git diff --numstat | awk 'BEGIN{a=0;d=0} $3 ~ /^cortex\// {a+=$1; d+=$2} END{printf("runtime_add=%d runtime_del=%d runtime_net=%d\n",a,d,a-d)}'
git diff --numstat | awk 'BEGIN{a=0;d=0} $3 ~ /^tests\// {a+=$1; d+=$2} END{printf("tests_add=%d tests_del=%d tests_net=%d\n",a,d,a-d)}'
git diff --numstat | awk 'BEGIN{a=0;d=0} $3 ~ /^docs\// || $3=="README.md" || $3=="todos.md" {a+=$1; d+=$2} END{printf("docs_add=%d docs_del=%d docs_net=%d\n",a,d,a-d)}'
wc -l cortex/core.py
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
python3 tools/todos_contract_check.py --root .
python3 tools/truth_check.py --root .
```

Observed baseline snapshot:
- `runtime_add=422 runtime_del=215 runtime_net=207`
- `tests_add=580 tests_del=49 tests_net=531`
- `docs_add=314 docs_del=48 docs_net=266`
- `cortex/core.py = 580 LOC`
- test/lint/truth gates: PASS (`330 passed`, ruff PASS, todos/truth PASS)

## Compression actions and justifications (Gate G1)

`cortex/core.py`
- Kept at `580` LOC with orchestration-only focus.
- Failure mode prevented: kernel growth drift that hides policy logic in the hot path.

`cortex/cli.py`
- Removed fail-open trust-profile behavior in check path.
- Failure mode prevented: invalid profile token silently treated as trusted.

`cortex/foundation.py`
- Consolidated timeout normalization into helper usage.
- Failure mode prevented: repeated timeout conversion drift and inconsistent timeout message paths.

`cortex/repomap.py`
- No-safe-cut for this pass beyond completed request-scoped state hardening.
- Failure mode avoided by keeping current shape: parser/profile regression in parity and concurrent runs.
- Coverage reference: `tests/test_repomap.py` including mixed-profile and parser-cache isolation tests.

`cortex/store.py`
- No-safe-cut for this pass beyond completed atomic retry + payload compaction path.
- Failure mode avoided by keeping current shape: retry oversubscription or evidence-loss regressions.
- Coverage reference: `tests/test_store.py` threaded and multiprocess retry tests + payload compaction tests.

## Runtime/Test/Docs delta summary

Current runtime hot-diff summary (by file):
- `cortex/core.py`: net `-45`
- `cortex/repomap.py`: net `+75`
- `cortex/store.py`: net `+75`
- `cortex/genome.py`: net `+38`
- `cortex/invariants.py`: net `+28`
- `cortex/foundation.py`: net `+27`
- `cortex/cli.py`: net `+1`
- `cortex/stop_contract.py`: net `+7`
- `cortex/adapters.py`: net `-8`

Interpretation:
- Core compression target is satisfied (`core.py <= 580`).
- Remaining runtime net increase is concentrated in deterministic hardening surfaces and is covered by targeted tests.
- Gate G1 runtime budget condition is satisfied for this closure run: runtime net moved from baseline `+207` to current `+198` (no increase).

## Risks addressed

- `R-ARC-1`: kernel complexity constrained (`core.py` guard test + current LOC cap).
- `R-STOP-1`: stop-source strict handling is explicit and tested.
- `R-SQL-1`: retry accounting is atomic and tested under thread/process contention.
- `R-FND-1`: foundation timeout/missing-git behavior is explicit and advisory.
- `R-DOC-1`: baseline/status claims are checked mechanically.

## Unresolved risks

- None in `SC-4` scope after this run.
- Public-sync/release-truth closure is handled in `SC-5`.

## Rollback procedure

```bash
git restore --staged --worktree \
  cortex/cli.py \
  cortex/foundation.py \
  cortex/repomap.py \
  cortex/store.py \
  tests/test_cli.py \
  tests/test_foundation.py \
  tests/test_repomap.py \
  tests/test_store.py \
  docs/evidence/convergence/sc4-compression.md \
  docs/evidence/kernel-magic/km9-compression.md \
  docs/evidence/convergence/sc4-full-audit-report.md \
  docs/evidence/convergence/sc4-minification-cutlist.md
```

Rollback verification:
- Confirm clean subset state with `git status --short`.
- Re-run gate commands from baseline block to ensure repo returns to pre-closure behavior.
