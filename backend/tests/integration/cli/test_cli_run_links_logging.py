"""Integration tests for logging and real-time tailing in 'docscraper run-links' (Phase 64)."""

from __future__ import annotations

from pathlib import Path

import pytest
from bench.server import local_http_server
from typer.testing import CliRunner

from docscraper.cli import app


@pytest.fixture
def mock_server(tmp_path: Path):
    web_dir = tmp_path / "web"
    web_dir.mkdir(parents=True, exist_ok=True)
    (web_dir / "item1.html").write_text(
        "<html><head><title>Item 1</title></head><body><main><h1>Item 1</h1><p>Content for item 1.</p></main></body></html>",
        encoding="utf-8",
    )
    (web_dir / "item2.html").write_text(
        "<html><head><title>Item 2</title></head><body><article><h2>Item 2</h2><p>Content for item 2.</p></article></body></html>",
        encoding="utf-8",
    )
    with local_http_server(web_dir) as server:
        yield server


def test_cli_run_links_custom_log_file(mock_server, tmp_path: Path) -> None:
    base_url = mock_server.base_url
    txt_file = tmp_path / "links.txt"
    txt_file.write_text(
        f"{base_url}/item1.html\n{base_url}/item2.html\n",
        encoding="utf-8",
    )

    custom_log = tmp_path / "custom_logs" / "execution_trace.txt"
    db_file = tmp_path / "logging_test.sqlite"
    out_dir = tmp_path / "out_custom"

    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "run-links",
            str(txt_file),
            "--db-path",
            str(db_file),
            "--output-dir",
            str(out_dir),
            "--log-file",
            str(custom_log),
            "--wait",
        ],
    )
    assert result.exit_code == 0, f"CLI error: {result.stdout}"
    assert custom_log.exists(), "Custom log.txt was not created at specified path"

    log_content = custom_log.read_text(encoding="utf-8")
    assert "[DISCOVER]" in log_content
    assert "[FETCH]" in log_content
    assert "[EXTRACT]" in log_content
    assert "[CONVERT]" in log_content
    assert "[RESUMEN FINAL]" in log_content
    assert "Exitosos:         0" in log_content
    assert "Sospechosos:      2" in log_content
    assert "Fallidos:         0" in log_content


def test_cli_run_links_tail_mode(mock_server, tmp_path: Path) -> None:
    base_url = mock_server.base_url
    txt_file = tmp_path / "links.txt"
    txt_file.write_text(
        f"{base_url}/item1.html\n",
        encoding="utf-8",
    )

    db_file = tmp_path / "tail_test.sqlite"
    out_dir = tmp_path / "out_tail"

    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "run-links",
            str(txt_file),
            "--db-path",
            str(db_file),
            "--output-dir",
            str(out_dir),
            "--tail",
            "--wait",
        ],
    )
    assert result.exit_code == 0, f"CLI error: {result.stdout}"

    # Verify stdout contains streamed log lines
    stdout = result.stdout
    assert "[DISCOVER]" in stdout
    assert "[FETCH]" in stdout
    assert "[EXTRACT]" in stdout
    assert "[CONVERT]" in stdout
    assert "[RESUMEN FINAL]" in stdout
