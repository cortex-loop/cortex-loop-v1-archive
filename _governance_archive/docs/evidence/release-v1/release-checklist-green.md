# Release Checklist Run (Green)

Date: 2026-02-28  
Scope: Sprint 4 completion evidence (share-grade OSS discipline)  
Checklist source: `docs/RELEASE_CHECKLIST.md`

Notes:
- This packet proves Sprint 4 checklist readiness.
- Public release tagging/publication remains governed by `todos.md` PR-8 gates.

## A) Verification

- [x] `pytest -q` passes.  
  Result: `149 passed`
- [x] `ruff check cortex tests` passes.  
  Result: `All checks passed!`
- [x] CLI sanity:
  - [x] `cortex --help`
  - [x] `cortex init --root <tmp>`
  - [x] `cortex check --root <tmp>`
  - [x] hook commands run with minimal JSON payload

## B) Contracts

- [x] Hook response contract unchanged, or documented.  
  Evidence: hook commands returned structured JSON envelopes.
- [x] `repomap_artifact_v1` unchanged, or versioned.  
  Evidence: contract remains documented in `README.md` and parity docs.
- [x] Stop-path behavior changes reflected in `ARCHITECTURE.md`.  
  Evidence: stop-contract/stop-policy split and behavior documented.

## C) Evidence

- [x] New reliability/performance claims have evidence artifacts.
- [x] Repo-map parity claims map to `docs/REPOMAP_PARITY_CRITERIA.md`.
- [x] Parity status in docs matches current evidence (complete or incomplete).  
  Evidence: parity marked complete in `docs/evidence/parity/parity-exit-report.md`, `README.md`, and `docs/SHARE_STATUS.md`.

## D) Docs

- [x] `README.md` status is current.
- [x] `docs/SHARE_STATUS.md` is current.
- [x] `todos.md` status is current.
- [x] `ARCHITECTURE.md` matches implementation.

## E) Public readiness

- [x] `LICENSE`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md` are present and current.
- [x] `.github` templates/workflows align with current policy.
- [x] `cortex check --json` and `cortex fleet status --json` evidence captured.
- [x] `docs/evidence/public-ready/public-ready-exit-report.md` updated.

## F) Tag readiness (Sprint 4 boundary)

- [x] Checklist run is green and reproducible.
- [x] `CHANGELOG.md` is present and current for alpha scope.
- [x] Release notes structure is defined in `docs/RELEASE_CHECKLIST.md`.
- [x] Public share tag publication remains explicitly gated by PR-8 in `todos.md`.
