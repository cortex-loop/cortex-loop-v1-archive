from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTRACT_PATH = ROOT / "docs" / "ADAPTER_VALIDATION.md"
FIXTURES_DIR = ROOT / "tests" / "fixtures" / "adapter_validation"


def test_adapter_validation_contract_locks_authority_split_and_supporting_proof() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")

    assert "It does not replace [ADAPTERS.md](ADAPTERS.md)" in text
    assert "supporting proof only" in text
    assert "does not populate the readiness table" in text
    assert "This table starts at `Unvalidated` and only changes when live evidence exists." in text


def test_adapter_validation_contract_lists_shared_harness_patch_and_stop_rendering_rules() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")

    for token in (
        '`project.trust_profile = "trusted"`',
        '`invariants.execution_mode = "host"`',
        "`repomap.enabled = true`",
        "`repomap.prefer_ast_graph = false`",
        '`hooks.mode = "strict"`',
        "`hooks.fail_on_missing_challenge_coverage = true`",
        "`hooks.require_requirement_audit = true`",
        "`hooks.fail_on_requirement_audit_gap = true`",
        "`hooks.require_evidence_for_passed_requirement = true`",
        "`hooks.require_structured_stop_payload = true`",
        "`hooks.allow_message_stop_fallback = false`",
        "Claude Stop hooks deliver completion evidence through `last_assistant_message`",
        "Gemini pass and negative lanes may use `STOP_FIELDS_JSON`",
        "OpenAI pass and negative lanes may use `STOP_FIELDS_JSON`",
    ):
        assert token in text


def test_adapter_validation_contract_locks_scenarios_and_evidence_fields() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")

    scenario_tokens = (
        "`install_bootstrap`",
        "`check_wiring`",
        "`pass_minimal`",
        "`structured_gap`",
        "`truth_gap`",
        "`adapter_caveat`",
    )
    for token in scenario_tokens:
        assert token in text

    required_nested_fields = (
        "`runtime.profile`",
        "`runtime.surface`",
        "`runtime.adapter_path`",
        "`environment.execution_mode`",
        "`commands.test`",
        "`observed.hook_sequence`",
        "`observed.session_status`",
        "`observed.challenge_coverage_missing`",
        "`artifacts.session_events`",
        "`artifacts.status_artifact`",
        "`artifacts.prompt_template`",
        "`artifacts.raw_capture_sha256`",
        "`provenance.captured_with.cli`",
        "`provenance.captured_with.model`",
    )
    for token in required_nested_fields:
        assert token in text

    readiness_header = (
        "| Adapter | `install_bootstrap` | `check_wiring` | `pass_minimal` | "
        "`structured_gap` | `truth_gap` | `adapter_caveat` | Classification | "
        "Caveats | Evidence refs | Last validated |"
    )
    assert readiness_header in text


def test_adapter_validation_fixture_layout_exists() -> None:
    expected_paths = (
        FIXTURES_DIR / "project_template" / "README_TASK.md",
        FIXTURES_DIR / "project_template" / "pyproject.toml",
        FIXTURES_DIR / "project_template" / "src" / "normalize_port.py",
        FIXTURES_DIR / "project_template" / "tests" / "test_normalize_port.py",
        FIXTURES_DIR / "project_template" / ".cortex" / "artifacts" / "repomap" / "latest.json",
        FIXTURES_DIR / "prompts" / "pass_minimal.md",
        FIXTURES_DIR / "prompts" / "proof_hardening.md",
        FIXTURES_DIR / "prompts" / "probe_terminality.md",
        FIXTURES_DIR / "prompts" / "structured_gap.md",
        FIXTURES_DIR / "prompts" / "truth_gap.md",
        FIXTURES_DIR / "prompts" / "claude_note.md",
        FIXTURES_DIR / "prompts" / "gemini_note.md",
        FIXTURES_DIR / "prompts" / "openai_note.md",
        FIXTURES_DIR / "claude" / "PROVENANCE.json",
        FIXTURES_DIR / "claude" / "probe_lifecycle_hooks.json",
        FIXTURES_DIR / "claude" / "probe_lifecycle_hooks.session_events.json",
        FIXTURES_DIR / "claude" / "probe_lifecycle_hooks.status.json",
        FIXTURES_DIR / "claude" / "probe_stop_repair_brief.json",
        FIXTURES_DIR / "claude" / "probe_stop_repair_brief.session_events.json",
        FIXTURES_DIR / "claude" / "probe_stop_repair_brief.status.json",
        FIXTURES_DIR / "claude" / "probe_stop_repair_brief.hook_outputs.json",
        FIXTURES_DIR / "claude" / "probe_permission_path.json",
        FIXTURES_DIR / "claude" / "probe_permission_path.session_events.json",
        FIXTURES_DIR / "claude" / "probe_permission_path.status.json",
        FIXTURES_DIR / "gemini" / "PROVENANCE.json",
        FIXTURES_DIR / "openai" / "PROVENANCE.json",
        FIXTURES_DIR / "openai" / "assisted_preview.json",
        FIXTURES_DIR / "openai" / "assisted_preview.session_events.json",
        FIXTURES_DIR / "openai" / "assisted_preview.status.json",
        FIXTURES_DIR / "openai" / "probe_terminality.json",
        FIXTURES_DIR / "openai" / "probe_terminality.session_events.json",
        FIXTURES_DIR / "openai" / "probe_terminality.status.json",
    )
    for path in expected_paths:
        assert path.exists(), str(path)


def test_adapter_validation_openai_assisted_preview_note_and_fixture_are_present() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")
    fixture = FIXTURES_DIR / "openai" / "assisted_preview.json"

    assert "assisted_preview.*" in text
    assert "does not populate the shared readiness rows" in text
    assert fixture.exists()


