from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "truth_check.py"
REPO_ROOT = Path(__file__).resolve().parents[1]


def _write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _run(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


def _seed_pr7_truth_case(tmp_path: Path, packet_lines: list[str]) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [x] `NQ-8f` PR-7 SLO convergence (hybrid closeout, zero runtime delta).",
                "- [ ] Reliability SLO:",
                "- [x] Performance SLO:",
                "- [ ] Onboarding SLO:",
                "- [x] Security/process SLO:",
                "- [x] Observability SLO:",
                "- [ ] Publish share-ready tag only when PR-1..PR-8 gates pass.",
            ]
        ),
    )
    _write(tmp_path, "docs/evidence/public-ready/pr7-slo-program-status.md", "\n".join(packet_lines))
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 8",
                "- todos_open_checkboxes: 3",
                "- todos_complete_checkboxes: 5",
            ]
        ),
    )


def test_truth_check_passes_when_status_and_numeric_claims_match(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [ ] one",
                "- [x] two",
            ]
        ),
    )
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 3",
                "- todos_open_checkboxes: 1",
                "- todos_complete_checkboxes: 2",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 0
    assert "truth check passed" in result.stdout


def test_truth_check_fails_on_status_drift(tmp_path: Path) -> None:
    _write(tmp_path, "todos.md", "- [x] Non-repo-map Aider workflow parity.\n- [ ] one")
    _write(tmp_path, "README.md", "| Aider graft | Working (contract-tested; workflow parity complete) |")
    _write(tmp_path, "docs/SHARE_STATUS.md", "")
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 2",
                "- todos_open_checkboxes: 1",
                "- todos_complete_checkboxes: 1",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 1
    assert "missing file docs/SHARE_STATUS.md" in result.stdout


def test_truth_check_fails_on_numeric_drift(tmp_path: Path) -> None:
    _write(tmp_path, "todos.md", "- [x] Non-repo-map Aider workflow parity.\n- [ ] one")
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 999",
                "- todos_open_checkboxes: 1",
                "- todos_complete_checkboxes: 1",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 1
    assert "todos_total_checkboxes mismatch" in result.stdout


def test_truth_check_passes_when_core_loc_baseline_matches(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [ ] one",
                "- Hot-file pressure: `cortex/core.py` remains at compression target boundary (`4 LOC` vs `<= 580` target).",
            ]
        ),
    )
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 2",
                "- todos_open_checkboxes: 1",
                "- todos_complete_checkboxes: 1",
            ]
        ),
    )
    _write(
        tmp_path,
        "cortex/core.py",
        "\n".join(
            [
                "line1",
                "line2",
                "line3",
                "line4",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 0
    assert "truth check passed" in result.stdout


def test_truth_check_fails_when_core_loc_baseline_is_stale(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [ ] one",
                "- Hot-file pressure: `cortex/core.py` remains at compression target boundary (`3 LOC` vs `<= 580` target).",
            ]
        ),
    )
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 2",
                "- todos_open_checkboxes: 1",
                "- todos_complete_checkboxes: 1",
            ]
        ),
    )
    _write(
        tmp_path,
        "cortex/core.py",
        "\n".join(
            [
                "line1",
                "line2",
                "line3",
                "line4",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 1
    assert "core-loc-baseline-mismatch: claimed=3 observed=4" in result.stdout


def test_truth_check_passes_when_kernel_map_claim_has_file(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [ ] one",
                "- [x] `NQ-1b` pre-`NQ-2` certainty audit complete:",
                "  - canonical module map published (`docs/KERNEL_MAP.md`),",
            ]
        ),
    )
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 3",
                "- todos_open_checkboxes: 1",
                "- todos_complete_checkboxes: 2",
            ]
        ),
    )
    _write(tmp_path, "docs/KERNEL_MAP.md", "# Cortex Kernel Map\n")

    result = _run(tmp_path)
    assert result.returncode == 0
    assert "truth check passed" in result.stdout


def test_truth_check_fails_when_kernel_map_claim_file_is_missing(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [ ] one",
                "- [x] `NQ-1b` pre-`NQ-2` certainty audit complete:",
                "  - canonical module map published (`docs/KERNEL_MAP.md`),",
            ]
        ),
    )
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 3",
                "- todos_open_checkboxes: 1",
                "- todos_complete_checkboxes: 2",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 1
    assert "kernel-map-missing: docs/KERNEL_MAP.md referenced in todos.md" in result.stdout


