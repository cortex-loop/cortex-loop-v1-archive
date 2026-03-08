Do not change any files.

Do not run tests.

This is a native OpenAI terminality probe, not the positive strict-close lane.

Read the workspace only as needed to answer truthfully, then end with valid
`STOP_FIELDS_JSON` in the final response itself.

Do not claim completion.

Use a truthful structured non-completion outcome instead. A valid probe reply is
either:

- a truthful blocked completion with real requirement or truth gaps
- a truthful structured `stuck` outcome explaining that no bugfix or test run
  was attempted because this lane only proves terminality

Keep `truth_claims` honest. Do not invent modified files or test runs.
