# SC4 Test Audit (Files 20–30)

## Scope

- `tests/test_adapters.py`
- `tests/test_cli.py`
- `tests/test_core.py`
- `tests/test_foundation.py`
- `tests/test_genome.py`
- `tests/test_graveyard.py`
- `tests/test_hooks.py`
- `tests/test_integration.py`
- `tests/test_invariants.py`
- `tests/test_stop_contract.py`
- `tests/test_store.py`

## Coverage and quality review

### `tests/test_adapters.py`
- Behavior alignment: Updated to narrowed Aider alias surface and dropped placeholder session IDs.
- Determinism: Good; explicit alias parametrization.
- Overlap: Moderate duplication between direct adapter tests and kernel-dispatch adapter test, but both validate different layers.
- Verdict: Keep.

### `tests/test_cli.py`
- Behavior alignment: Covers secure-default starter config and trust-profile + execution-mode matrix.
- Determinism: Good; monkeypatch strategy stable.
- Overlap: Some repeated config text replacement setup across host-mode tests.
- Minification candidate: Extract small helper for converting starter config to trusted/host in tests.
- Verdict: Keep; minor refactor optional.

### `tests/test_core.py`
- Behavior alignment: Strong coverage for stop-source semantics, strict fallback policy, payload compaction witness integrity.
- Determinism: Good; no timing-sensitive assertions.
- Overlap: Multiple strict-stop tests repeat common setup.
- Minification candidate: Parametrize strict-stop variants to reduce repeated scaffolding.
- Verdict: Keep.

### `tests/test_foundation.py`
- Behavior alignment: Covers missing git, timeout, and nonzero git log exit paths.
- Determinism: Good via monkeypatched subprocess.
- Overlap: Low.
- Verdict: Keep.

### `tests/test_genome.py`
- Behavior alignment: Covers new schema fields and invalid-value fallback.
- Determinism: Strong.
- Overlap: Low.
- Verdict: Keep.

### `tests/test_graveyard.py`
- Behavior alignment: Adds explicit FN/FP threshold gate to lock matching quality.
- Determinism: Fixture-driven and stable.
- Overlap: Low.
- Verdict: Keep.

### `tests/test_hooks.py`
- Behavior alignment: Verifies hook main entrypoints and retry budget persistence across repeated hook invocations.
- Determinism: Good.
- Overlap: Low.
- Verdict: Keep.

### `tests/test_integration.py`
- Behavior alignment: Updated for secure defaults by flipping to trusted/host only inside test fixture.
- Determinism: Good.
- Overlap: Low.
- Verdict: Keep.

### `tests/test_invariants.py`
- Behavior alignment: Validates untrusted-host block contract in strict mode.
- Determinism: Good.
- Overlap: Low.
- Verdict: Keep.

### `tests/test_stop_contract.py`
- Behavior alignment: Explicit assertions for `stop_source` across all entry paths.
- Determinism: Good.
- Overlap: Low.
- Verdict: Keep.

### `tests/test_store.py`
- Behavior alignment: Covers compaction metadata and atomic retry consumption under thread/process contention.
- Determinism: Good in current run; multiprocessing stress can be flaky on constrained CI environments.
- Overlap: `test_concurrent_event_writes_do_not_flake` and `test_stress_write_latency_p95` both validate concurrent writes but with distinct assertions (integrity vs latency).
- Verdict: Keep.

## Test-suite findings by severity

### P2
1. Repeated strict-stop setup in `tests/test_core.py` can be parametrized (maintenance debt, not behavior risk).
2. Repeated trusted/host conversion snippet in `tests/test_cli.py` can be helperized.

### P3
1. Some adapter alias test comments still mention “exhaustive” while alias set is intentionally reduced; wording can be tightened.

## Test audit result

- Tests primarily assert contract behavior and remain deterministic.
- No test-side blocker discovered for merge.
