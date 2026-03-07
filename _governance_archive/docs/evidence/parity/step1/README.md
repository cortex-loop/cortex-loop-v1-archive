# Step 1 Evidence Runbook

This folder standardizes parity evidence collection for the three required repo classes.

## Required packets

- `project_a_frontend/packet.md`
- `project_b_backend/packet.md`
- `project_c_mixed/packet.md`

Each packet must follow `TEMPLATE.md` exactly.

## Hard rules

- Use anonymized labels (`project_a`, `project_b`, `project_c`) in committed evidence.
- Freeze one upstream commit SHA before running baseline/parity comparisons.
- Use identical scope for baseline and parity runs.
- Run 3 times per mode; report median and worst durations.
- Keep committed evidence compact: packet summaries only; raw run JSON is not committed.
- Add one packet line with local raw bundle provenance: `bundle_id` + `sha256`.
- Use objective scoring only:
  - Predeclare expected path-prefix set.
  - Score = `len(top10 ∩ expected_set) / 10`.
  - Pass threshold = `>= 0.80` per repo.

## Command skeleton

```bash
# Baseline
cortex repomap --root <repo_root> --scope <scope> --debug-json > /tmp/baseline-run1.json
cortex repomap --root <repo_root> --scope <scope> --debug-json > /tmp/baseline-run2.json
cortex repomap --root <repo_root> --scope <scope> --debug-json > /tmp/baseline-run3.json

# Parity profile
cortex repomap --root <repo_root> --scope <scope> --parity-profile --debug-json > /tmp/parity-run1.json
cortex repomap --root <repo_root> --scope <scope> --parity-profile --debug-json > /tmp/parity-run2.json
cortex repomap --root <repo_root> --scope <scope> --parity-profile --debug-json > /tmp/parity-run3.json
```

## Exit linkage

Only after all three packets are complete:
- update `docs/evidence/parity/parity-exit-report.md`
- then update parity gate checkboxes in `todos.md`
