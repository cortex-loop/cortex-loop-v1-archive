from __future__ import annotations

import re
import subprocess
import tomllib
from pathlib import Path

import cortex_ops_cli._runtime_profile_templates as runtime_profile_templates

ROOT = Path(__file__).resolve().parents[1]

ACTIVE_DOCS = [
    ROOT / "CHANGELOG.md",
    ROOT / "README.md",
    ROOT / "START_HERE.md",
    ROOT / "ARCHITECTURE.md",
    ROOT / "MISSION.md",
    ROOT / "SOUL.md",
    ROOT / "SOUL_ADDENDUM.md",
    ROOT / "AGENTS.md",
    ROOT / "CONTRIBUTING.md",
    ROOT / "REPO_WORKFLOW.md",
    ROOT / "SECURITY.md",
    ROOT / "SUPPORT.md",
    ROOT / "docs" / "README.md",
    ROOT / "docs" / "ACTIVE_SURFACES.md",
    ROOT / "docs" / "LAUNCH_PLAN.md",
    ROOT / "docs" / "INSTALL.md",
    ROOT / "docs" / "ALPHA_TESTER_ONBOARDING.md",
    ROOT / "docs" / "LAUNCH_SITE_COPY.md",
    ROOT / "docs" / "HARDENING_INTAKE.md",
    ROOT / "docs" / "TRUST_BOUNDARY.md",
    ROOT / "docs" / "PACK_POLICY.md",
    ROOT / "docs" / "ADAPTERS.md",
    ROOT / "docs" / "ADAPTER_VALIDATION.md",
    ROOT / "docs" / "AGENT_EVENT_SCHEMA.md",
    ROOT / "docs" / "SECURE_DEFAULTS.md",
    ROOT / "docs" / "ja" / "README.md",
    ROOT / "docs" / "ja" / "OVERVIEW.md",
    ROOT / "docs" / "ja" / "START_HERE.md",
    ROOT / "docs" / "ja" / "INSTALL.md",
    ROOT / "docs" / "ja" / "ALPHA_TESTER_ONBOARDING.md",
    ROOT / "docs" / "ja" / "HARDENING_INTAKE.md",
    ROOT / "docs" / "ja" / "TRUST_BOUNDARY.md",
    ROOT / "docs" / "ja" / "PACK_POLICY.md",
    ROOT / "docs" / "ja" / "ADAPTERS.md",
    ROOT / "docs" / "ja" / "SECURE_DEFAULTS.md",
    ROOT / "docs" / "ja" / "SECURITY.md",
    ROOT / "docs" / "ja" / "SUPPORT.md",
]

INTERNAL_ENTRY_DOCS = [
    ROOT / "eval" / "README.md",
    ROOT / "eval" / "study" / "README.md",
    ROOT / "eval" / "study" / "mini_openai_ab" / "README.md",
]

ARCHIVE_ENTRYPOINTS = [
    ROOT / "docs" / "archive" / "README.md",
    ROOT / "docs" / "archive" / "plans" / "README.md",
    ROOT / "docs" / "archive" / "reference" / "README.md",
    ROOT / "_governance_archive" / "README.md",
]

ABSOLUTE_PATH_PATTERNS = (
    re.compile(r"/Users/[^\s\"')\]]+"),
    re.compile(r"[A-Za-z]:\\\\[^\s\"')\]]+"),
)

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
ALLOWED_DOC_EMAILS = {
    "conduct@cortex-loop.dev",
    "32343362+howaeri@users.noreply.github.com",
}

MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
CODE_SPAN_RE = re.compile(r"`([^`\n]+)`")
PATH_PREFIXES = (
    "README.md",
    "START_HERE.md",
    "ARCHITECTURE.md",
    "CONTRIBUTING.md",
    "REPO_WORKFLOW.md",
    "CHANGELOG.md",
    "CODE_OF_CONDUCT.md",
    "MISSION.md",
    "SECURITY.md",
    "SOUL.md",
    "SOUL_ADDENDUM.md",
    "SUPPORT.md",
    "AGENTS.md",
    "cortex.toml",
    "docs/",
    "eval/",
    "research/",
    "packs/",
    "claude/",
    "gemini/",
    "openai/",
    "tests/",
    "scripts/",
    ".github/",
    ".githooks/",
    "examples/",
    "_governance_archive/",
)
GENERATED_PROJECT_PATHS = {
    "tests/invariants/example_invariant_test.py",
}
FORBIDDEN_ACTIVE_AUTHORITY_REFS = (
    "docs/ATLAS_DELTA_LEDGER.md",
    "docs/CONTRIBUTOR_PACK_ONBOARDING.md",
    "docs/GEMINI_2_5_FLASH_TEST_LANE.md",
    "docs/WHY_CORTEX.md",
    "docs/REPOMAP_PARITY_CRITERIA.md",
    "docs/SHARE_STATUS.md",
    "docs/RELEASE_CHECKLIST.md",
    "docs/DEMO.md",
    "docs/CORTEX_CELL_ATLAS.md",
    "docs/TARGET_ARCHITECTURE_ATLAS.md",
    "docs/PUBLIC_REPO_CUTOVER.md",
    "docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md",
    "docs/archive/plans/A2_RELEASE_AND_KERNEL_MATH_PLAN.md",
)


