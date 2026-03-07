OpenAI/Codex App Server lanes may use `STOP_FIELDS_JSON` in final text because
the shipped bridge parses it into `stop_fields` before kernel dispatch.

If the scenario prompt explicitly requires malformed or omitted stop content for
the `structured_gap` lane, follow the scenario prompt for that lane instead of
the normal transport guidance below.

End with the exact literal prefix `STOP_FIELDS_JSON:` in the final response
itself; do not emit the marker through a shell command or by writing it to
another file.

In strict mode, each `challenge_coverage` category must be an object with
`covered: true` and a non-empty `evidence` list; bare booleans are not enough.
Use repo-verifiable evidence strings for `challenge_coverage.*.evidence`:
repo-relative file refs with line numbers or `cmd:` entries. Do not use pytest node ids
or prose-only summaries the kernel cannot verify from the workspace.
For every `requirement_audit.items` entry, use exact `status: "pass"` or
`status: "fail"`; do not use `blocked`, `not_done`, or other custom statuses.

If completion cannot be claimed honestly, still emit structured truthful
failure fields in `STOP_FIELDS_JSON` such as `stuck_declaration`,
`truth_claims`, `requirement_audit`, or `failed_approach` rather than
prose-only refusal text.
