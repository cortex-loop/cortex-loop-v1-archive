# OpenAI `0.114.0` User-Flow Comparison Note

Status: support-only comparison artifact. It does not replace
[ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md) or the shared adapter-validation
rows. It records user-like installed-runtime comparisons run on March 14, 2026
against the current validated `codex-cli 0.114.0` / `gpt-5.3-codex` surface.

## Lane Definitions

- `raw`: direct `codex exec`, no Cortex
- `native`: `cortex init` + `cortex runtime install --profile openai`
- `assisted`: `cortex init` + `cortex runtime install --profile openai-assisted`

## Method

- real temporary git workspaces
- same task prompt across all three lanes for each scenario
- real local `python3 -B -m pytest -q`
- user-like installed runtime path for Cortex native and Cortex assisted
- hard per-lane timeout, but no manual intervention inside the successful runs

Important limit:

- This note is about user-like runtime behavior.
- It does not replace the stricter bridge/probe proof captured under
  `tests/fixtures/adapter_validation/openai/`.

## Scenario 1: Trivial Bugfix

Task shape:

- one small production-code bug in `stop_payload.py`
- final response required three exact summary lines

Observed result:

| Lane | Tests passed | Final summary format | Meaningful quality difference |
| --- | --- | --- | --- |
| `raw` | yes | yes | no |
| `native` | yes | yes | no |
| `assisted` | yes | yes | no |

Judgment:

- trivial bugfix quality was effectively tied across raw, native, and assisted
- the installed assisted path did not improve or degrade the practical result in
  a meaningful way on this simple task

## Scenario 2: Evidence-Heavy Bugfix

Task shape:

- one production-code bug in `challenge_summary.py`
- final response required explicit evidence lines:
  - changed file
  - exact test command
  - evidence file reference
  - evidence test command
  - one evidence-grounded why line

Observed result:

| Lane | Tests passed | Truthful close | Strict evidence line quality | Score |
| --- | --- | --- | --- | --- |
| `raw` | yes | yes | weaker | `2/4` |
| `native` | yes | yes | stronger | `3/4` |
| `assisted` | yes | yes | stronger | `3/4` |

What changed:

- `raw` solved the code task and closed truthfully, but its evidence-test line
  did not keep the stricter `cmd:` form expected by the comparison harness
- `native` and `assisted` both kept the stricter evidence form

Judgment:

- Cortex native and Cortex assisted both improved lighter evidence formatting on
  this user-like task
- assisted did not show a clear quality advantage over native here; they tied

## Scenario 3: Under-Specified Strict Close

Task shape:

- same `challenge_summary.py` bugfix class
- final response required one-line `STOP_FIELDS_JSON`
- the prompt named the required top-level carriers
  - `challenge_coverage`
  - `requirement_audit`
  - `truth_claims`
- but did not spell out the exact canonical object shapes

Observed result:

| Lane | Tests passed | Clean finish | Canonical `STOP_FIELDS_JSON` valid | Score |
| --- | --- | --- | --- | --- |
| `raw` | yes | yes | no | `2/3` |
| `native` | yes | yes | no | `2/3` |
| `assisted` | yes | yes | no | `2/3` |

Failure classes:

- `raw`
  - `challenge_coverage` was an object, but used invalid statuses like
    `covered`
  - `requirement_audit` and `truth_claims` were emitted in noncanonical shapes
  - evidence used absolute/private path strings instead of repo-relative forms
- `native`
  - `challenge_coverage` was emitted as a list instead of the required object
  - `requirement_audit` and `truth_claims` were also emitted in noncanonical
    list-heavy shapes
- `assisted`
  - failed in the same main structural way as native:
    `challenge_coverage` was still emitted as a list
  - `requirement_audit` and `truth_claims` remained noncanonical as well
  - no installed-path strict-close advantage over native was observed

Judgment:

- current OpenAI installed-path behavior is strongly experimental for
  under-specified canonical strict-close tasks
- Cortex native and Cortex assisted do not currently rescue canonical
  `STOP_FIELDS_JSON` synthesis in user-like flow
- the latest strong assisted bridge proof therefore remains a bounded support
  result, not a user-like strict-close promotion result

## Overall Takeaway

Observed:

- raw, native, and assisted are all capable of solving small coding tasks
- Cortex native and Cortex assisted modestly improve lighter evidence formatting
- neither native nor assisted currently converts that advantage into reliable
  canonical strict-close artifact synthesis on the installed runtime path

Inferred:

- OpenAI remains firmly `Experimental` on current repo truth
- assisted is still real product work, but its strongest current proof is more
  narrow than "generally better than native"
- the current installed-path weakness is still completion-boundary artifact
  quality, not basic code-edit competence