def _tracked_markdown_scope() -> list[Path]:
    run = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files"],
        check=True,
        capture_output=True,
        text=True,
    )
    out: list[Path] = []
    allowed_archive = {
        "docs/archive/README.md",
        "docs/archive/plans/README.md",
        "docs/archive/reference/README.md",
        "_governance_archive/README.md",
    }
    for raw in run.stdout.splitlines():
        rel = raw.strip()
        if not rel.endswith(".md"):
            continue
        if rel.startswith("docs/archive/") and rel not in allowed_archive:
            continue
        if rel.startswith("_governance_archive/") and rel not in allowed_archive:
            continue
        if (
            rel.startswith(("docs/", "eval/", "research/", "claude/", "gemini/", "openai/"))
            or rel == "packs/README.md"
            or "/" not in rel
        ):
            path = ROOT / rel
            if path.is_file():
                out.append(path)
    return sorted(set(out))


def _scan_matches(path: Path, patterns: tuple[re.Pattern[str], ...]) -> list[str]:
    text = path.read_text(encoding="utf-8")
    matches: list[str] = []
    for pattern in patterns:
        found = pattern.findall(text)
        for token in found:
            normalized = token.strip()
            if normalized:
                matches.append(normalized)
    return sorted(set(matches))


def _doc_paths() -> list[Path]:
    return ACTIVE_DOCS + INTERNAL_ENTRY_DOCS + ARCHIVE_ENTRYPOINTS


def _resolve_link(path: Path, target: str) -> Path | None:
    token = target.split("#", 1)[0].strip()
    if not token or token.startswith(("http://", "https://", "mailto:", "#")):
        return None
    return (path.parent / token).resolve()


