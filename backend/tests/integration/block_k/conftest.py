"""Shared fixtures for the Bloque K verification suite (Fase 46).

The suite uses :func:`tests.integration.api._server.real_server`
with the dev seed triple guard enabled (env var
``DOCSCRAPER_BLOCK_K_SEED=1``, ``debug=True``, ``api_host=127.0.0.1``).
The server fixture is module-scoped to keep the full ~50-check
suite under a few seconds; tests that need a different rate-limit
configuration use the dedicated ``real_rate_limited`` fixture.
"""

from __future__ import annotations

import json
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import httpx
import pytest

# Make ``tests.integration.api._server`` importable.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from tests.integration.api._server import real_server

REPO = Path(__file__).resolve().parent.parent.parent.parent
AUTH = {"Authorization": "Bearer integration-secret"}


def _seeded_real_server(tmp_path: Path, **overrides: Any) -> Iterator[Any]:
    """Yield a :class:`RealServer` with the dev seed guard enabled."""
    from docscraper.core.config import load_settings

    base = dict(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
        config_dir=tmp_path / "configs" / "sites",
        error_samples_dir=tmp_path / "errors",
        api_token="integration-secret",
        cors_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
        api_max_body_bytes=1024 * 1024,
        api_rate_limit_per_minute=0,
        debug=True,
        api_host="127.0.0.1",
    )
    base.update(overrides)
    settings = load_settings(**base)
    settings.ensure_paths()
    (settings.config_dir).mkdir(parents=True, exist_ok=True)
    (settings.config_dir / "actix.yaml").write_text(
        "tech: actix\nname: Actix\nbase_url: https://actix.rs/\n",
        encoding="utf-8",
    )

    port = _find_free_port()
    env = {
        "PATH": "/usr/bin:/bin:/usr/sbin:/sbin",
        "HOME": str(Path.home()),
        "DOCSCRAPER_BLOCK_K_SEED": "1",
        "DOCSCRAPER_API_HOST": settings.api_host,
        "DOCSCRAPER_API_PORT": str(port),
        "DOCSCRAPER_API_TOKEN": settings.api_token,
        "DOCSCRAPER_DEBUG": "1",
        "DOCSCRAPER_CORS_ORIGINS": json.dumps(settings.cors_origins),
        "DOCSCRAPER_API_MAX_BODY_BYTES": str(settings.api_max_body_bytes),
        "DOCSCRAPER_API_RATE_LIMIT_PER_MINUTE": str(settings.api_rate_limit_per_minute),
        "DOCSCRAPER_DATA_DIR": str(settings.data_dir),
        "DOCSCRAPER_DB_PATH": str(settings.db_path),
        "DOCSCRAPER_OUTPUT_DIR": str(settings.output_dir),
        "DOCSCRAPER_CONFIG_DIR": str(settings.config_dir),
        "DOCSCRAPER_ERROR_SAMPLES_DIR": str(settings.error_samples_dir),
        "DOCSCRAPER_NOTION_TOKEN": "mock-notion-token",
        "ROBYN_LOG_LEVEL": "WARN",
        "ROBYN_PORT": str(port),
    }
    log_path = tmp_path / "server.log"
    import signal
    import subprocess
    import time

    proc = subprocess.Popen(
        [
            sys.executable,
            "-u",
            "-m",
            "docscraper",
            "serve",
            "--host",
            settings.api_host,
            "--port",
            str(port),
        ],
        env=env,
        stdout=open(log_path, "w"),
        stderr=subprocess.STDOUT,
    )
    try:
        actual_port = _wait_for_starting_line(log_path, timeout_s=15.0)
        base_url = f"http://127.0.0.1:{actual_port}"
        _wait_for_healthy(base_url, timeout_s=15.0)
        yield type(
            "S",
            (),
            {
                "settings": settings,
                "base_url": base_url,
                "process": proc,
                "port": actual_port,
                "log_path": log_path,
            },
        )()
    finally:
        proc.send_signal(signal.SIGTERM)
        try:
            proc.wait(timeout=5.0)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def _find_free_port() -> int:
    import socket

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]
    finally:
        s.close()


def _wait_for_starting_line(log_path: Path, *, timeout_s: float) -> int:
    import re
    import time

    pattern = re.compile(r"Starting server at http://127\.0\.0\.1:(\d+)")
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            text = log_path.read_text()
        except (FileNotFoundError, OSError):
            time.sleep(0.05)
            continue
        m = pattern.search(text)
        if m:
            return int(m.group(1))
        time.sleep(0.05)
    snippet = log_path.read_text()[-2000:] if log_path.exists() else "(no log)"
    raise RuntimeError(f"Robyn server didn't start within {timeout_s}s.\nLog tail:\n{snippet}")


def _wait_for_healthy(base_url: str, *, timeout_s: float) -> None:
    import time

    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            r = httpx.get(base_url + "/health", timeout=2.0)
            if r.status_code == 200:
                return
        except (httpx.RequestError, httpx.ConnectError):
            time.sleep(0.1)
    raise RuntimeError(f"Robyn server didn't become healthy within {timeout_s}s")


@pytest.fixture(scope="module")
def real(tmp_path_factory):
    """Yield a :class:`RealServer` with the dev seed guard enabled."""
    tmp_path = tmp_path_factory.mktemp("block_k")
    yield from _seeded_real_server(tmp_path)


@pytest.fixture
def http(real) -> httpx.Client:
    return httpx.Client(
        base_url=real.base_url,
        headers=AUTH,
        timeout=10.0,
    )


@pytest.fixture
def cleared_errors(http):
    """Yield an http client with the errors table already cleared."""
    r = http.get("/v1/_dev/clear-errors")
    assert r.status_code == 200, r.text
    yield http
    # Final cleanup so a follow-up module run doesn't see leftovers.
    http.get("/v1/_dev/clear-errors")


__all__ = ["real", "http", "cleared_errors", "AUTH", "REPO"]
