"""``crawl-links`` shows up in the run history and can be cancelled."""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

import pytest
from typer.testing import CliRunner

from docscraper.cli import app
from docscraper.core import load_settings
from docscraper.core.models import RunStatus
from docscraper.export.options import ExportOptions
from docscraper.export.tree import build_export_tree
from docscraper.store import Store


def _handler(delay: float) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path.endswith((".xml", ".txt")) or "missing" in self.path:
                self.send_error(404)
                return
            if self.path != "/docs/":
                time.sleep(delay)
            links = "".join(f'<a href="/docs/p{i}">p{i}</a>' for i in range(8))
            text = f"Contenido propio de la ruta {self.path}. " * 10
            body = (
                f"<html><head><title>T {self.path}</title></head><body><main>"
                f"<h1>H {self.path}</h1><p>{text}</p>{links}</main></body></html>"
            ).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_args: object) -> None:
            pass

    return Handler


@pytest.fixture
def site(request: pytest.FixtureRequest):
    server = ThreadingHTTPServer(("127.0.0.1", 0), _handler(getattr(request, "param", 0.0)))
    server.daemon_threads = True
    Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/docs/"
    server.shutdown()


@pytest.fixture
def env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, str]:
    values = {
        "DOCSCRAPER_DB_PATH": str(tmp_path / "store.sqlite"),
        "DOCSCRAPER_OUTPUT_DIR": str(tmp_path / "out"),
        "DOCSCRAPER_DATA_DIR": str(tmp_path / "data"),
        "DOCSCRAPER_RUN_IDS_FILE": str(tmp_path / "ids.txt"),
    }
    for key, value in values.items():
        monkeypatch.setenv(key, value)
    return {**os.environ, **values}


def _args(site: str, tmp_path: Path, *extra: str) -> list[str]:
    return ["crawl-links", site, "--scrape", "-t", "demo", *extra]


def _runs(tmp_path: Path):
    store = Store.open(tmp_path / "store.sqlite")
    try:
        return store.runs.list()
    finally:
        store.close()


def test_crawl_is_recorded_and_exportable(site: str, tmp_path: Path, env: dict[str, str]) -> None:
    for _ in range(2):
        result = CliRunner().invoke(app, _args(site, tmp_path, "--json"))
        assert result.exit_code == 0, result.output
    payload = json.loads(result.stdout[result.stdout.index("\n{\n") :])
    assert payload["tech"] == "demo"

    runs = _runs(tmp_path)
    assert len(runs) == 2
    assert runs[0].id == (tmp_path / "ids.txt").read_text().split()[-1]
    assert runs[0].status is RunStatus.SUCCEEDED
    assert runs[0].counters["ok"] == payload["plans"][0]["total_urls"] == 9

    logs = CliRunner().invoke(app, ["logs", runs[0].id])
    assert logs.exit_code == 0, logs.output
    assert "[FETCH]" in logs.stdout

    store = Store.open(tmp_path / "store.sqlite")
    pages = [p for p in store.pages.list_for_tech_version("demo", "crawl") if p.markdown_path]
    store.close()
    tree = build_export_tree(
        load_settings(),
        "demo",
        "crawl",
        pages,
        options=ExportOptions(target="obsidian", tech="demo", version="crawl"),
        export_root=tmp_path / "vault",
    )
    assert len(tree.notes) == 9
    assert not any(n.export_rel.stem.endswith("-2") for n in tree.notes)


def test_no_scrape_is_not_a_run(site: str, tmp_path: Path, env: dict[str, str]) -> None:
    result = CliRunner().invoke(app, ["crawl-links", site, "--no-scrape", "--json"])
    assert result.exit_code == 0, result.output
    assert not (tmp_path / "ids.txt").exists()


def test_discovered_list_skips_discovery(site: str, tmp_path: Path, env: dict[str, str]) -> None:
    listing = tmp_path / "links.txt"
    listing.write_text(f"{site}\n{site}p1\n{site}p2\n")
    result = CliRunner().invoke(
        app, _args(site, tmp_path, "--discovered-list", str(listing), "--json")
    )
    assert result.exit_code == 0, result.output
    assert _runs(tmp_path)[0].counters["total"] == 3


@pytest.mark.parametrize("site", [1.0], indirect=True)
@pytest.mark.parametrize("how", ["store", "sigint"])
def test_cancel_stops_the_process(how: str, site: str, tmp_path: Path, env: dict[str, str]) -> None:
    listing = tmp_path / "links.txt"
    listing.write_text("".join(f"{site}p{i}\n" for i in range(60)))
    args = _args(site, tmp_path, "-c", "1", "--discovered-list", str(listing))
    proc = subprocess.Popen(
        [sys.executable, "-m", "docscraper", *args],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        deadline = time.monotonic() + 20
        ids = tmp_path / "ids.txt"
        while not ids.exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        run_id = ids.read_text().strip()
        if how == "store":
            store = Store.open(tmp_path / "store.sqlite")
            store.runs.cancel(run_id)
            store.close()
        else:
            time.sleep(0.5)
            proc.send_signal(signal.SIGINT)
        out, _ = proc.communicate(timeout=15)
    finally:
        proc.kill()
    assert proc.returncode != 0, out
    assert _runs(tmp_path)[0].status is RunStatus.CANCELLED