def test_adapter_validation_openai_probe_terminality_note_and_fixture_are_present() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")
    fixture = FIXTURES_DIR / "openai" / "probe_terminality.json"

    assert "`probe_terminality`" in text
    assert "probe_terminality.*" in text
    assert "does not populate the shared readiness rows" in text
    assert fixture.exists()


def test_adapter_validation_positive_lane_split_is_explicit_and_proof_hardening_is_non_readiness() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")
    pass_minimal = (FIXTURES_DIR / "prompts" / "pass_minimal.md").read_text(encoding="utf-8")
    proof_hardening = (FIXTURES_DIR / "prompts" / "proof_hardening.md").read_text(encoding="utf-8")

    assert "`proof_hardening`" in text
    assert "supporting evaluation only" in text
    assert "does not populate the shared readiness rows" in text
    assert "older pre-split live" in text
    assert "minimal-fix prompt has already been revalidated" in text
    assert "must not be silently reinterpreted" in text
    assert "historical `pass_minimal` column name" in text

    assert "Keep this lane minimal." in pass_minimal
    assert "Do not widen the task into extra cleanup, extra proof" in pass_minimal
    assert "challenge_coverage" not in pass_minimal
    assert "requirement_audit.completeness_verdict" not in pass_minimal

    assert "supporting evaluation only" in proof_hardening
    assert "does not populate the shared" in proof_hardening
    assert "readiness rows" in proof_hardening
    assert "challenge_coverage" in proof_hardening
    assert "requirement_audit.completeness_verdict" in proof_hardening


def test_adapter_validation_claude_supplemental_notes_and_fixtures_are_present() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")

    for name in ("probe_permission_path", "probe_lifecycle_hooks", "probe_stop_repair_brief"):
        assert f"`{name}`" in text
        assert f"{name}.*" in text
        assert "does not populate the shared readiness rows" in text
        assert (FIXTURES_DIR / "claude" / f"{name}.json").exists()


def test_adapter_validation_claude_lifecycle_probe_locks_instructions_loaded_capture() -> None:
    metadata = json.loads((FIXTURES_DIR / "claude" / "probe_lifecycle_hooks.json").read_text(encoding="utf-8"))
    session_events = json.loads(
        (FIXTURES_DIR / "claude" / "probe_lifecycle_hooks.session_events.json").read_text(encoding="utf-8")
    )

    assert "InstructionsLoaded" in metadata["observed"]["hook_sequence"]
    instructions_loaded = [event for event in session_events["events"] if event["hook"] == "InstructionsLoaded"]
    assert instructions_loaded
    for event in instructions_loaded:
        payload = event["payload"]
        assert payload["hook_event_name"] == "InstructionsLoaded"
        assert payload["session_id"]
        assert payload["file_path"].endswith(".claude/CLAUDE.md")


def test_adapter_validation_claude_stop_repair_probe_locks_live_repair_brief() -> None:
    metadata = json.loads((FIXTURES_DIR / "claude" / "probe_stop_repair_brief.json").read_text(encoding="utf-8"))
    hook_outputs = json.loads(
        (FIXTURES_DIR / "claude" / "probe_stop_repair_brief.hook_outputs.json").read_text(encoding="utf-8")
    )

    assert "Stop" in metadata["observed"]["hook_sequence"]
    blocked_stop = next(
        item for item in hook_outputs["hook_outputs"] if item["hook"] == "Stop" and item["tag"] == "blocked_stop"
    )
    output = blocked_stop["output"]
    assert output["decision"] == "block"
    assert output["systemMessage"].startswith("Repair focus:")
    assert "requirement_audit.items" in output["systemMessage"] or "challenge_coverage" in output["systemMessage"]


def test_adapter_validation_claude_latest_surface_classification_is_present() -> None:
    text = CONTRACT_PATH.read_text(encoding="utf-8")

    assert "current official Claude hooks surface is broader than the shipped Cortex profile" in text
    for token in (
        "`PreCompact`",
        "`InstructionsLoaded`",
        "`Notification`",
        "`ConfigChange`",
        "`WorktreeCreate`",
        "`WorktreeRemove`",
        "`SessionEnd`",
        "`Setup`",
        "`UserPromptSubmit`",
        "`Elicitation`",
        "`ElicitationResult`",
        "`SubagentStart`",
        "`SubagentStop`",
        "`TaskCompleted`",
        "`TeammateIdle`",
    ):
        assert token in text
    for token in ("`probe-only`", "`docs/telemetry only`", "`reject for now`"):
        assert token in text


def test_adapter_validation_gemini_note_locks_strict_stop_guidance() -> None:
    text = (FIXTURES_DIR / "prompts" / "gemini_note.md").read_text(encoding="utf-8")

    assert "one-line `STOP_FIELDS_JSON` in the final response itself" in text
    assert "shell command" in text
    assert "bare booleans are not enough" in text
    for token in ("`stuck_declaration`", "`truth_claims`", "`requirement_audit`"):
        assert token in text


def test_adapter_validation_openai_note_locks_strict_stop_guidance() -> None:
    text = (FIXTURES_DIR / "prompts" / "openai_note.md").read_text(encoding="utf-8")

    assert "exact literal prefix `STOP_FIELDS_JSON:`" in text
    assert "structured_gap" in text
    assert "follow the scenario prompt" in text
    assert "shell command" in text
    assert "bare booleans are not enough" in text
    assert "repo-relative file refs with line numbers" in text
    assert "Do not use pytest node ids" in text
    assert '`status: "pass"` or' in text
    assert '`status: "fail"`' in text
    for token in ("`stuck_declaration`", "`truth_claims`", "`requirement_audit`"):
        assert token in text
