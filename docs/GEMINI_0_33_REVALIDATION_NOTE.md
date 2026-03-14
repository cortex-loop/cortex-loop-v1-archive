# Gemini `0.33.1` Revalidation Note

Status: support-only review artifact. It does not replace
[ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md) or the shared adapter-validation
rows.

## Scope

This note records the March 14, 2026 review of the latest official Gemini CLI
surface against the current Cortex Gemini adapter packet.

Current repo validation still anchors to:

- `gemini-cli 0.32.0`
- model `gemini-2.5-flash`
- last validated 2026-03-06

Latest upstream stable reviewed in this note:

- `gemini-cli 0.33.1`

## Official Surface Review

Official sources reviewed:

- [Gemini CLI hooks docs](https://geminicli.com/docs/cli/configuration/hooks)
- [Gemini CLI releases](https://github.com/google-gemini/gemini-cli/releases)

Current official docs still expose the same main hook family Cortex already
targets:

- `SessionStart`
- `BeforeAgent`
- `AfterAgent`
- `BeforeTool`
- `AfterTool`

The broader optional lifecycle remains present as well:

- `SessionEnd`
- `BeforeModel`
- `AfterModel`
- `BeforeToolSelection`
- `PreCompress`
- `Notification`

## Adapter Judgment

No new Gemini adapter change is earned from the latest official docs review
alone.

Why:

- Cortex already wires the subset that most directly serves the current kernel
  contract.
- The latest docs review did not reveal a new mandatory hook family or changed
  output contract that the current bridge fails to honor.
- The current open Gemini question is validation freshness, not a docs-driven
  adapter mismatch.

## Live `0.33.1` Rerun Attempt

Observed on 2026-03-14:

- local installed `gemini` remained `0.32.0`
- current stable package resolved as `0.33.1`
- a direct `0.33.1` headless rerun authenticated successfully and loaded cached
  credentials
- the rerun then hit repeated `429 MODEL_CAPACITY_EXHAUSTED` failures on
  `gemini-2.5-flash` before a shared-harness lane could complete

That means:

- the latest stable package was reviewed
- no docs-driven adapter seam was discovered
- the shared validation packet cannot honestly be promoted from `0.32.0` to
  `0.33.1` on current evidence

## Final Verdict

- Gemini remains `Shipped with watchlist` on the current validated `0.32.0`
  packet.
- The latest official `0.33.1` surface does not currently justify a Gemini
  bridge change.
- The next honest Gemini move is a fresh shared-harness rerun on `0.33.1` once
  the model-capacity block clears.
