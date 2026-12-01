"""Real Robyn server harness for integration tests (Fase 26).

Launches ``docscraper serve`` as a subprocess, waits for the server
to bind to its port, and tears it down on exit. The actual port
that Robyn picked is read from the CLI log (``Starting server at
http://127.0.0.1:PORT``) so the test always connects to the
correct port even if the requested one was busy and the CLI fell
back to another.

The server uses a fresh ``data_dir`` and ``config_dir`` per test
(``tmp_path``) so tests are isolated. The shared api_token is
``integration-secret`` (the test client uses this too).
"""

from __future__ import annotations

import os
import re
import signal
import socket
import subprocess
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

import httpx

# Match the log line that Robyn's Rust layer prints once it has
# actually bound the port. Earlier lines may still reference the
# requested port (e.g. ``Docs hosted at`` is logged with the
# requested port even if the CLI bumped it to another).
_STARTING_RE = re.compile(r"Starting server at http://127\.0\.0\.1:(\d+)")
# Match the JSON the CLI prints in ``serve``; carries the actually
# chosen host and port (so the test can compare).
_CLI_CONFIG_RE = re.compile(r'"port":\s*(\d+)')


@dataclass
class RealServer:
    """A running Robyn server that can be exercised over real HTTP."""

    settings: object  # docscraper.core.config.Settings
    base_url: str  # http://127.0.0.1:PORT
    process: subprocess.Popen
    port: int

    def get(self, path: str, **kwargs) -> httpx.Response:
        return httpx.get(self.base_url + path, **kwargs)

    def post(self, path: str, **kwargs) -> httpx.Response:
        return httpx.post(self.base_url + path, **kwargs)

    def request(self, method: str, path: str, **kwargs) -> httpx.Response:
        return httpx.request(method, self.base_url + path, **kwargs)


@contextmanager
def real_server(
    *,
    tmp_path: Path,
    api_token: str = "integration-secret",
    timeout_s: float = 15.0,
    processes: int = 1,
    stream_token_secret: str | None = None,
    expect_failure: bool = False,
) -> Iterator[RealServer]:
    """Start a Robyn server and yield a :class:`RealServer`.

    The server is started on a port that the harness hopes is free.
    If it's busy, the CLI may pick a different one — the harness
    reads the actual port from the log.

    ``processes`` controls the ``--processes`` CLI flag (Fase 48
    multi-process tests). ``stream_token_secret`` sets the
    corresponding env var. ``expect_failure=True`` makes the
    harness wait for the subprocess to exit instead of binding;
    it returns a :class:`RealServer` with ``port=0`` and the
    captured stderr in ``process``.
    """
    from docscraper.core.config import load_settings

    settings = load_settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token=api_token,
        cors_origins=["http://localhost:3000"],
        api_max_body_bytes=1024 * 1024,
        api_rate_limit_per_minute=0,  # disable in E2E to avoid 429 noise
    )
    settings.ensure_paths()
    # Seed a config file so /v1/sites returns a non-empty list.
    (settings.config_dir).mkdir(parents=True, exist_ok=True)
    (settings.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )
    (settings.config_dir / "react.yaml").write_text(
        "tech: react\nname: React\nbase_url: https://react.dev/\n",
        encoding="utf-8",
    )

    # Pick a port that's likely free. If it's taken, the CLI will
    # prompt and we cannot supply a TTY in subprocess — the CLI
    # actually loops calling ``input()`` which raises EOFError
    # immediately in a non-interactive subprocess. So we have to
    # pick a port that is free.
    port = _find_free_port()

    env = {
        **os.environ,
        "DOCSCRAPER_API_HOST": settings.api_host,
        "DOCSCRAPER_API_PORT": str(port),
        "DOCSCRAPER_CORS_ORIGINS": '["http://localhost:3000"]',
        "DOCSCRAPER_API_MAX_BODY_BYTES": "1048576",
        "DOCSCRAPER_API_RATE_LIMIT_PER_MINUTE": "0",
        "DOCSCRAPER_DATA_DIR": str(settings.data_dir),
        "DOCSCRAPER_DB_PATH": str(settings.db_path),
        "DOCSCRAPER_OUTPUT_DIR": str(settings.output_dir),
        "DOCSCRAPER_CONFIG_DIR": str(settings.config_dir),
        "DOCSCRAPER_API_PROCESSES": str(processes),
        "ROBYN_LOG_LEVEL": "WARN",
        "ROBYN_PORT": str(port),
    }
    if api_token is not None:
        env["DOCSCRAPER_API_TOKEN"] = api_token
    if stream_token_secret is not None:
        env["DOCSCRAPER_STREAM_TOKEN_SECRET"] = stream_token_secret
    env.setdefault("DOCSCRAPER_NOTION_TOKEN", "mock-notion-token")

    log_path = tmp_path / "server.log"
    cmd = [
        sys.executable,
        "-u",
        "-m",
        "docscraper",
        "serve",
        "--host",
        settings.api_host,
        "--port",
        str(port),
    ]
    if processes > 1:
        cmd += ["--processes", str(processes)]
    proc = subprocess.Popen(
        cmd,
        env=env,
        stdout=open(log_path, "w"),
        stderr=subprocess.STDOUT,
    )
    try:
        if expect_failure:
            # Wait for the subprocess to exit (the CLI aborts
            # before binding when the startup check fails).
            try:
                proc.wait(timeout=timeout_s)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
            yield RealServer(
                settings=settings,
                base_url="",
                process=proc,
                port=0,
            )
            return
        actual_port = _wait_for_starting_line(log_path, timeout_s=timeout_s)
        base_url = f"http://127.0.0.1:{actual_port}"
        _wait_for_healthy(base_url, timeout_s=timeout_s)
        yield RealServer(
            settings=settings,
            base_url=base_url,
            process=proc,
            port=actual_port,
        )
    finally:
        if proc.poll() is None:
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=5.0)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()


def _find_free_port() -> int:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]
    finally:
        s.close()


def _wait_for_starting_line(log_path: Path, *, timeout_s: float) -> int:
    """Poll the server log for the ``Starting server at`` line."""
    deadline = time.monotonic() + timeout_s
    last_exc: Exception | None = None
    while time.monotonic() < deadline:
        try:
            text = log_path.read_text()
        except (FileNotFoundError, OSError) as exc:
            last_exc = exc
            time.sleep(0.05)
            continue
        m = _STARTING_RE.search(text)
        if m:
            return int(m.group(1))
        time.sleep(0.05)
    # Server didn't start. Surface the log so the test can debug.
    if log_path.exists():
        snippet = log_path.read_text()[-2000:]
    else:
        snippet = "(no log file)"
    raise RuntimeError(
        f"Robyn server did not print 'Starting server at' within "
        f"{timeout_s}s. Last error: {last_exc}. Log tail:\n{snippet}"
    )


def _wait_for_healthy(base_url: str, *, timeout_s: float) -> None:
    """Poll ``/health`` until the server is ready to accept requests."""
    deadline = time.monotonic() + timeout_s
    last_exc: Exception | None = None
    while time.monotonic() < deadline:
        try:
            r = httpx.get(base_url + "/health", timeout=2.0)
            if r.status_code == 200:
                return
        except (httpx.RequestError, httpx.ConnectError) as exc:
            last_exc = exc
            time.sleep(0.1)
    raise RuntimeError(
        f"Robyn server did not respond to /health within {timeout_s}s. Last error: {last_exc}"
    )


__all__ = ["RealServer", "real_server"]
