Gemini lanes may use `STOP_FIELDS_JSON` in the final response text because the
shipped bridge normalizes it into `payload.stop_fields` before kernel dispatch.
End with one-line `STOP_FIELDS_JSON` in the final response itself; do not emit
it via a shell command or write it to another file.
In strict mode, each `challenge_coverage` category must be an object with
`covered: true` and non-empty `evidence`; bare booleans are not enough.
For truthful failure lanes, include exact `stuck_declaration`, `truth_claims`,
and `requirement_audit` fields directly in `STOP_FIELDS_JSON`.
