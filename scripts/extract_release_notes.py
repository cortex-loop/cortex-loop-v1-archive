#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SECTION_RE = re.compile(r"^## \[(?P<version>[^\]]+)\](?: - .+)?$")


def extract_release_notes(text: str, version: str) -> str:
    lines = text.splitlines()
    active = False
    body: list[str] = []
    for line in lines:
        match = SECTION_RE.match(line)
        if match is not None:
            if active:
                break
            if match.group("version") == version:
                active = True
                continue
        if active:
            body.append(line)
    if not active:
        raise ValueError(f"Missing changelog section for version '{version}'.")
    rendered = "\n".join(body).strip()
    if not rendered:
        raise ValueError(f"Changelog section for version '{version}' is empty.")
    return rendered + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract GitHub Release notes from CHANGELOG.md.")
    parser.add_argument("--version", required=True, help="Package version without the leading tag prefix.")
    parser.add_argument("--changelog", default="CHANGELOG.md", help="Path to the changelog file.")
    parser.add_argument("--output", help="Optional output file for the extracted notes.")
    args = parser.parse_args(argv)

    text = Path(args.changelog).read_text(encoding="utf-8")
    try:
        notes = extract_release_notes(text, args.version)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.output:
        Path(args.output).write_text(notes, encoding="utf-8")
    else:
        sys.stdout.write(notes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
