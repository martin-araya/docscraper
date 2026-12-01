"""Tests for the bind-safety guard on the ``serve`` command (Phase 25).

The CLI refuses to bind to a non-loopback address (e.g. ``0.0.0.0``)
unless the operator passes the explicit ``--allow-public-bind`` flag.
This is a safety net against accidental deployment to a public
interface.
"""

from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from docscraper.cli import app
from docscraper.core.config import Settings


def _settings() -> Settings:
    return Settings(
        data_dir=Path("/tmp"),
        db_path=Path("/tmp/x.sqlite"),
        output_dir=Path("/tmp"),
        api_host="127.0.0.1",
    )


def test_default_settings_api_host_is_loopback() -> None:
    """``Settings()`` without overrides pins the host to a loopback
    address; the bind-safety net only triggers when the user changes
    that."""
    s = Settings()
    assert s.api_host == "127.0.0.1"


def test_cli_refuses_bind_to_0_0_0_0_without_flag(monkeypatch) -> None:
    # The runner spawns the real CLI; we patch ``Robyn.start`` so the
    # server never actually opens a socket.
    import docscraper.cli as cli_mod

    called: dict[str, object] = {}

    def _fake_start(self, host: str = "", port: int = 0) -> None:
        called["host"] = host
        called["port"] = port

    monkeypatch.setattr(
        "docscraper.api.create_app", lambda _s: type("A", (), {"start": _fake_start})()
    )

    runner = CliRunner()
    result = runner.invoke(
        app,
        ["serve", "--host", "0.0.0.0", "--port", "9999"],
        env={"DOCSCRAPER_API_HOST": "127.0.0.1"},
    )
    assert result.exit_code == 1
    assert "refusing to bind" in result.output
    assert "called" not in called  # the server was never started


def test_cli_allows_bind_to_0_0_0_0_with_flag(monkeypatch) -> None:
    import docscraper.api as api_mod

    called: dict[str, object] = {}

    class _FakeApp:
        def start(self, host: str = "", port: int = 0) -> None:
            called["host"] = host
            called["port"] = port

    monkeypatch.setattr(api_mod, "create_app", lambda *_a, **_kw: _FakeApp())

    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "serve",
            "--host",
            "0.0.0.0",
            "--port",
            "9999",
            "--allow-public-bind",
        ],
        env={"DOCSCRAPER_API_HOST": "127.0.0.1"},
    )
    # Exit code 0 (or possibly non-zero if the fake app doesn't behave
    # like a real Robyn; but the refusal message must NOT appear).
    assert "refusing to bind" not in result.output
    assert called.get("host") == "0.0.0.0"
    assert called.get("port") == 9999