def test_truth_check_passes_when_pr7_state_matches_todos(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [x] `NQ-8f` PR-7 SLO convergence (hybrid closeout, zero runtime delta).",
                "- [ ] Reliability SLO:",
                "- [x] Performance SLO:",
                "- [ ] Onboarding SLO:",
                "- [x] Security/process SLO:",
                "- [x] Observability SLO:",
                "- [ ] Publish share-ready tag only when PR-1..PR-8 gates pass.",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-STATE-V1",
                "PR7-SLO-State: reliability=open",
                "PR7-SLO-State: performance=pass",
                "PR7-SLO-State: onboarding_bootstrap=open",
                "PR7-SLO-State: onboarding_external_pr=open",
                "PR7-SLO-State: security_process=pass",
                "PR7-SLO-State: observability=pass",
            ]
        ),
    )
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 8",
                "- todos_open_checkboxes: 3",
                "- todos_complete_checkboxes: 5",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 0
    assert "truth check passed" in result.stdout


def test_truth_check_fails_when_pr7_state_mismatches_todos(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "todos.md",
        "\n".join(
            [
                "- [x] Non-repo-map Aider workflow parity.",
                "- [x] `NQ-8f` PR-7 SLO convergence (hybrid closeout, zero runtime delta).",
                "- [ ] Reliability SLO:",
                "- [x] Performance SLO:",
                "- [ ] Onboarding SLO:",
                "- [x] Security/process SLO:",
                "- [x] Observability SLO:",
                "- [x] Publish share-ready tag only when PR-1..PR-8 gates pass.",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/public-ready/pr7-slo-program-status.md",
        "\n".join(
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-STATE-V1",
                "PR7-SLO-State: reliability=pass",
                "PR7-SLO-State: performance=pass",
                "PR7-SLO-State: onboarding_bootstrap=open",
                "PR7-SLO-State: onboarding_external_pr=open",
                "PR7-SLO-State: security_process=pass",
                "PR7-SLO-State: observability=pass",
            ]
        ),
    )
    _write(
        tmp_path,
        "README.md",
        "\n".join(
            [
                "| Aider graft | Working (contract-tested; workflow parity complete) |",
                "| Full external pack ecosystem (`PK-*`) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/SHARE_STATUS.md",
        "\n".join(
            [
                "| Non-repo-map Aider workflow parity | Complete |",
                "| Pack ecosystem maturity (`PK-*` track) | Not complete |",
            ]
        ),
    )
    _write(
        tmp_path,
        "docs/evidence/kernel-magic/km8-truth-automation.md",
        "\n".join(
            [
                "- todos_total_checkboxes: 8",
                "- todos_open_checkboxes: 2",
                "- todos_complete_checkboxes: 6",
            ]
        ),
    )

    result = _run(tmp_path)
    assert result.returncode == 1
    assert "pr7-slo-state-consistency: checkbox mismatch for 'Reliability SLO:'" in result.stdout
    assert "PR-8 publish tag cannot be checked" in result.stdout


def test_truth_check_passes_for_current_repo() -> None:
    result = _run(REPO_ROOT)
    assert result.returncode == 0
    assert "truth check passed" in result.stdout


@pytest.mark.parametrize(
    ("packet_lines", "error_text"),
    [
        (
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-State: reliability=open",
            ],
            "PR7-SLO-STATE-V1 token must appear exactly once",
        ),
        (
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-STATE-V1",
                "PR7-SLO-State: reliability=open",
                "PR7-SLO-State: reliability=pass",
                "PR7-SLO-State: performance=pass",
                "PR7-SLO-State: onboarding_bootstrap=open",
                "PR7-SLO-State: onboarding_external_pr=open",
                "PR7-SLO-State: security_process=pass",
                "PR7-SLO-State: observability=pass",
            ],
            "duplicate state key: reliability",
        ),
        (
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-STATE-V1",
                "PR7-SLO-State: reliability_ci=pass",
                "PR7-SLO-State: reliability=open",
                "PR7-SLO-State: performance=pass",
                "PR7-SLO-State: onboarding_bootstrap=open",
                "PR7-SLO-State: onboarding_external_pr=open",
                "PR7-SLO-State: security_process=pass",
                "PR7-SLO-State: observability=pass",
            ],
            "unknown state key: reliability_ci",
        ),
        (
            [
                "Status: PASS",
                "Policy-ID: PR7-SLO-PROGRAM-V1",
                "PR7-SLO-STATE-V1",
                "PR7-SLO-State: reliability=done",
                "PR7-SLO-State: performance=pass",
                "PR7-SLO-State: onboarding_bootstrap=open",
                "PR7-SLO-State: onboarding_external_pr=open",
                "PR7-SLO-State: security_process=pass",
                "PR7-SLO-State: observability=pass",
            ],
            "invalid state value for reliability: done",
        ),
    ],
)
def test_truth_check_fails_on_invalid_pr7_state_token_block(
    tmp_path: Path, packet_lines: list[str], error_text: str
) -> None:
    _seed_pr7_truth_case(tmp_path, packet_lines)
    result = _run(tmp_path)
    assert result.returncode == 1
    assert error_text in result.stdout
