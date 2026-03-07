#!/usr/bin/env python3
"""Validate fleet status payloads against PR-7 observability SLO contracts."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


def _load_payload(fleet_json: Path) -> dict[str, Any]:
    try:
        raw = fleet_json.read_text(encoding="utf-8")
        payload = json.loads(raw)
    except FileNotFoundError as exc:
        raise ValueError(f"fleet payload missing: {fleet_json}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"fleet payload is not valid JSON: {fleet_json} ({exc})") from exc
    if not isinstance(payload, dict):
        raise ValueError("fleet payload must be a JSON object")
    return payload


def _project_roots_by_value(projects: list[dict[str, Any]], key: str) -> dict[str, list[str]]:
    values: dict[str, list[str]] = defaultdict(list)
    for idx, project in enumerate(projects):
        root = project.get("root")
        if not isinstance(root, str) or not root.strip():
            root = f"<project_{idx}>"
        value = project.get(key)
        if isinstance(value, str):
            normalized = value.strip()
            if not normalized:
                raise ValueError(f"{key} missing/empty for project {root}")
            values[normalized].append(root)
            continue
        raise ValueError(f"{key} missing/invalid for project {root}")
    return dict(values)


def _validate_payload(payload: dict[str, Any], min_projects: int) -> tuple[int, str, str]:
    projects = payload.get("projects")
    if not isinstance(projects, list):
        raise ValueError("fleet payload missing projects list")
    if len(projects) < min_projects:
        raise ValueError(
            f"fleet payload has {len(projects)} projects but min_projects={min_projects}"
        )
    typed_projects: list[dict[str, Any]] = []
    for idx, project in enumerate(projects):
        if not isinstance(project, dict):
            raise ValueError(f"project entry at index {idx} is not an object")
        typed_projects.append(project)

    versions = _project_roots_by_value(typed_projects, "cortex_version")
    if len(versions) > 1:
        details = ", ".join(
            f"{version}: {', '.join(sorted(roots))}" for version, roots in sorted(versions.items())
        )
        raise ValueError(f"version drift detected: {details}")

    schemas = _project_roots_by_value(typed_projects, "config_schema_version")
    if len(schemas) > 1:
        details = ", ".join(
            f"{schema}: {', '.join(sorted(roots))}" for schema, roots in sorted(schemas.items())
        )
        raise ValueError(f"config schema drift detected: {details}")

    version = next(iter(versions.keys()))
    schema = next(iter(schemas.keys()))
    return len(typed_projects), version, schema


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fleet observability SLO drift checker")
    parser.add_argument("--fleet-json", required=True, help="Path to cortex fleet status JSON payload")
    parser.add_argument(
        "--min-projects",
        type=int,
        default=2,
        help="Minimum number of projects required for this check (default: 2)",
    )
    args = parser.parse_args(argv)

    if args.min_projects < 1:
        print("fleet slo check failed")
        print("- min_projects must be >= 1")
        return 1

    try:
        payload = _load_payload(Path(args.fleet_json).resolve())
        project_count, version, schema = _validate_payload(payload, args.min_projects)
    except ValueError as exc:
        print("fleet slo check failed")
        print(f"- {exc}")
        return 1

    print(
        "fleet slo check passed "
        f"(projects={project_count}, cortex_version={version}, config_schema_version={schema})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
