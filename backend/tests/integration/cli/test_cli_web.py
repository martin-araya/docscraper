"""``web`` leaves a whole site in one Markdown file."""

from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

import pytest
from typer.testing import CliRunner

from docscraper.cli import app
from docscraper.core.models import RunStatus
from docscraper.http.client import HttpClient
from docscraper.store import Store
from docscraper.tui import data

# Path -> links. There is no sitemap: pages are only reachable by links.
LINKS = {
    "/": ["/about", "/blog/", "/file.pdf", "/download", "https://other.example/x", "mailto:a@b.c"],
    "/about": ["/", "/about#team"],
    "/blog/": ["post-1", "post-2?ref=home", "/blog"],
    "/blog/post-1": ["post-3"],
    "/blog/post-2?ref=home": [],
    "/blog/post-3": ["/gone"],
}


class Site(BaseHTTPRequestHandler):
    delay = 0.0
    sitemap: tuple[str, ...] = ()
    hits: list[str]

    def _send(self, body: str, kind: str = "text/html", status: int = 200) -> None:
        data_ = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data_)))
        self.end_headers()
        self.wfile.write(data_)

    def do_GET(self) -> None:
        self.hits.append(self.path)
        host = f"http://{self.headers['Host']}"
        if self.path == "/sitemap.xml" and self.sitemap:
            urls = "".join(f"<url><loc>{host}{path}</loc></url>" for path in self.sitemap)
            self._send(
                f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>',
                "application/xml",
            )
        elif self.path == "/plain":
            self._send(
                "<html><head><title>Sin main</title></head><body><nav>MENU</nav><h1>Hola</h1>"
                f"<p>{'Texto suelto. ' * 20}<a href='/credits'>créditos</a></p>"
                "<table><tr><th>a</th></tr><tr><td>1</td></tr></table>"
                "<script>window.location = '/about'</script></body></html>"
            )
        elif self.path == "/shop":
            items = "".join(
                f"<article><h3>Producto {n}</h3><p>Descripción larga {n}</p></article>"
                for n in range(5)
            )
            self._send(f"<html><head><title>Tienda</title></head><body>{items}</body></html>")
        elif self.path == "/spa":
            self._send(
                '<html><head><title>App</title></head><body><div id="root"></div>'
                '<script src="/app.js"></script></body></html>'
            )
        elif self.path == "/download":
            self._send("binary", "application/octet-stream")
        elif self.path == "/blog":
            self.send_response(301)
            self.send_header("Location", "/blog/")
            self.send_header("Content-Length", "0")
            self.end_headers()
        elif self.path in LINKS:
            time.sleep(self.delay)
            links = "".join(f'<a href="{href}">to {href}</a> ' for href in LINKS[self.path])
            text = f"Texto propio de {self.path}. " * 10
            self._send(
                f"<html><head><title>T {self.path}</title></head><body><main>"
                f"<h1>H {self.path}</h1><p>{text}</p><p>{links}</p></main></body></html>"
            )
        else:
            self._send("nope", status=404)

    def log_message(self, *_args: object) -> None:
        pass


@pytest.fixture
def server(request: pytest.FixtureRequest) -> Iterator[tuple[str, list[str]]]:
    hits: list[str] = []
    handler = type("Handler", (Site,), {"hits": hits, **getattr(request, "param", {})})
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}", hits
    httpd.shutdown()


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


def scan(*args: str) -> dict[str, object]:
    result = CliRunner().invoke(app, ["web", *args, "--json"])
    assert result.exit_code == 0, result.output
    return json.loads(result.stdout.strip().splitlines()[-1])


def written(tmp_path: Path) -> list[str]:
    root = tmp_path / "out"
    return sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file())


