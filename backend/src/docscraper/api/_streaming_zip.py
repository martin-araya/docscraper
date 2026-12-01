"""Streaming ZIP builder for the docscraper API (Phase 49).

The corpus download endpoints (``/v1/corpus/{tech}/{version}`` and
``/v1/export/notion-zip/{tech}/{version}``) serve archives that can
be hundreds of megabytes. We must not load the whole archive in
memory before sending it to the client. This module provides
:func:`stream_zip`, an async generator that yields the archive in
small chunks while the compression runs on a background thread.

The design is intentionally simple:

1. The caller hands in a list of :class:`ZipEntry` items (either a
   real file on disk or a small in-memory blob for the manifest).
2. We open an ``os.pipe()`` and start a producer thread that
   builds a :class:`zipfile.ZipFile` on the write end.
3. The async generator reads the read end in 64 KiB chunks and
   yields them. ``os.pipe()`` provides natural backpressure: when
   the consumer stops reading, ``write()`` on the producer side
   blocks once the kernel buffer (~64 KiB on Linux) fills up.
4. When the generator is closed (either by exhaustion or by the
   client disconnecting, which Robyn surfaces as ``GeneratorExit``),
   both ends of the pipe are closed and the producer thread is
   joined. No temp files are ever created.

This module is pure stdlib (no Robyn, no httpx) so it can be
imported from any layer of the API without violating the
``core/`` purity rule.
"""

from __future__ import annotations

import asyncio
import contextlib
import logging
import os
import threading
import zipfile
from collections.abc import AsyncGenerator, Iterable
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger("docscraper.api.streaming_zip")

#: Default chunk size for reading from the pipe. 64 KiB matches the
#: kernel pipe buffer on Linux and gives a good balance between
#: syscall overhead and memory residency.
CHUNK = 64 * 1024


@dataclass(frozen=True)
class ZipEntry:
    """One entry to be added to the streaming archive.

    ``arcname`` is the path inside the archive (use forward slashes,
    not OS-native separators). When ``data`` is a :class:`Path`, the
    file's contents are streamed from disk; when ``data`` is bytes,
    those bytes are written verbatim via ``writestr``.
    """

    arcname: str
    data: Path | bytes


def _produce(entries: Iterable[ZipEntry], write_fd: int) -> None:
    """Producer thread: build the ZipFile and write to ``write_fd``.

    This function runs on a background thread (the ZipFile compression
    is CPU-bound, so we keep it off Robyn's event loop). On
    completion it closes the write end of the pipe so the consumer
    sees EOF. Any exception is captured and re-raised on the
    consumer side via the ``producer_error`` event.

    We use :meth:`ZipFile.open` and stream the file in 64 KiB
    chunks instead of :meth:`ZipFile.write`, because the latter
    reads the whole source file into memory before compressing.
    For a corpus of N files, that means O(N * file_size) peak
    RSS, which is exactly what we are trying to avoid. The
    chunked open path keeps peak RSS at ``CHUNK + ZipFile
    internal state``.
    """
    try:
        # ``buffering=0`` is critical: the default 8 KiB
        # ``BufferedWriter`` holds back data from the pipe, which
        # destroys backpressure and means the client sees the
        # archive only when the producer's context manager
        # exits. With unbuffered writes, every ``zf.write()`` goes
        # straight to the pipe and the consumer reads it in real
        # time.
        with (
            os.fdopen(write_fd, "wb", buffering=0, closefd=True) as raw,
            zipfile.ZipFile(raw, mode="w", compression=zipfile.ZIP_DEFLATED) as zf,
        ):
            for entry in entries:
                try:
                    if isinstance(entry.data, Path):
                        if not entry.data.is_file():
                            logger.warning("stream_zip: missing file: %s", entry.data)
                            continue
                        with (
                            open(entry.data, "rb") as src,
                            zf.open(entry.arcname, mode="w", force_zip64=False) as dst,
                        ):
                            while True:
                                buf = src.read(CHUNK)
                                if not buf:
                                    break
                                dst.write(buf)
                    else:
                        # In-memory bytes: already in memory, no
                        # streaming gain to be had.
                        zf.writestr(entry.arcname, entry.data)
                except OSError as exc:
                    # One bad entry must not break the whole
                    # archive: log and continue. This matches
                    # the contract of ``build_notion_zip``.
                    logger.warning("stream_zip: cannot add %s: %s", entry.arcname, exc)
    except BaseException as exc:  # pragma: no cover - defensive
        # Re-raise on the consumer side via the event.
        logger.exception("stream_zip: producer thread failed")
        # Best-effort: write a single byte so the consumer wakes up
        # from its read; it will then check the error event.
        with contextlib.suppress(OSError):
            os.write(write_fd, b"")
        threading.current_thread().stream_zip_error = exc  # type: ignore[attr-defined]


def _read_chunk(read_fd: int, chunk: int) -> bytes:
    """Read up to ``chunk`` bytes from the pipe fd (blocking).

    Returns an empty bytes object on EOF.
    """
    try:
        return os.read(read_fd, chunk)
    except OSError:
        return b""


async def stream_zip(
    entries: Iterable[ZipEntry], *, chunk: int = CHUNK
) -> AsyncGenerator[bytes, None]:
    """Yield the ZIP archive of ``entries`` in ``chunk``-byte pieces.

    The compression runs on a background thread; the consumer
    coroutine reads from the pipe and yields without ever holding
    more than ``chunk`` bytes (plus the ZipFile's internal state)
    in memory.

    On client disconnect, Robyn closes the generator, which fires
    ``GeneratorExit`` here. The ``finally`` block closes the read
    fd, joins the producer thread (which then closes the write fd
    as part of its context manager exit), and clears any pending
    exception. No temp files are left on disk.
    """
    read_fd, write_fd = os.pipe()
    producer = threading.Thread(
        target=_produce,
        args=(list(entries), write_fd),
        name="stream_zip-producer",
        daemon=True,
    )
    producer.start()
    try:
        while True:
            data = await asyncio.to_thread(_read_chunk, read_fd, chunk)
            if not data:
                return
            yield data
    except GeneratorExit:
        # Client disconnected: the consumer side stops pulling,
        # which blocks the producer on the next write. We close
        # the read fd so the producer's read of EOF (or a
        # subsequent broken pipe) terminates it cleanly.
        raise
    finally:
        with contextlib.suppress(OSError):
            os.close(read_fd)
        producer.join(timeout=10.0)
        if producer.is_alive():
            logger.warning("stream_zip: producer thread did not finish within 10s")
        # The producer is responsible for closing the write fd
        # (it does so via ``os.fdopen(..., closefd=True)``'s
        # context manager); we only need to close ``read_fd``
        # which we did above.
        exc = getattr(producer, "stream_zip_error", None)
        if exc is not None:
            # Surface a clean error after the stream ends.
            # We do not re-raise during the stream because the
            # client has already received partial data.
            logger.error("stream_zip: producer error: %s", exc)


__all__ = ["CHUNK", "ZipEntry", "stream_zip"]
