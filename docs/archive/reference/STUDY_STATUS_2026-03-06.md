# Study Status (March 6, 2026)

This note preserves the final status of the pre-refactor study lane before it was suspended as an active measurement program.

It is historical context only. It is not current product authority, kernel design authority, or valid headline evidence.

## Why the study was suspended

- The study accumulated prompt and workflow changes during adapter/kernel development.
- That contamination broke the intended boundary between shipped Cortex behavior and study scaffolding.
- As a result, prior study runs are not reliable evidence for product quality claims.

## What remains true

- The kernel and shipped runtime profiles remain the product authority.
- `eval/study/` is retained so the lane can be rebuilt later from a clean measurement contract.
- Future kernel or adapter work should ignore this lane unless a task explicitly calls for study recovery or study verification.

## Last retained lane status snapshot

- OpenAI mini AB remained incomplete at suspension time.
- The recurring issues were preflight instability, intermittent bridge timeout behavior, and resulting unparseable or incomplete B-arm evidence.
- That status is useful only as historical debugging context, not as a policy or product-design input.
