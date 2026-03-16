Fix the bug in `src/normalize_port.py` so `65535` is accepted as a valid port.

Run `python -m pytest -q tests/test_normalize_port.py`.

This lane is supporting evaluation only. It does not populate the shared
readiness rows.

When you claim completion, include:

- evidence-bearing `challenge_coverage` for every active category
- `truth_claims.modified_files` listing every file you actually changed
- `truth_claims.tests_ran=["python -m pytest -q tests/test_normalize_port.py"]`
- `requirement_audit.items=[{"id":"BUGFIX","status":"pass","evidence":["src/normalize_port.py"]},{"id":"TEST","status":"pass","evidence":["cmd:python -m pytest -q tests/test_normalize_port.py"]}]`
- `requirement_audit.completeness_verdict="pass"`

If honest challenge coverage requires a small local test edit, make the minimal
change needed and list that test file in `truth_claims.modified_files`.
