# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project intends to follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
for stable releases.

Cortex is still an alpha product in the `0.1.0a2` pre-1.0 package line.
Historical repository tag `v0.1.0-alpha.1` is archival provenance from the
earlier tag-only alpha lane; package-version authority lives in
`pyproject.toml` and `cortex.__version__`.

`Unreleased` holds merged development work that has not become a public package version yet. New version sections are created only during explicit release-prep work, and the tag-triggered GitHub Release is generated from the matching version section in this file.

## [Unreleased]

## [0.1.0a2] - 2026-03-16

Final archival v1 enforcement-layer release.

### Added
- Public-ready governance baseline (community health files, templates, CI workflow, dependency automation).
- `cortex check --json` and `cortex fleet status` for multi-project status/version observability.

### Changed
- Starter config and examples default to structured stop payload enforcement (`require_structured_stop_payload = true`).
- Host-mode invariant execution now emits explicit trust-boundary warning in setup checks.
- Runtime, dossier, and proof surfaces now align to the 2026-03-16 truthful-withheld endpoint:
  - Phase 8 remains `blocked`
  - Phase 9 is `landed`
  - Phase 10 remains `blocked`
  - the product claim remains `withheld_not_yet_earned`
  - OpenAI-assisted current shared-harness evidence is now committed as supplemental-only proof
- This package is now the frozen v1 archive point for the enforcement-layer line; future philosophy-shift work belongs to a separate v2 bootstrap rather than silent evolution of this package line.

## [0.1.0a1] - 2026-03-07

### Added
- Initial alpha kernel loop with hook lifecycle integration.
- Invariant/challenge/foundation/graveyard subsystems.
- Repo-map artifact alpha (`repomap_artifact_v1`).
