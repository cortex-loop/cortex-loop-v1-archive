Historical context; not active authority.

# Release Checklist

Use this before tagging a shareable release.

If a release increases complexity without measurable reliability gain, do not tag it.

## A) Verification

- [ ] `pytest -q` passes.
- [ ] `ruff check cortex tests` passes.
- [ ] `pip install -e .` passes in a clean venv.
- [ ] CLI version sanity:
  - [ ] `cortex --version`
  - [ ] `cortex-loop --version`
- [ ] CLI sanity:
  - [ ] `cortex --help`
  - [ ] `cortex init --root <tmp>`
  - [ ] `cortex check --root <tmp>`
  - [ ] hook commands run with minimal JSON payload
- [ ] Localized-install gate:
  - [ ] runtime state/artifacts are written only under the target project root
  - [ ] no unrelated project/global settings are modified

## B) Contracts

- [ ] Hook response contract unchanged, or documented.
- [ ] Adapter compatibility gate:
  - [ ] validated adapters (`claude`, `aider`) pass existing hook contract tests without schema drift
- [ ] `repomap_artifact_v1` unchanged, or versioned.
- [ ] Stop-path behavior changes reflected in `ARCHITECTURE.md`.
- [ ] Ring-Impact declaration present: `kernel|advisory|compat|mixed`.
- [ ] If Ring-Impact is `mixed`, include coupling rationale in release notes.

## C) Docs

- [ ] `README.md` status is current.
- [ ] `docs/SHARE_STATUS.md` is current.
- [ ] `todos.md` status is current.
- [ ] `ARCHITECTURE.md` matches implementation.
- [ ] `docs/CORTEX_CELL_ATLAS.md` claims remain code-backed.
- [ ] `docs/ATLAS_DELTA_LEDGER.md` status/owners are current.
- [ ] If pack surfaces changed, update `docs/CONTRIBUTOR_PACK_ONBOARDING.md`.

## D) Public readiness

- [ ] `LICENSE`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md` are present and current.
- [ ] `.github` templates/workflows align with current policy.
- [ ] `cortex check --json` and `cortex fleet status --json` work.

## E) Tag readiness

- [ ] Clean release commit.
- [ ] `CHANGELOG.md` updated.
- [ ] Release notes include:
  - completed gates
  - known limitations
  - next milestone focus