def _iter_repo_code_paths(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    out: list[str] = []
    for raw in CODE_SPAN_RE.findall(text):
        token = raw.strip().strip("()[]{}.,;:")
        token = token.split("::", 1)[0]
        if not token or " " in token or "*" in token or "<" in token:
            continue
        if token.startswith(PATH_PREFIXES):
            out.append(token.rstrip("/"))
    return sorted(set(out))


def test_markdown_scope_has_no_absolute_local_paths() -> None:
    offenders: dict[str, list[str]] = {}
    for path in _tracked_markdown_scope():
        matches = _scan_matches(path, ABSOLUTE_PATH_PATTERNS)
        if matches:
            offenders[str(path.relative_to(ROOT))] = matches
    assert offenders == {}


def test_markdown_scope_has_no_unapproved_email_addresses() -> None:
    offenders: dict[str, list[str]] = {}
    for path in _tracked_markdown_scope():
        text = path.read_text(encoding="utf-8")
        matches: list[str] = []
        for match in EMAIL_RE.finditer(text):
            # Ignore SSH remote syntax like git@github.com:org/repo.git.
            if text[match.end() : match.end() + 1] == ":":
                continue
            if match.group(0).lower() in ALLOWED_DOC_EMAILS:
                continue
            matches.append(match.group(0))
        if matches:
            offenders[str(path.relative_to(ROOT))] = sorted(set(matches))
    assert offenders == {}


def test_active_docs_and_archive_entrypoints_have_resolving_markdown_links() -> None:
    offenders: dict[str, list[str]] = {}
    for path in _doc_paths():
        missing: list[str] = []
        text = path.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK_RE.findall(text):
            resolved = _resolve_link(path, target)
            if resolved is None:
                continue
            if not resolved.exists():
                missing.append(target)
        if missing:
            offenders[str(path.relative_to(ROOT))] = sorted(set(missing))
    assert offenders == {}


def test_active_docs_and_archive_entrypoints_have_resolving_code_path_references() -> None:
    offenders: dict[str, list[str]] = {}
    for path in _doc_paths():
        missing: list[str] = []
        for token in _iter_repo_code_paths(path):
            if token in GENERATED_PROJECT_PATHS:
                continue
            if not (ROOT / token).exists():
                missing.append(token)
        if missing:
            offenders[str(path.relative_to(ROOT))] = sorted(set(missing))
    assert offenders == {}


def test_active_docs_do_not_use_archived_files_as_active_authority() -> None:
    offenders: dict[str, list[str]] = {}
    for path in ACTIVE_DOCS:
        text = path.read_text(encoding="utf-8")
        found = [token for token in FORBIDDEN_ACTIVE_AUTHORITY_REFS if token in text]
        if found:
            offenders[str(path.relative_to(ROOT))] = found
    assert offenders == {}


def test_core_doctrine_surfaces_teach_one_cortex() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    mission = (ROOT / "MISSION.md").read_text(encoding="utf-8")
    architecture = (ROOT / "ARCHITECTURE.md").read_text(encoding="utf-8")
    soul = (ROOT / "SOUL.md").read_text(encoding="utf-8")
    soul_addendum = (ROOT / "SOUL_ADDENDUM.md").read_text(encoding="utf-8")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    launch_plan = (ROOT / "docs" / "LAUNCH_PLAN.md").read_text(encoding="utf-8")

    assert "runtime-agnostic enforcement layer for AI coding agents" in readme
    assert "The stop path is the product." in readme
    assert "## What Cortex Is Not" in readme
    assert "path of least resistance becomes the path of best practice" in readme
    assert "path of least resistance becomes the path of best practice" in mission
    assert "## Anti-goals" in mission
    assert "The stop path is the product" in soul
    assert '"The stop path is the product" means Cortex is defined by what happens when an agent claims completion.' in architecture
    assert "## Kernel Role Map" in architecture
    assert "externalized executive-function layer at the completion boundary" in mission
    assert "executive function" in soul_addendum
    assert "completion-boundary enforcement mission" in agents
    assert "asked to believe anything the repo cannot support" in launch_plan


def test_reading_path_is_indexed_for_new_humans_and_agents() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")

    assert "Recommended Reading Path" in docs_index
    assert "Each active file should have one clear job." in docs_index
    assert "when an agent says it is done, should the system believe it?" in docs_index
    assert "[../README.md](../README.md)" in docs_index
    assert "[../ARCHITECTURE.md](../ARCHITECTURE.md)" in docs_index
    assert "[../MISSION.md](../MISSION.md)" in docs_index
    assert "[../SOUL.md](../SOUL.md)" in docs_index
    assert "[../SOUL_ADDENDUM.md](../SOUL_ADDENDUM.md)" in docs_index
    assert "[../AGENTS.md](../AGENTS.md)" in docs_index
    assert "[../REPO_WORKFLOW.md](../REPO_WORKFLOW.md)" in docs_index
    assert "[dossiers/README.md](dossiers/README.md)" in docs_index


def test_japanese_user_doc_mirrors_are_indexed_and_cross_linked() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    start_here = (ROOT / "START_HERE.md").read_text(encoding="utf-8")
    security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    support = (ROOT / "SUPPORT.md").read_text(encoding="utf-8")
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    overview_ja = (ROOT / "docs" / "ja" / "OVERVIEW.md").read_text(encoding="utf-8")
    start_here_ja = (ROOT / "docs" / "ja" / "START_HERE.md").read_text(encoding="utf-8")
    docs_index_ja = (ROOT / "docs" / "ja" / "README.md").read_text(encoding="utf-8")

    assert "Japanese: [README.ja.md](README.ja.md)" not in readme
    assert "Japanese: [START_HERE.ja.md](START_HERE.ja.md)" not in start_here
    assert "Japanese: [SECURITY.ja.md](SECURITY.ja.md)" not in security
    assert "Japanese: [SUPPORT.ja.md](SUPPORT.ja.md)" not in support
    assert "Japanese user-doc mirrors: [ja/README.md](ja/README.md)" in docs_index
    assert "## Japanese User-Doc Mirrors" in docs_index
    assert "Localized user-doc mirrors" in active_surfaces
    assert "originals remain canonical if translation wording ever drifts" in active_surfaces

    assert "英語の正本: [../../README.md](../../README.md)" in overview_ja
    assert "英語の正本: [../../START_HERE.md](../../START_HERE.md)" in start_here_ja
    assert "英語の正本: [../README.md](../README.md)" in docs_index_ja
    assert "[OVERVIEW.md](OVERVIEW.md)" in docs_index_ja
    assert "[START_HERE.md](START_HERE.md)" in docs_index_ja
    assert "[INSTALL.md](INSTALL.md)" in docs_index_ja
    assert "[TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)" in docs_index_ja


def test_internal_eval_entry_docs_are_explicitly_non_authoritative() -> None:
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    eval_index = (ROOT / "eval" / "README.md").read_text(encoding="utf-8")
    study = (ROOT / "eval" / "study" / "README.md").read_text(encoding="utf-8")
    mini = (ROOT / "eval" / "study" / "mini_openai_ab" / "README.md").read_text(encoding="utf-8")

    assert "Do not treat `eval/study/` as product or kernel design authority unless the task explicitly asks for study verification or study recovery." in agents
    assert "not downstream product interfaces and they are not product-design authority unless a task explicitly calls for study verification or study recovery" in active_surfaces
    assert "it is not product or kernel design authority" in eval_index
    assert "not a design authority for kernel or adapter work unless a task explicitly says to perform study verification or study recovery" in study
    assert "should not shape kernel or adapter design unless a task explicitly asks for study verification or study recovery" in mini


def test_primary_runtime_status_labels_match_between_readme_and_adapter_reference() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    adapters = (ROOT / "docs" / "ADAPTERS.md").read_text(encoding="utf-8")

    rows = (
        "| Claude Code | `cortex runtime install --profile claude` | Shipped |",
        "| Gemini CLI | `cortex runtime install --profile gemini` | Shipped with watchlist |",
        "| OpenAI Codex App Server (native) | `cortex runtime install --profile openai` | Experimental |",
        "| OpenAI Codex App Server (assisted) | `cortex runtime install --profile openai-assisted` | Experimental |",
    )
    adapter_rows = (
        "| Claude Code | `cortex.adapters.claude:ClaudeAdapter` | `claude` | Shipped |",
        "| Gemini CLI | `cortex.adapters.gemini:GeminiAdapter` | `gemini` | Shipped with watchlist |",
        "| OpenAI Codex App Server (native) | `cortex.adapters.openai:OpenAIAdapter` | `openai` | Experimental |",
        "| OpenAI Codex App Server (assisted) | `cortex.adapters.openai:OpenAIAdapter` | `openai-assisted` | Experimental |",
    )
    for row in rows:
        assert row in readme
    for row in adapter_rows:
        assert row in adapters


def test_package_metadata_teaches_current_cortex() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]

    assert project["description"] == "Runtime-agnostic enforcement layer for AI coding agents"
    assert "quality and judgment layer" not in project["description"].lower()
    assert "enforcement" in project["keywords"]
    assert "verification" in project["keywords"]


