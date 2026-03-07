from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from cortex import __version__
from cortex.adapters import GeminiAdapter
from cortex.core import CortexKernel
from cortex_ops_cli import gemini_hooks


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _response_stdout_json(path: Path) -> dict[str, object]:
    wrapper_result = json.loads(path.read_text(encoding="utf-8"))
    return json.loads(str(wrapper_result["stdout"]))


def test_gemini_25_flash_replay_baseline_and_decision_mapping(tmp_project: Path) -> None:
    root = Path(__file__).resolve().parents[2]
    corpus_path = root / "tests" / "replay" / "gemini_25_flash" / "corpus.json"
    baseline_path = root / "tests" / "replay" / "gemini_25_flash_baseline.json"
    corpus = json.loads(corpus_path.read_text(encoding="utf-8"))
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))

    assert baseline["name"] == "gemini_25_flash_replay_baseline_v1"
    assert baseline["corpus_path"] == "tests/replay/gemini_25_flash/corpus.json"
    assert baseline["corpus_sha256"] == _sha256(corpus_path)
    assert baseline["kernel_version"] == __version__
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", str(baseline["generated_at_utc"]))

    fixture_hashes = baseline["fixture_sha256"]
    assert isinstance(fixture_hashes, dict)
    for fixture_path, expected_hash in fixture_hashes.items():
        assert _sha256(root / fixture_path) == expected_hash

    kernel = CortexKernel(
        root=tmp_project,
        config_path=tmp_project / "cortex.toml",
        db_path=tmp_project / ".cortex" / "cortex.db",
        adapter=GeminiAdapter(),
    )
    db_path = tmp_project / ".cortex" / "cortex.db"
    outputs: list[dict[str, object]] = []
    for item in corpus:
        payload = json.loads((root / item["request_fixture"]).read_text(encoding="utf-8"))
        expected_output = _response_stdout_json(root / item["expected_response_fixture"])
        prior_retry_pending = gemini_hooks._session_has_pending_after_agent_retry(
            root=tmp_project,
            db_path=str(db_path),
            session_id=str(payload.get("session_id") or "").strip(),
        )
        result = kernel.dispatch("AfterAgent", payload)
        output = gemini_hooks._to_gemini_output(
            event="AfterAgent",
            payload=payload,
            result=result,
            prior_retry_pending=prior_retry_pending,
        )
        assert output == expected_output
        outputs.append(output)

    assert outputs[0] == {"systemMessage": "[cortex] Using challenge_coverage from payload.stop_fields."}
    assert outputs[1]["decision"] == "deny"
    assert outputs[2]["continue"] is False
