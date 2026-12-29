"""A small documentation site plus an app pointed at a temp workspace."""

from __future__ import annotations

import time
from collections.abc import Awaitable, Callable, Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

import pytest

from docscraper.core import load_settings, reset_settings_cache
from docscraper.tui.app import DocscraperApp

PAGES = 30


class _Handler(BaseHTTPRequestHandler):
    delay = 0.0

    def do_GET(self) -> None:
        if self.path.endswith((".xml", ".txt")) or self.path == "/docs/p3":
            self.send_error(404)
            return
        if self.path != "/docs/":
            time.sleep(self.delay)
        links = "".join(f'<a href="/docs/p{i}">p{i}</a> ' for i in range(PAGES))
        text = f"Contenido propio de {self.path}. " * 10
        # A title that looks like interface markup must be shown verbatim.
        body = (
            f"<html><head><title>[...slug] {self.path} [/b]</title></head><body><main>"
            f"<h1>[bold] {self.path} [/x]</h1><p>{text}</p>{links}</main></body></html>"
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_args: object) -> None:
        pass


@pytest.fixture
def site(request: pytest.FixtureRequest) -> Iterator[str]:
    handler = type("Handler", (_Handler,), {"delay": getattr(request, "param", 0.0)})
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/docs/"
    server.shutdown()


@pytest.fixture
def app(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[DocscraperApp]:
    monkeypatch.setenv("DOCSCRAPER_DB_PATH", str(tmp_path / "store.sqlite"))
    monkeypatch.setenv("DOCSCRAPER_OUTPUT_DIR", str(tmp_path / "out"))
    monkeypatch.setenv("DOCSCRAPER_DATA_DIR", str(tmp_path / "data"))
    reset_settings_cache()
    scratch = tmp_path / "scratch"
    scratch.mkdir()
    instance = DocscraperApp(load_settings(), scratch=scratch, origin=tmp_path)
    yield instance
    instance.manager.shutdown(timeout=3)


Until = Callable[[Callable[[], object]], Awaitable[None]]


@pytest.fixture
def until() -> Callable[..., Awaitable[None]]:
    async def wait(pilot, condition: Callable[[], object], seconds: float = 30) -> None:
        deadline = time.monotonic() + seconds
        while not condition():
            assert time.monotonic() < deadline, "timeout waiting for the interface"
            await pilot.pause(0.1)

    return wait
