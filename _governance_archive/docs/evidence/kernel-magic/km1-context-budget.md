# KM-1 Context Budget Hardening

## Scope delivered

- Event payload compaction added in `cortex/store.py` for large free-text fields:
  - `last_assistant_message`, `stdout`, `stderr`, `output`, `message`
- Deterministic metadata recorded per compacted field:
  - `original_len`, `truncated`, `sha256`
- Hook response stays compat-first by default; optional minimal mode added:
  - `[hooks].minimal_response = true` omits `config`
- Response path values are repo-relative when available.

## Verification

- `tests/test_store.py::test_record_event_compacts_large_text_payload`
- `tests/test_core.py::test_on_stop_persists_compacted_message_payload`
- `tests/test_core.py::test_witness_context_commands_survive_payload_compaction`
- `tests/test_core.py::test_minimal_response_mode_omits_config`
- `tests/test_core.py::test_response_config_paths_are_repo_relative`

All checks are covered in the current full run:

```
.venv/bin/pytest -q
.venv/bin/ruff check cortex tests tools
```
