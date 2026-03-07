#!/usr/bin/env python3
"""Check tracked images for embedded metadata chunks/signatures."""

from __future__ import annotations

import argparse
import struct
import subprocess
from pathlib import Path
from typing import Iterable


REPO_ROOT = Path(__file__).resolve().parents[1]
IMAGE_EXTENSIONS = {".png", ".webp", ".jpg", ".jpeg"}
PNG_FORBIDDEN_CHUNKS = {b"tEXt", b"zTXt", b"iTXt", b"eXIf", b"caBX"}
WEBP_FORBIDDEN_CHUNKS = {b"EXIF", b"XMP ", b"ICCP", b"C2PA", b"JUMD", b"JUMB"}
JPEG_FORBIDDEN_SIGNATURES = (
    (b"Exif\x00\x00", "EXIF"),
    (b"http://ns.adobe.com/xap/1.0/", "XMP"),
    (b"ICC_PROFILE", "ICCP"),
    (b"C2PA", "C2PA"),
)


def _git_tracked_images() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    paths: list[Path] = []
    for line in result.stdout.splitlines():
        rel = line.strip()
        if not rel:
            continue
        path = REPO_ROOT / rel
        if path.suffix.lower() in IMAGE_EXTENSIONS and path.is_file():
            paths.append(path)
    return sorted(paths)


def _iter_paths(explicit_paths: list[str] | None) -> Iterable[Path]:
    if explicit_paths:
        for raw in explicit_paths:
            path = Path(raw)
            if not path.is_absolute():
                path = REPO_ROOT / path
            yield path
        return
    yield from _git_tracked_images()


def _check_png(path: Path, data: bytes) -> list[str]:
    findings: list[str] = []
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return [f"{path}: invalid PNG signature"]

    offset = 8
    length = len(data)
    while offset + 8 <= length:
        chunk_len = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        if chunk_type in PNG_FORBIDDEN_CHUNKS:
            findings.append(
                f"{path}: forbidden PNG metadata chunk {chunk_type.decode('ascii', errors='replace')}"
            )
        chunk_end = offset + 12 + chunk_len
        if chunk_end > length:
            findings.append(f"{path}: malformed PNG chunk structure")
            break
        offset = chunk_end
        if chunk_type == b"IEND":
            break
    return findings


def _check_webp(path: Path, data: bytes) -> list[str]:
    findings: list[str] = []
    if len(data) < 12 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        return [f"{path}: invalid WebP signature"]

    offset = 12
    length = len(data)
    while offset + 8 <= length:
        chunk_id = data[offset : offset + 4]
        chunk_size = int.from_bytes(data[offset + 4 : offset + 8], "little")
        if chunk_id in WEBP_FORBIDDEN_CHUNKS:
            findings.append(
                f"{path}: forbidden WebP metadata chunk {chunk_id.decode('ascii', errors='replace')}"
            )
        chunk_end = offset + 8 + chunk_size
        if chunk_end > length:
            findings.append(f"{path}: malformed WebP chunk structure")
            break
        offset = chunk_end + (chunk_size % 2)
    return findings


def _check_jpeg(path: Path, data: bytes) -> list[str]:
    findings: list[str] = []
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return [f"{path}: invalid JPEG signature"]

    offset = 2
    length = len(data)
    while offset < length:
        while offset < length and data[offset] != 0xFF:
            offset += 1
        if offset + 1 >= length:
            break
        marker = data[offset + 1]
        offset += 2

        if marker in {0x01, 0xD8, 0xD9} or 0xD0 <= marker <= 0xD7:
            continue
        if marker == 0xDA:
            break
        if offset + 2 > length:
            findings.append(f"{path}: malformed JPEG segment length")
            break
        seg_len = int.from_bytes(data[offset : offset + 2], "big")
        if seg_len < 2 or offset + seg_len > length:
            findings.append(f"{path}: malformed JPEG segment structure")
            break
        payload = data[offset + 2 : offset + seg_len]
        if 0xE0 <= marker <= 0xEF:
            for signature, label in JPEG_FORBIDDEN_SIGNATURES:
                if signature in payload:
                    findings.append(f"{path}: forbidden JPEG metadata signature {label}")
        offset += seg_len
    return findings


def _check_image(path: Path) -> list[str]:
    if not path.is_file():
        return [f"{path}: file not found"]
    if path.suffix.lower() not in IMAGE_EXTENSIONS:
        return [f"{path}: unsupported image extension"]
    data = path.read_bytes()
    suffix = path.suffix.lower()
    if suffix == ".png":
        return _check_png(path, data)
    if suffix == ".webp":
        return _check_webp(path, data)
    return _check_jpeg(path, data)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check images for embedded metadata")
    parser.add_argument(
        "--paths",
        nargs="+",
        help="explicit image paths to scan (default: tracked .png/.webp/.jpg/.jpeg files)",
    )
    args = parser.parse_args()

    findings: list[str] = []
    for path in _iter_paths(args.paths):
        findings.extend(_check_image(path))

    if findings:
        print("image metadata check failed")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print("image metadata check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
