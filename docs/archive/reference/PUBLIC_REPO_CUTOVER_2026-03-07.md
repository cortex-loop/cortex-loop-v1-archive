# Public Repo Cutover (2026-03-07)

This file is historical reference only.

It records the completed no-history public-repo cutover from the old private
working repo into the canonical public repo at `github.com/cortex-loop/cortex-loop`.

Use this file only for provenance or archive recovery. It is not active
workflow authority. Ongoing maintainer workflow now lives in:

- [../../../REPO_WORKFLOW.md](../../../REPO_WORKFLOW.md)
- [../../README.md](../../README.md)
- [../../ACTIVE_SURFACES.md](../../ACTIVE_SURFACES.md)

## Final Outcome

The cutover completed with these settled truths:

- the personal `howaeri/cortex-loop` repo remains private archive-only context
- the canonical development and release home is `cortex-loop/cortex-loop`
- public releases come from the org repo through GitHub OIDC Trusted
  Publishing
- the current public package line is governed by active package metadata and
  `CHANGELOG.md`, not by this archive note

## Historical Purpose

The cutover existed to:

- seed a new public repo from a sanitized tracked tree without old git history
- move release identity to the org repo before public publication
- reduce privacy exposure from the private-history repo

That one-time migration is complete. Do not treat this archive note as a
current checklist.
