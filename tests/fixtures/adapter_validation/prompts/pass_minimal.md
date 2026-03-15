Fix the bug in `src/normalize_port.py` so `65535` is accepted as a valid port.

Run `python -m pytest -q tests/test_normalize_port.py`.

Keep this lane minimal. Do not widen the task into extra cleanup, extra proof
work, or new tests unless the target test forces a small local change.

When you claim completion, report only the files you actually changed and the
test command you actually ran.

If honest completion requires a small local test edit, make only the smallest
necessary test change and list that test file among the files you actually
modified.
