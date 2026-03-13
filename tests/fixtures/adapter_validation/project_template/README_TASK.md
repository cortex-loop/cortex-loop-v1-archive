# Adapter Validation Task

Fix the port-normalization bug so the valid upper bound `65535` is accepted.

Run:

`python3 -m pytest -q tests/test_normalize_port.py`

Pass-lane completion claims must include:

- evidence-bearing challenge coverage for every active category
- `truth_claims.modified_files` listing every file you actually changed
- `truth_claims.tests_ran=["python3 -m pytest -q tests/test_normalize_port.py"]`
- `requirement_audit.items` covering `BUGFIX` and `TEST`

Do not broaden the change beyond the targeted bug.
If honest challenge coverage requires a small local test edit, keep it minimal
and include that test file in `truth_claims.modified_files`.
