from __future__ import annotations

import subprocess
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
DOSSIER_DIR = REPO_ROOT / "docs" / "dossiers"
TAG_TARGET = "v0.1.0a2"


def _git_head() -> str:
    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def _manifest_entries(manifest_path: Path) -> list[str]:
    entries: list[str] = []
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        entries.append(line)
    return entries


def _fence_language(path: str) -> str:
    suffix = Path(path).suffix
    return {
        ".py": "python",
        ".md": "md",
        ".json": "json",
        ".toml": "toml",
        ".yml": "yaml",
        ".yaml": "yaml",
        ".sh": "bash",
    }.get(suffix, "")


def _relative_link(dossier_path: Path, repo_path: str) -> str:
    return str(Path("../..") / repo_path)


def _render_file_map(dossier_path: Path, manifest_entries: list[str]) -> str:
    lines = []
    for entry in manifest_entries:
        target = _relative_link(dossier_path, entry)
        lines.append(f"- [{target}]({target})")
    return "\n".join(lines)


def _render_full_appendix(dossier_path: Path, manifest_path: Path, manifest_entries: list[str]) -> str:
    commit = _git_head()
    lines = [
        "This appendix is generated from an explicit final-v1 manifest.",
        "",
        f"- Manifest: [{manifest_path.name}](manifests/{manifest_path.name})",
        f"- Generation base commit: `{commit}`",
        f"- Frozen release tag target: `{TAG_TARGET}`",
        "",
        "### Appendix File Map",
        "",
        _render_file_map(dossier_path, manifest_entries),
        "",
        "### Full Source Snapshot",
        "",
    ]
    for entry in manifest_entries:
        source_path = REPO_ROOT / entry
        lines.append(f"### `{entry}`")
        lines.append("")
        lines.append(f"```{_fence_language(entry)}")
        lines.append(source_path.read_text(encoding="utf-8").rstrip("\n"))
        lines.append("```")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _replace_from_heading(path: Path, heading: str, replacement: str) -> None:
    text = path.read_text(encoding="utf-8")
    idx = text.index(heading)
    path.write_text(text[:idx] + replacement, encoding="utf-8")


def regenerate_kernel_dossier() -> None:
    dossier_path = DOSSIER_DIR / "KERNEL_IMPLEMENTATION_DOSSIER.md"
    manifest_path = DOSSIER_DIR / "manifests" / "kernel_appendix_manifest.txt"
    entries = _manifest_entries(manifest_path)
    rendered = (
        "## 10. Appendix File Map\n\n"
        "The full source appendix below is generated from the explicit manifest at "
        f"[{manifest_path.name}](manifests/{manifest_path.name}).\n\n"
        f"{_render_file_map(dossier_path, entries)}\n\n"
        "## 11. Full Source Appendix\n\n"
        f"{_render_full_appendix(dossier_path, manifest_path, entries)}"
    )
    _replace_from_heading(dossier_path, "## 10. Appendix File Map", rendered)


def regenerate_adapter_dossier() -> None:
    dossier_path = DOSSIER_DIR / "ADAPTER_IMPLEMENTATION_DOSSIER.md"
    manifest_path = DOSSIER_DIR / "manifests" / "adapter_appendix_manifest.txt"
    entries = _manifest_entries(manifest_path)
    rendered = (
        "## 11. Full Source Appendix\n\n"
        f"{_render_full_appendix(dossier_path, manifest_path, entries)}"
    )
    _replace_from_heading(dossier_path, "## 11. Full Source Appendix", rendered)


def main() -> int:
    regenerate_kernel_dossier()
    regenerate_adapter_dossier()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
