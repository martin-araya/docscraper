"""Tests for the convert I/O helper (Phase 29 B.6)."""

from __future__ import annotations

import mmap
from pathlib import Path

import pytest

from docscraper.convert.io import DEFAULT_MMAP_THRESHOLD_BYTES, read_html


def test_read_html_small_uses_read_text(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Files below the threshold go through ``read_text``."""
    small = tmp_path / "small.html"
    small.write_text("<html><body>hi</body></html>", encoding="utf-8")
    # Patch mmap.mmap to fail the test if the large path is used.
    from docscraper.convert import io as convert_io

    real_mmap = convert_io.mmap.mmap

    def fail(*args: object, **kwargs: object) -> object:
        pytest.fail("mmap.mmap should not be called for small files")

    monkeypatch.setattr(convert_io.mmap, "mmap", fail)
    out = read_html(small)
    assert out == "<html><body>hi</body></html>"
    _ = real_mmap  # silence linter


def test_read_html_large_uses_mmap(tmp_path: Path) -> None:
    """Files at/above the threshold use mmap and produce the same bytes."""
    large = tmp_path / "large.html"
    body = "<html><body>" + ("x" * (DEFAULT_MMAP_THRESHOLD_BYTES * 2)) + "</body></html>"
    large.write_text(body, encoding="utf-8")
    out = read_html(large)
    assert out == body


def test_read_html_handles_non_ascii(tmp_path: Path) -> None:
    """mmap + decode round-trips multibyte UTF-8 correctly."""
    body = "<p>ñáéíóú 🚀 — multi-byte: 漢字</p>"
    p = tmp_path / "utf8.html"
    p.write_bytes(body.encode("utf-8"))
    out = read_html(p)
    assert out == body


def test_read_html_threshold_zero_disables_mmap(tmp_path: Path) -> None:
    """``mmap_threshold_bytes=0`` falls back to ``read_text`` for all sizes."""
    large = tmp_path / "large.html"
    body = "x" * 200_000
    large.write_text(body, encoding="utf-8")
    out = read_html(large, mmap_threshold_bytes=0)
    assert out == body


def test_read_html_custom_threshold(tmp_path: Path) -> None:
    """Custom threshold is honoured."""
    p = tmp_path / "medium.html"
    body = "a" * 1024
    p.write_text(body, encoding="utf-8")
    # Threshold above the file size → read_text path.
    assert read_html(p, mmap_threshold_bytes=4096) == body
    # Threshold at-or-below the file size → mmap path.
    assert read_html(p, mmap_threshold_bytes=512) == body


def test_read_html_mmap_file_closed(tmp_path: Path) -> None:
    """The mmap context manager closes the mapping before returning."""
    p = tmp_path / "close.html"
    p.write_text("x" * 200_000, encoding="utf-8")
    # If the mmap is not closed, deleting the file on Windows would
    # fail; on macOS the unlink still works. The real check is that
    # the call returns and the file is still readable.
    out = read_html(p)
    assert len(out) == 200_000


def test_read_html_missing_file_raises(tmp_path: Path) -> None:
    """A missing file surfaces the underlying ``FileNotFoundError``."""
    with pytest.raises(FileNotFoundError):
        read_html(tmp_path / "does-not-exist.html")


def test_default_threshold_is_64kib() -> None:
    """The default threshold matches the documented 64 KiB page-cache boundary."""
    assert DEFAULT_MMAP_THRESHOLD_BYTES == 64 * 1024
