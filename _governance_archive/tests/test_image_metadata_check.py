from __future__ import annotations

import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "image_metadata_check.py"


def _png_chunk(chunk_type: bytes, payload: bytes) -> bytes:
    return len(payload).to_bytes(4, "big") + chunk_type + payload + b"\x00\x00\x00\x00"


def _write_png(path: Path, extra_chunks: list[tuple[bytes, bytes]] | None = None) -> None:
    chunks = [
        _png_chunk(b"IHDR", b"\x00\x00\x00\x01\x00\x00\x00\x01\x08\x02\x00\x00\x00"),
        _png_chunk(b"IDAT", b"\x78\x9c\x63\x00\x00\x00\x02\x00\x01"),
    ]
    if extra_chunks:
        chunks.extend(_png_chunk(chunk_type, payload) for chunk_type, payload in extra_chunks)
    chunks.append(_png_chunk(b"IEND", b""))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + b"".join(chunks))


def _write_webp(path: Path, chunks: list[tuple[bytes, bytes]]) -> None:
    body = bytearray()
    for chunk_id, payload in chunks:
        body.extend(chunk_id)
        body.extend(len(payload).to_bytes(4, "little"))
        body.extend(payload)
        if len(payload) % 2:
            body.extend(b"\x00")
    riff_size = len(body) + 4
    path.write_bytes(b"RIFF" + riff_size.to_bytes(4, "little") + b"WEBP" + bytes(body))


def _write_jpeg(path: Path, app1_payload: bytes) -> None:
    length = len(app1_payload) + 2
    data = bytearray()
    data.extend(b"\xff\xd8")
    data.extend(b"\xff\xe1")
    data.extend(length.to_bytes(2, "big"))
    data.extend(app1_payload)
    data.extend(b"\xff\xd9")
    path.write_bytes(bytes(data))


def _run(*paths: Path) -> subprocess.CompletedProcess[str]:
    cmd = [sys.executable, str(SCRIPT)]
    if paths:
        cmd.extend(["--paths", *[str(path) for path in paths]])
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def test_image_metadata_check_passes_clean_png_and_webp(tmp_path: Path) -> None:
    png_path = tmp_path / "clean.png"
    webp_path = tmp_path / "clean.webp"
    _write_png(png_path)
    _write_webp(webp_path, [(b"VP8 ", b"\x00\x00\x00\x00")])

    result = _run(png_path, webp_path)

    assert result.returncode == 0
    assert "image metadata check passed" in result.stdout


def test_image_metadata_check_fails_on_png_text_metadata(tmp_path: Path) -> None:
    png_path = tmp_path / "dirty.png"
    _write_png(png_path, extra_chunks=[(b"tEXt", b"Author=Example")])

    result = _run(png_path)

    assert result.returncode == 1
    assert "forbidden PNG metadata chunk tEXt" in result.stdout


def test_image_metadata_check_fails_on_webp_c2pa_chunk(tmp_path: Path) -> None:
    webp_path = tmp_path / "dirty.webp"
    _write_webp(webp_path, [(b"VP8 ", b"\x00\x00\x00\x00"), (b"C2PA", b"metadata")])

    result = _run(webp_path)

    assert result.returncode == 1
    assert "forbidden WebP metadata chunk C2PA" in result.stdout


def test_image_metadata_check_fails_on_jpeg_exif_signature(tmp_path: Path) -> None:
    jpeg_path = tmp_path / "dirty.jpg"
    _write_jpeg(jpeg_path, b"Exif\x00\x00demo")

    result = _run(jpeg_path)

    assert result.returncode == 1
    assert "forbidden JPEG metadata signature EXIF" in result.stdout


def test_image_metadata_check_paths_mode_scans_only_requested_files(tmp_path: Path) -> None:
    clean_path = tmp_path / "clean.webp"
    dirty_path = tmp_path / "dirty.webp"
    _write_webp(clean_path, [(b"VP8 ", b"\x00\x00\x00\x00")])
    _write_webp(dirty_path, [(b"VP8 ", b"\x00\x00\x00\x00"), (b"EXIF", b"metadata")])

    result = _run(clean_path)

    assert result.returncode == 0
    assert "image metadata check passed" in result.stdout
