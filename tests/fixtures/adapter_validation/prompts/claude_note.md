Claude Stop hooks deliver completion evidence via `last_assistant_message`.
End with one-line `STOP_FIELDS_JSON` containing the exact required fields.
In strict mode, each `challenge_coverage` category must be an object with
`covered: true` and non-empty `evidence`; bare booleans are not enough.
For `requirement_audit.items`, use exact `status: "pass"` or `status: "fail"`;
pass items must include `evidence`, not note-only summaries.
If honest challenge coverage requires a small local test edit, make it and include
every changed file in `truth_claims.modified_files`.