def test_build_system_is_minimal_and_local_toolchain_friendly() -> None:
    build_system = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["build-system"]

    assert build_system["requires"] == ["setuptools>=68"]
    assert build_system["build-backend"] == "setuptools.build_meta"


def test_launch_docs_are_the_active_authority() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    launch_plan = (ROOT / "docs" / "LAUNCH_PLAN.md").read_text(encoding="utf-8")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")

    assert "todos.md" not in docs_index
    assert "todos.md" not in active_surfaces
    assert "todos.md" not in launch_plan
    assert "todos.md" not in agents
    assert "Launch doctrine lives in [LAUNCH_PLAN.md](LAUNCH_PLAN.md)" in docs_index
    assert "Active launch doctrine and launch-status truth live in `docs/LAUNCH_PLAN.md`." in active_surfaces
    assert "Two-phase alpha strategy and phase boundaries live in `docs/ALPHA_RELEASE_PLAN.md`." in active_surfaces
    assert "active launch and launch-status" in launch_plan
    assert "Active launch/status authority: `docs/LAUNCH_PLAN.md`, `docs/ALPHA_RELEASE_PLAN.md`, `docs/INSTALL.md`, `docs/ADAPTERS.md`, `docs/ADAPTER_VALIDATION.md`" in agents


def test_active_docs_define_distinct_roles() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    mission = (ROOT / "MISSION.md").read_text(encoding="utf-8")
    architecture = (ROOT / "ARCHITECTURE.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    launch_plan = (ROOT / "docs" / "LAUNCH_PLAN.md").read_text(encoding="utf-8")
    install = (ROOT / "docs" / "INSTALL.md").read_text(encoding="utf-8")
    adapters = (ROOT / "docs" / "ADAPTERS.md").read_text(encoding="utf-8")
    adapter_validation = (ROOT / "docs" / "ADAPTER_VALIDATION.md").read_text(encoding="utf-8")
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")

    assert "## What Cortex Is Not" in readme
    assert "## Anti-goals" in mission
    assert "## Kernel Role Map" in architecture
    assert "source-of-truth authority map" in active_surfaces
    assert "launch/status control centered in `docs/LAUNCH_PLAN.md`" in active_surfaces
    assert "[LAUNCH_PLAN.md](LAUNCH_PLAN.md)" in docs_index
    assert "active launch and launch-status" in launch_plan
    assert "INSTALL.md" in active_surfaces
    assert "[INSTALL.md](INSTALL.md)" in docs_index
    assert "active install authority for Cortex" in install
    assert "[../SECURITY.md](../SECURITY.md)" in docs_index
    assert "Repository Release Controls" in security
    assert "[ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md)" in docs_index
    assert "This file remains the user-facing runtime status and caveat reference." in adapters
    assert "It does not replace [ADAPTERS.md](ADAPTERS.md)" in adapter_validation
    assert "shared `0.1` adapter release contract" in adapter_validation
    assert "supporting proof only" in adapter_validation
    assert "starts at `Unvalidated` and only changes when live evidence exists" in adapter_validation
    assert "## Runtime Summary" not in adapter_validation
    assert "[dossiers/README.md](dossiers/README.md)" in docs_index
    assert "## Critique-Support Analyses" in docs_index
    assert "[CLAUDE_BOUNDEDNESS_POSTMORTEM.md](CLAUDE_BOUNDEDNESS_POSTMORTEM.md)" in docs_index
    assert "[MODEL_KERNEL_ADAPTER_AUDIT.md](MODEL_KERNEL_ADAPTER_AUDIT.md)" in docs_index
    assert "## Maintainer Technical References" in docs_index
    assert "[KERNEL_MATH_NOTE.md](KERNEL_MATH_NOTE.md)" in docs_index
    assert "[KERNEL_MATH_IMPLEMENTATION_DECISION.md](KERNEL_MATH_IMPLEMENTATION_DECISION.md)" in docs_index
    assert "[dossiers/CORTEX_STATE_ANALYSIS.md](dossiers/CORTEX_STATE_ANALYSIS.md)" in docs_index
    assert "[dossiers/ADAPTER_IMPLEMENTATION_DOSSIER.md](dossiers/ADAPTER_IMPLEMENTATION_DOSSIER.md)" in docs_index
    assert "[dossiers/KERNEL_IMPLEMENTATION_DOSSIER.md](dossiers/KERNEL_IMPLEMENTATION_DOSSIER.md)" in docs_index
    assert "[dossiers/KERNEL_MATH_STATUS_DOSSIER.md](dossiers/KERNEL_MATH_STATUS_DOSSIER.md)" in docs_index
    assert "[dossiers/VALIDATION_EVIDENCE_DOSSIER.md](dossiers/VALIDATION_EVIDENCE_DOSSIER.md)" in docs_index


def test_dossier_folder_is_indexed_but_non_authoritative() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    dossier_index = (ROOT / "docs" / "dossiers" / "README.md").read_text(encoding="utf-8")

    assert "## External Review Dossiers" in docs_index
    assert "[dossiers/README.md](dossiers/README.md)" in docs_index
    assert "`docs/dossiers/**`" in active_surfaces
    assert "whole-system external-review packets" in active_surfaces
    assert "`docs/CLAUDE_BOUNDEDNESS_POSTMORTEM.md`" in active_surfaces
    assert "`docs/MODEL_KERNEL_ADAPTER_AUDIT.md`" in active_surfaces
    assert "`docs/KERNEL_MATH_NOTE.md`" in active_surfaces
    assert "`docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`" in active_surfaces
    assert "They are critique-support packets, not active authority." in dossier_index
    assert "[CORTEX_STATE_ANALYSIS.md](CORTEX_STATE_ANALYSIS.md)" in dossier_index
    assert "[ADAPTER_IMPLEMENTATION_DOSSIER.md](ADAPTER_IMPLEMENTATION_DOSSIER.md)" in dossier_index
    assert "[KERNEL_IMPLEMENTATION_DOSSIER.md](KERNEL_IMPLEMENTATION_DOSSIER.md)" in dossier_index
    assert "[KERNEL_MATH_STATUS_DOSSIER.md](KERNEL_MATH_STATUS_DOSSIER.md)" in dossier_index
    assert "[VALIDATION_EVIDENCE_DOSSIER.md](VALIDATION_EVIDENCE_DOSSIER.md)" in dossier_index


def test_dossier_folder_contains_five_canonical_dossiers() -> None:
    dossier_dir = ROOT / "docs" / "dossiers"
    assert (dossier_dir / "CORTEX_STATE_ANALYSIS.md").is_file()
    assert (dossier_dir / "ADAPTER_IMPLEMENTATION_DOSSIER.md").is_file()
    assert (dossier_dir / "KERNEL_IMPLEMENTATION_DOSSIER.md").is_file()
    assert (dossier_dir / "KERNEL_MATH_STATUS_DOSSIER.md").is_file()
    assert (dossier_dir / "VALIDATION_EVIDENCE_DOSSIER.md").is_file()


def test_claude_phase_b_latest_surface_addendum_is_reflected_in_authority_docs() -> None:
    adapters = (ROOT / "docs" / "ADAPTERS.md").read_text(encoding="utf-8")
    adapter_validation = (ROOT / "docs" / "ADAPTER_VALIDATION.md").read_text(encoding="utf-8")
    realization = (ROOT / "docs" / "CORTEX_REALIZATION_MODEL.md").read_text(encoding="utf-8")

    for text in (adapters, adapter_validation):
        for token in ("PreCompact", "Elicitation", "Setup"):
            assert token in text

    for token in ("PreCompact", "elicitation", "setup"):
        assert token in realization

    assert "captured `InstructionsLoaded` with a real session id" in adapters
    assert "captured live `InstructionsLoaded` payloads with real session ids" in adapter_validation
    assert "captured `InstructionsLoaded` with real session ids" in realization


def test_active_and_internal_entry_docs_do_not_reference_live_known_blockers_notes() -> None:
    offenders: dict[str, str] = {}
    for path in ACTIVE_DOCS + INTERNAL_ENTRY_DOCS:
        text = path.read_text(encoding="utf-8")
        if "KNOWN_BLOCKERS.md" in text:
            offenders[str(path.relative_to(ROOT))] = "KNOWN_BLOCKERS.md"
    assert offenders == {}


def _assert_install_update_uninstall_triplet(text: str) -> None:
    if "pipx install cortex-loop" in text:
        assert "pipx upgrade cortex-loop" in text
        assert "pipx uninstall cortex-loop" in text
    if "uv tool install cortex-loop" in text:
        assert "uv tool upgrade cortex-loop" in text
        assert "uv tool uninstall cortex-loop" in text


def test_install_authority_teaches_staged_install_truth() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    install = (ROOT / "docs" / "INSTALL.md").read_text(encoding="utf-8")

    assert "[INSTALL.md](INSTALL.md)" in docs_index
    assert "As of 2026-03-16, `cortex-loop 0.1.0a2` is the published final archival v1 release on PyPI." in install
    assert "`python3 -m pip index versions --pre cortex-loop`" in install
    assert "`https://pypi.org/project/cortex-loop/0.1.0a2/`" in install
    assert "Local-artifact proof: complete." in install
    assert "Live-index proof: complete on 2026-03-16 for `cortex-loop 0.1.0a2`." in install
    assert "pipx install cortex-loop" in install
    assert "uv tool install cortex-loop" in install
    assert "pipx inject cortex-loop pytest" in install
    assert "uv tool install --with pytest cortex-loop" in install
    assert "openai-assisted" in install
    assert "pipx ensurepath" in install
    assert "uv tool update-shell" in install
    _assert_install_update_uninstall_triplet(install)


def test_onboarding_and_launch_site_copy_track_live_install_truth() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    onboarding = (ROOT / "docs" / "ALPHA_TESTER_ONBOARDING.md").read_text(encoding="utf-8")
    site_copy = (ROOT / "docs" / "LAUNCH_SITE_COPY.md").read_text(encoding="utf-8")

    assert "[ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md)" in docs_index
    assert "[LAUNCH_SITE_COPY.md](LAUNCH_SITE_COPY.md)" in docs_index
    assert "[HARDENING_INTAKE.md](HARDENING_INTAKE.md)" in docs_index
    assert "Alpha-tester onboarding authority lives in `docs/ALPHA_TESTER_ONBOARDING.md`." in active_surfaces
    assert "Launch-site public-teaching authority lives in `docs/LAUNCH_SITE_COPY.md`." in active_surfaces
    assert "Public hardening intake authority lives in `docs/HARDENING_INTAKE.md`." in active_surfaces

    assert "pipx install cortex-loop" in onboarding
    assert "uv tool install cortex-loop" in onboarding
    assert "cortex init" in onboarding
    assert "cortex runtime install --profile claude" in onboarding
    assert "cortex check" in onboarding
    assert "pipx inject cortex-loop pytest" in onboarding
    assert "uv tool install --with pytest cortex-loop" in onboarding
    assert "openai-assisted" in onboarding
    assert "HARDENING_INTAKE.md" in onboarding
    assert "docs/archive/" not in onboarding

    assert "## What Cortex Is" in site_copy
    assert "## How It Works" in site_copy
    assert "## Runtime Support Today" in site_copy
    assert "## Installation" in site_copy
    assert "| Claude Code | `Shipped` |" in site_copy
    assert "| Gemini CLI | `Shipped with watchlist` |" in site_copy
    assert "| OpenAI Codex App Server | `Experimental` |" in site_copy
    assert "pipx install cortex-loop" in site_copy
    assert "uv tool install cortex-loop" in site_copy
    assert "cortex init" in site_copy
    assert "cortex runtime install --profile claude" in site_copy
    assert "cortex check" in site_copy
    assert "## Packs And Extensions" in site_copy
    assert "## Why Trust It" in site_copy
    assert "ADAPTER_VALIDATION.md" in site_copy
    assert "HARDENING_INTAKE.md" in site_copy
    assert "docs/archive/" not in site_copy


def test_openai_assisted_docs_teach_kernel_derived_bounded_correction() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    start_here = (ROOT / "START_HERE.md").read_text(encoding="utf-8")
    install = (ROOT / "docs" / "INSTALL.md").read_text(encoding="utf-8")
    onboarding = (ROOT / "docs" / "ALPHA_TESTER_ONBOARDING.md").read_text(encoding="utf-8")
    openai_runtime = (ROOT / "openai" / "OPENAI.md").read_text(encoding="utf-8")
    adapters = (ROOT / "docs" / "ADAPTERS.md").read_text(encoding="utf-8")

    assert "short kernel-owned completion preview, one short evidence-expectation line, and one kernel-derived corrective turn" in readme
    assert "short kernel-owned completion preview, one short evidence-expectation line, and one kernel-derived corrective turn aimed at the unresolved completion gap" in start_here
    assert "short kernel-owned completion preview, one short evidence-expectation line, and one kernel-derived corrective pass aimed at the unresolved completion gap" in install
    assert "short kernel-owned completion preview, one short evidence-expectation line, and one kernel-derived corrective pass aimed at the unresolved completion gap" in onboarding
    assert "short kernel-owned completion preview" in openai_runtime
    assert "short kernel-owned evidence expectation" in openai_runtime
    assert "starts assisted mode with the runtime banner, then the user task, then one short kernel-owned completion preview plus one short kernel-owned evidence expectation before the longer session context" in openai_runtime
    assert ".codex/cortex_openai_bridge.json" in openai_runtime
    assert "required_requirement_ids" in openai_runtime
    assert "--required-requirement-id <ID>" in openai_runtime
    assert "instead of inferring ids from prompt prose" in openai_runtime
    assert "override the profile value for that run" in openai_runtime
    assert "That corrective turn is derived from kernel-owned stop outputs" in openai_runtime
    assert "short kernel-owned completion preview" in adapters
    assert "short kernel-owned evidence expectation" in adapters
    assert "starts with the runtime banner, then the user task, then one short kernel-owned completion preview plus one short kernel-owned evidence expectation before the longer session context" in adapters
    assert ".codex/cortex_openai_bridge.json" in adapters
    assert "required_requirement_ids" in adapters
    assert "--required-requirement-id <ID>" in adapters
    assert "does not infer requirement ids from prompt prose" in adapters
    assert "override the profile value for that run" in adapters
    assert "That corrective turn is derived from kernel-owned stop outputs" in adapters


def _render_runtime_doc_fallback(render_fn) -> str:
    original = runtime_profile_templates._load_repo_template
    try:
        runtime_profile_templates._load_repo_template = lambda _rel_path, fallback: fallback
        return render_fn()
    finally:
        runtime_profile_templates._load_repo_template = original


def test_packaged_runtime_doc_fallbacks_match_repo_runtime_docs() -> None:
    pairs = (
        (ROOT / "claude" / "CLAUDE.md", runtime_profile_templates.render_claude_md),
        (ROOT / "gemini" / "GEMINI.md", runtime_profile_templates.render_gemini_md),
        (ROOT / "openai" / "OPENAI.md", runtime_profile_templates.render_openai_md),
    )

    for path, render_fn in pairs:
        assert _render_runtime_doc_fallback(render_fn) == path.read_text(encoding="utf-8")


def test_trust_boundary_and_pack_policy_are_active_authority() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    secure_defaults = (ROOT / "docs" / "SECURE_DEFAULTS.md").read_text(encoding="utf-8")
    trust_boundary = (ROOT / "docs" / "TRUST_BOUNDARY.md").read_text(encoding="utf-8")
    pack_policy = (ROOT / "docs" / "PACK_POLICY.md").read_text(encoding="utf-8")
    packs_readme = (ROOT / "packs" / "README.md").read_text(encoding="utf-8")
    site_copy = (ROOT / "docs" / "LAUNCH_SITE_COPY.md").read_text(encoding="utf-8")

    assert "[TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)" in docs_index
    assert "[PACK_POLICY.md](PACK_POLICY.md)" in docs_index
    assert "Trust-boundary authority lives in `docs/TRUST_BOUNDARY.md`." in active_surfaces
    assert "Pack policy authority lives in `docs/PACK_POLICY.md`." in active_surfaces
    assert "docs/TRUST_BOUNDARY.md" in security
    assert "[TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)" in secure_defaults
    assert "Trust boundary and pack review posture live in" in readme

    assert "## What Cortex Executes" in trust_boundary
    assert "## What Cortex Stores" in trust_boundary
    assert "## What Stays Local" in trust_boundary
    assert "## What Cortex Itself Never Uploads" in trust_boundary
    assert "## What Reviewed Means For Packs" in trust_boundary
    assert ".cortex/cortex.db" in trust_boundary
    assert ".cortex/status.json" in trust_boundary
    assert ".cortex/artifacts/repomap/latest.json" in trust_boundary

    assert "## `0.1` Posture" in pack_policy
    assert "## What Official Review Means" in pack_policy
    assert "## What Local Or Private Means" in pack_policy
    assert "## Pack Author Path" in pack_policy
    assert "no public registry or marketplace story" in pack_policy
    assert "not plugins" in pack_policy
    assert "session-events" in pack_policy

    assert "[../docs/PACK_POLICY.md](../docs/PACK_POLICY.md)" in packs_readme
    assert "### Trust Boundary" in site_copy
    assert "## Packs And Extensions" in site_copy
    assert "TRUST_BOUNDARY.md" in site_copy
    assert "PACK_POLICY.md" in site_copy


def test_public_hardening_intake_process_is_live() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    support = (ROOT / "SUPPORT.md").read_text(encoding="utf-8")
    intake = (ROOT / "docs" / "HARDENING_INTAKE.md").read_text(encoding="utf-8")
    template = (ROOT / ".github" / "ISSUE_TEMPLATE" / "hardening_report.yml").read_text(encoding="utf-8")
    site_copy = (ROOT / "docs" / "LAUNCH_SITE_COPY.md").read_text(encoding="utf-8")

    assert "[HARDENING_INTAKE.md](HARDENING_INTAKE.md)" in docs_index
    assert "Public hardening intake authority lives in `docs/HARDENING_INTAKE.md`." in active_surfaces
    assert "Launch hardening and first-run truth issues" in support
    assert "`cortex --version`" in support
    assert "`cortex-loop --version`" in support
    assert "runtime profile" in support
    assert "trust profile and execution mode when relevant" in support
    assert "Use This Intake For" in intake
    assert "Do Not Use This Intake For" in intake
    assert "Required Report Shape" in intake
    assert "Maintainer Handling" in intake
    assert "[../SECURITY.md](../SECURITY.md)" in intake
    assert "Use the GitHub issue chooser and select the `Hardening report` template." in intake
    assert "name: Hardening report" in template
    assert "description: Report a reproducible launch-surface problem" in template
    assert "launch surface" in template.lower()
    assert "Does this block a truthful first `cortex check`?" in template
    assert "HARDENING_INTAKE.md" in site_copy


def test_first_contact_install_docs_stay_truthful_before_public_flip() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    start_here = (ROOT / "START_HERE.md").read_text(encoding="utf-8")
    install = (ROOT / "docs" / "INSTALL.md").read_text(encoding="utf-8")

    for text in (readme, start_here):
        lowered = text.lower()
        assert "homebrew" not in lowered
        assert "brew install" not in lowered
    lowered = install.lower()
    assert "homebrew" not in lowered
    assert "brew install" not in lowered
    _assert_install_update_uninstall_triplet(install)

    assert "pip install cortex-loop" not in readme
    assert "pip install cortex-loop" not in start_here
    assert "pipx install cortex-loop" in readme
    assert "pipx install cortex-loop" in start_here
    assert "not yet published on PyPI" not in readme
    assert "not yet live on PyPI" not in start_here


def test_release_truth_and_publish_policy_are_explicit() -> None:
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    install = (ROOT / "docs" / "INSTALL.md").read_text(encoding="utf-8")
    workflow = (ROOT / "REPO_WORKFLOW.md").read_text(encoding="utf-8")
    security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")

    assert "0.1.0a2` pre-1.0 package line" in changelog
    assert "Historical repository tag `v0.1.0-alpha.1` is archival provenance" in changelog
    assert "`Unreleased` holds merged development work" in changelog
    assert "Final archival v1 enforcement-layer release." in changelog
    assert "GitHub Release is generated from the matching version section" in changelog
    assert "GitHub repo home finalized at `cortex-loop/cortex-loop`" in install
    assert "PyPI publication runs through `.github/workflows/publish.yml`" in install
    assert "Tag publication also creates the GitHub Release from the matching" in install
    assert "OIDC Trusted Publishing" in install
    assert "github.com/cortex-loop/cortex-loop" in workflow
    assert "The personal `howaeri/cortex-loop` repo is private archive-only context." in workflow
    assert "python scripts/repo_workflow.py sync-main" in workflow
    assert "Only explicit release-prep work may" in workflow
    assert "Tag `v<package-version>` from org `main`." in workflow
    assert "Public package publication must use GitHub OIDC Trusted Publishing." in workflow
    assert "Do not use or document long-lived PyPI API tokens as the primary path." in workflow
    assert "latest alpha tag" not in security
    assert "latest published package line" in security


def test_public_repo_cutover_is_archived_not_active_authority() -> None:
    docs_index = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    active_surfaces = (ROOT / "docs" / "ACTIVE_SURFACES.md").read_text(encoding="utf-8")
    launch_plan = (ROOT / "docs" / "LAUNCH_PLAN.md").read_text(encoding="utf-8")
    archive_index = (ROOT / "docs" / "archive" / "reference" / "README.md").read_text(encoding="utf-8")

    assert "PUBLIC_REPO_CUTOVER.md" not in docs_index
    assert "PUBLIC_REPO_CUTOVER.md" not in active_surfaces
    assert "PUBLIC_REPO_CUTOVER.md" not in launch_plan
    assert "PUBLIC_REPO_CUTOVER_2026-03-07.md" in archive_index


def test_runtime_status_copy_stays_out_of_archive_authority() -> None:
    adapters = (ROOT / "docs" / "ADAPTERS.md").read_text(encoding="utf-8")

    assert "docs/archive/GEMINI_2_5_FLASH_TEST_LANE.md" not in adapters
    assert "docs/archive/evidence/runtime-latency-baseline-2026-03-05.md" not in adapters
