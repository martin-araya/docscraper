"""Unit tests for the streaming ZIP helper (Phase 49)."""

from __future__ import annotations

import io
import os
import platform
import zipfile
from pathlib import Path

import pytest

from docscraper.api._streaming_zip import CHUNK, ZipEntry, stream_zip


async def _collect(gen):
    out = bytearray()
    async for chunk in gen:
        out.extend(chunk)
    return bytes(out)


async def test_stream_zip_produces_valid_archive() -> None:
    entries = [
        ZipEntry(arcname="hello.txt", data=b"hi there"),
        ZipEntry(arcname="sub/world.txt", data=b"goodbye"),
    ]
    blob = await _collect(stream_zip(entries))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        names = sorted(zf.namelist())
        assert names == ["hello.txt", "sub/world.txt"]
        assert zf.read("hello.txt") == b"hi there"
        assert zf.read("sub/world.txt") == b"goodbye"


async def test_stream_zip_supports_file_entries(tmp_path: Path) -> None:
    a = tmp_path / "a.md"
    a.write_text("# A\n")
    b = tmp_path / "b.md"
    b.write_text("# B\n" * 100)
    entries = [
        ZipEntry(arcname="a.md", data=a),
        ZipEntry(arcname="nested/b.md", data=b),
    ]
    blob = await _collect(stream_zip(entries))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        assert zf.read("a.md") == b"# A\n"
        assert zf.read("nested/b.md") == b"# B\n" * 100


async def test_stream_zip_skips_missing_files(tmp_path: Path) -> None:
    """A missing Path entry is logged and skipped, not raised."""
    real = tmp_path / "real.txt"
    real.write_text("ok")
    missing = tmp_path / "ghost.txt"  # never created
    entries = [
        ZipEntry(arcname="real.txt", data=real),
        ZipEntry(arcname="ghost.txt", data=missing),
    ]
    blob = await _collect(stream_zip(entries))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        assert zf.namelist() == ["real.txt"]


async def test_stream_zip_empty_entries() -> None:
    """An empty list produces a valid (empty) ZIP."""
    blob = await _collect(stream_zip([]))
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        assert zf.namelist() == []


async def test_stream_zip_respects_chunk_size() -> None:
    """A large entry yields in more than one chunk when chunk is small."""
    entries = [ZipEntry(arcname="big.bin", data=os.urandom(256 * 1024))]
    chunks: list[bytes] = []
    async for c in stream_zip(entries, chunk=8 * 1024):
        chunks.append(c)
    assert len(chunks) > 1
    blob = b"".join(chunks)
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        assert zf.read("big.bin") == entries[0].data  # type: ignore[arg-type]


async def test_stream_zip_release_fds_on_clean_exit() -> None:
    """The read fd is closed after the generator exhausts."""
    import psutil

    proc = psutil.Process()
    fds_before = proc.num_fds()
    async for _ in stream_zip([ZipEntry(arcname="a", data=b"x")]):
        pass
    fds_after = proc.num_fds()
    # We may have closed (fds_before - 1) fds (the read end); the
    # pipe is gone. Allow some slack for other transient fds.
    assert fds_after <= fds_before


async def test_stream_zip_closes_consumer_on_early_break() -> None:
    """``break`` from the consumer must release the pipe (no leak)."""
    import psutil

    proc = psutil.Process()
    fds_before = proc.num_fds()
    async for c in stream_zip(
        [ZipEntry(arcname="big", data=os.urandom(1024 * 1024))], chunk=8 * 1024
    ):
        # Pull just the first chunk and abandon the rest.
        break
    # Give the producer thread a moment to react to the closed read fd.
    import asyncio

    await asyncio.sleep(0.1)
    fds_after = proc.num_fds()
    assert fds_after <= fds_before


@pytest.mark.skipif(platform.system() == "Windows", reason="os.pipe semantics differ on Windows")
async def test_stream_zip_release_pipe_after_consumer_break() -> None:
    """Direct fd count check via ``/proc/self/fd`` (Linux only)."""
    if not Path("/proc/self/fd").exists():
        pytest.skip("/proc/self/fd not available on this platform")
    fds_before = set(os.listdir("/proc/self/fd"))
    gen = stream_zip([ZipEntry(arcname="big", data=os.urandom(64 * 1024))], chunk=4 * 1024)
    await gen.__anext__()  # pull one chunk
    await gen.aclose()  # explicit close (mimics client disconnect)
    fds_after = set(os.listdir("/proc/self/fd"))
    leaked = fds_before - fds_after
    # No new fds should have been added (the read fd was closed by aclose).
    new_fds = fds_after - fds_before
    assert not new_fds, f"new fds after aclose: {new_fds}"
    _ = leaked  # silence unused


def test_zip_entry_dataclass_is_hashable() -> None:
    """``ZipEntry`` is a frozen dataclass, so it is hashable and picklable."""
    e = ZipEntry(arcname="a", data=b"x")
    e2 = ZipEntry(arcname="a", data=b"x")
    assert e == e2
    assert hash(e) == hash(e2)


def test_default_chunk_is_64kib() -> None:
    assert CHUNK == 64 * 1024
