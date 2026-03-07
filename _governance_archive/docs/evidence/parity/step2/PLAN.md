# Step 2 Closeout Plan (Regression + Testing + Exit Packet)

Objective: close the remaining parity gates with the smallest reliable change surface.

Open gates this plan closes:
- Regression gate
- Testing gate
- Exit packet gate

## Why this is the best-path plan

- It keeps Cortex kernel code unchanged unless evidence proves a real defect.
- It maximizes comparability by reusing Step 1 packet contract exactly.
- It minimizes brittleness by freezing SHAs, normalizing paths, and using objective scoring.
- It avoids process drift: all outputs land in a single evidence namespace.

## Non-negotiable constraints

- No parity claim language changes until all open gates are evidence-backed.
- No new abstractions/scripts unless manual execution becomes demonstrably error-prone.
- No absolute local paths in committed packet artifacts.
- Keep committed evidence compact; do not commit raw run JSON blobs.
- Packet labels remain anonymized (`project_d`, `project_e`).

## Step 2 execution sequence

1. Select two additional repos (`project_d`, `project_e`) with diversity against Step 1.
- Selection criteria:
  - materially different structure/language from prior packets,
  - supports a representative engineering task with clear expected prefixes,
  - has at least one snippet where regex fallback misses and tree-sitter parse succeeds.
- Freeze SHA before any run and record it in packet metadata.

2. Produce evidence packets using Step 1 template.
- Create:
  - `docs/evidence/parity/step2/project_d/packet.md`
  - `docs/evidence/parity/step2/project_e/packet.md`
- Required artifacts per packet:
  - in-git: packet markdown with normalized extracts (timings, parser stats, top-10, score)
  - out-of-git: optional raw `baseline/parity runN` JSON retained locally or release artifacts
  - required packet metadata line: local raw bundle `bundle_id` + `sha256`

3. Enforce objective scoring and timing contract.
- Predeclare expected prefix set before scoring.
- Score = `len(top10 ∩ expected_set) / 10`.
- Pass threshold = `>= 0.80`.
- Capture median/worst for 3 baseline + 3 parity runs.

4. Build regression coverage matrix across all 5 packets.
- Create `docs/evidence/parity/step2/regression-matrix.md` with rows:
  - risk/outlier,
  - packet(s) where observed,
  - current test coverage path,
  - action (`covered` or `add test`).
- Rule:
  - If unmapped risk exists, add the smallest targeted test first.
  - Only after a failing test exists, apply the minimal code fix.

5. Finalize exit packet state.
- Update `docs/evidence/parity/parity-exit-report.md`:
  - add packet links 4 and 5,
  - summarize regression matrix,
  - set gate-by-gate PASS/FAIL with concrete references.

## Acceptance criteria

- Five total comparable packets in repo (`step1` three + `step2` two).
- Regression matrix has no unmapped risk rows.
- `parity-exit-report.md` includes all five packet links and explicit gate decisions.
- Tests and lint remain green.

## Failure handling policy

- If a Step 2 packet scores < 0.80:
  - do not relabel task/prefixes post hoc,
  - record failure as-is,
  - open a targeted regression test + minimal fix follow-up.
- If parser metadata fails (`tree_sitter_files_parsed == 0` or deps missing):
  - packet is invalid for parity,
  - rerun only after dependency/environment correction.
