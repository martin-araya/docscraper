"""Local HTTP server used by the bench harness to serve fixtures.

The server is a :class:`http.server.HTTPServer` running in a daemon
thread. The handler is a :class:`SimpleHTTPRequestHandler` subclass that
serves files from a configurable root directory and returns deterministic
``ETag`` headers so the future Fase 5 (conditional GETs) can be measured
against this same server.
"""

from __future__ import annotations

import contextlib
import hashlib
import http.server
import os
import socket
import socketserver
import threading
from collections.abc import Iterator
from pathlib import Path


class _FixtureHandler(http.server.SimpleHTTPRequestHandler):
    root: Path  # injected by LocalHTTPServer

    def log_message(self, format: str, *args: object) -> None:
        if os.environ.get("DOCSCRAPER_BENCH_VERBOSE") == "1":
            super().log_message(format, *args)

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self) -> None:
        if self.path.startswith("/__bench__/etag/"):
            self._handle_etag_probe()
            return
        if self.path in ("/", "/index.html"):
            self.path = "/index.html"
        accept_encoding = self.headers.get("Accept-Encoding", "").lower()
        if "br" in accept_encoding:
            self._serve_encoded("br")
            return
        if "gzip" in accept_encoding:
            self._serve_encoded("gzip")
            return
        return super().do_GET()

    def _serve_encoded(self, encoding: str) -> None:
        rel = self.path.lstrip("/").split("?", 1)[0]
        target = self.translate_path("/" + rel)
        if not os.path.isfile(target):
            self.send_error(404, "fixture not found")
            return
        stat = os.stat(target)
        etag = _make_etag(stat.st_size, int(stat.st_mtime))
        if self.headers.get("If-None-Match") == etag:
            self.send_response(304)
            self.send_header("ETag", etag)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        body = _get_cached_body(target, encoding)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Encoding", encoding)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("ETag", etag)
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self) -> None:
        if self.path in ("/", "/index.html"):
            self.path = "/index.html"
        return super().do_HEAD()

    def _handle_etag_probe(self) -> None:
        rel = self.path.removeprefix("/__bench__/etag/")
        target = self.translate_path("/" + rel)
        if not os.path.isfile(target):
            self.send_error(404, "fixture not found")
            return
        stat = os.stat(target)
        etag = _make_etag(stat.st_size, int(stat.st_mtime))
        if self.headers.get("If-None-Match") == etag:
            self.send_response(304)
            self.send_header("ETag", etag)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("ETag", etag)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(stat.st_size))
        self.end_headers()
        # Stream the actual file body so clients can use this for full GETs
        with open(target, "rb") as f:
            self.wfile.write(f.read())

    def translate_path(self, path: str) -> str:
        # Strip query string, normalize leading slash
        rel = path.split("?", 1)[0].lstrip("/")
        full = (self.root / rel).resolve()
        # Guard against path traversal: ensure the resolved path is under root
        try:
            full.relative_to(self.root.resolve())
        except ValueError:
            return str(self.root)  # fall back to root; SimpleHTTPRequestHandler will 404
        return str(full)


class _ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def _make_etag(size: int, mtime: int) -> str:
    raw = f"{size}-{mtime}".encode()
    return f'W/"{hashlib.sha256(raw).hexdigest()[:16]}"'


# In-memory cache of compressed bodies so the bench doesn't pay the brotli
# compression cost on every request. A real server pre-compresses static
# assets; this just makes the bench more realistic.
_COMPRESSED_CACHE: dict[tuple[str, str], bytes] = {}


def _get_cached_body(target: str, encoding: str) -> bytes:
    key = (target, encoding)
    cached = _COMPRESSED_CACHE.get(key)
    if cached is not None:
        return cached
    with open(target, "rb") as f:
        raw = f.read()
    if encoding == "gzip":
        import gzip

        body = gzip.compress(raw)
    else:  # "br"
        import brotli

        body = brotli.compress(raw)
    _COMPRESSED_CACHE[key] = body
    return body


def clear_compressed_cache() -> None:
    _COMPRESSED_CACHE.clear()


class LocalHTTPServer:
    """Run an :class:`HTTPServer` in a daemon thread serving files from ``root``."""

    def __init__(self, root: Path, host: str = "127.0.0.1", port: int = 0) -> None:
        self._root = root
        self._host = host
        self._requested_port = port
        self._server: _ThreadedHTTPServer | None = None
        self._thread: threading.Thread | None = None

    @property
    def root(self) -> Path:
        return self._root

    @property
    def base_url(self) -> str:
        if self._server is None:
            raise RuntimeError("server not started")
        return f"http://{self._host}:{self._server.server_address[1]}"

    def url_for(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def start(self) -> None:
        handler = type(
            "_BoundFixtureHandler",
            (_FixtureHandler,),
            {"root": self._root},
        )
        self._server = _ThreadedHTTPServer((self._host, self._requested_port), handler)
        self._thread = threading.Thread(
            target=self._server.serve_forever, name="bench-http", daemon=True
        )
        self._thread.start()
        # Wait for the server to be ready (port bound)
        self._wait_ready()

    def _wait_ready(self, timeout_s: float = 5.0) -> None:
        deadline = threading.Event()
        port = self._server.server_address[1]  # type: ignore[union-attr]
        # The OS already bound the socket; the thread starts serve_forever.
        # Probe with a quick connect to ensure the listening socket is up.
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout_s)
            with contextlib.suppress(OSError):
                s.connect((self._host, port))
        _ = deadline  # kept for API symmetry; not needed for stdlib http.server

    def stop(self) -> None:
        if self._server is not None:
            self._server.shutdown()
            self._server.server_close()
            self._server = None
        if self._thread is not None:
            self._thread.join(timeout=2.0)
            self._thread = None

    def __enter__(self) -> LocalHTTPServer:
        self.start()
        return self

    def __exit__(self, *exc: object) -> None:
        self.stop()


@contextlib.contextmanager
def local_http_server(
    root: Path, host: str = "127.0.0.1", port: int = 0
) -> Iterator[LocalHTTPServer]:
    """Context manager wrapper around :class:`LocalHTTPServer`."""
    server = LocalHTTPServer(root, host=host, port=port)
    server.start()
    try:
        yield server
    finally:
        server.stop()


__all__ = ["LocalHTTPServer", "local_http_server"]