def test_follows_links_and_writes_only_one_file(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    base, hits = server
    payload = scan(base)
    name = base.removeprefix("http://").replace(":", "-") + ".md"
    assert written(tmp_path) == [f"web/{name}"]
    target = tmp_path / "out" / "web" / name
    assert payload["file"] == str(target)
    assert payload["pages"] == 6
    assert payload["failed"] == 1
    text = target.read_text(encoding="utf-8")
    for path in LINKS:
        assert f"Texto propio de {path}." in text
    assert f"- <{base}/gone>" in text
    assert "[to post-3](#p" in text
    assert "[to /about#team](#p2)" in text
    assert "/file.pdf" not in hits
    # Pages read while looking for links are not downloaded again.
    assert hits.count("/blog/post-1") == 1


def test_scan_is_in_the_history_and_in_the_reader(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    payload = scan(server[0])
    store = Store.open(tmp_path / "store.sqlite")
    try:
        (run,) = store.runs.list()
        assert run.status is RunStatus.FAILED  # one dead link
        assert run.counters["ok"] == 6
    finally:
        store.close()
    detail = data.run_detail(tmp_path / "store.sqlite", tmp_path / "out", run.id)
    assert detail is not None and detail.log_path.is_file()
    (corpus,) = data.list_corpora(tmp_path / "store.sqlite", tmp_path / "out")
    (page,) = data.corpus_pages(tmp_path / "store.sqlite", tmp_path / "out", corpus)
    assert (corpus.name, str(page.path)) == ("web", payload["file"])


def test_only_page_and_custom_file(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    target = tmp_path / "notas" / "about"
    payload = scan(f"{server[0]}/about", "--only-page", "-o", str(target))
    assert payload["file"] == f"{target}.md"
    assert payload["pages"] == 1
    assert written(tmp_path) == []


def test_pages_without_a_content_mark_keep_their_format(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    payload = scan(f"{server[0]}/plain", "--only-page")
    text = Path(str(payload["file"])).read_text(encoding="utf-8")
    assert "## Hola" in text
    assert f"[créditos]({server[0]}/credits)" in text
    assert "| a |" in text
    assert "MENU" not in text and "window.location" not in text


def test_a_list_of_articles_is_kept_whole(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    payload = scan(f"{server[0]}/shop", "--only-page")
    text = Path(str(payload["file"])).read_text(encoding="utf-8")
    assert [n for n in range(5) if f"Producto {n}" in text] == list(range(5))
    assert payload["needs_browser"] is False
    assert scan(f"{server[0]}/spa", "--only-page")["needs_browser"] is True


def test_section_and_limit(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    text = Path(str(scan(f"{server[0]}/blog/")["file"])).read_text(encoding="utf-8")
    assert "Texto propio de /blog/post-3." in text
    assert "Texto propio de /about." not in text
    limited = scan(server[0], "-n", "2")
    assert (limited["pages"], limited["truncated"]) == (2, True)


@pytest.mark.parametrize(
    "server", [{"sitemap": ("/", "/about", "/blog/post-3", "/file.pdf")}], indirect=True
)
def test_uses_the_sitemap(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    payload = scan(server[0])
    text = Path(str(payload["file"])).read_text(encoding="utf-8")
    assert "Texto propio de /blog/post-3." in text
    assert "Texto propio de /blog/post-1." not in text
    assert "/file.pdf" not in server[1]
    # A link of the first page that turns out not to be a page is no failure.
    assert (payload["pages"], payload["failed"]) == (4, 0)


@pytest.mark.parametrize("server", [{"sitemap": ("/", "/about", "/other")}], indirect=True)
def test_a_slow_sitemap_does_not_hold_the_scan(
    server: tuple[str, list[str]],
    tmp_path: Path,
    env: dict[str, str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr("docscraper.crawl.web._SITEMAP_SECONDS", 0)
    assert scan(server[0])["pages"] == 6


def test_respects_robots(
    server: tuple[str, list[str]],
    tmp_path: Path,
    env: dict[str, str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # robots.txt is never read for 127.0.0.1, so the rule is simulated.
    monkeypatch.setattr(HttpClient, "allowed_by_robots", lambda _self, url: "/blog" not in url)
    payload = scan(server[0])
    assert payload["pages"] == 2
    assert payload["robots_skipped"] == 1
    assert not [hit for hit in server[1] if hit.startswith("/blog/")]


@pytest.mark.parametrize("path", ["/gone", "/download"])
def test_a_page_that_cannot_be_read_is_an_error(
    server: tuple[str, list[str]], path: str, tmp_path: Path, env: dict[str, str]
) -> None:
    result = CliRunner().invoke(app, ["web", server[0] + path, "--json"])
    assert result.exit_code == 1
    assert json.loads(result.stdout.strip().splitlines()[-1])["error"]
    assert written(tmp_path) == []


def test_invalid_url(env: dict[str, str]) -> None:
    result = CliRunner().invoke(app, ["web", "no es una url"])
    assert result.exit_code == 1
    assert "URL" in result.output


@pytest.mark.parametrize("server", [{"delay": 0.4}], indirect=True)
def test_cancelling_keeps_the_previous_file(
    server: tuple[str, list[str]], tmp_path: Path, env: dict[str, str]
) -> None:
    target = tmp_path / "previo.md"
    target.write_text("anterior", encoding="utf-8")
    process = subprocess.Popen(
        [sys.executable, "-m", "docscraper", "web", server[0], "-c", "1", "-o", str(target)],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    deadline = time.monotonic() + 30
    while len(server[1]) < 4 and time.monotonic() < deadline:
        time.sleep(0.05)
    process.send_signal(signal.SIGINT)
    process.communicate(timeout=20)
    assert process.returncode != 0
    assert target.read_text(encoding="utf-8") == "anterior"
    assert [p.name for p in tmp_path.glob("*.md*")] == ["previo.md"]
