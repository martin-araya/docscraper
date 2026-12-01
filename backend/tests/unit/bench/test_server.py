"""Tests for bench.server.LocalHTTPServer."""

from __future__ import annotations

from pathlib import Path

import httpx
from bench.server import LocalHTTPServer, local_http_server


def test_server_serves_html(tmp_path: Path) -> None:
    (tmp_path / "index.html").write_text("<html>hi</html>", encoding="utf-8")
    with local_http_server(tmp_path) as server:
        r = httpx.get(server.url_for("index.html"), timeout=5.0)
        assert r.status_code == 200
        assert r.headers["content-type"].startswith("text/html")
        assert r.text == "<html>hi</html>"


def test_server_serves_nested_path(tmp_path: Path) -> None:
    sub = tmp_path / "v1"
    sub.mkdir()
    (sub / "page.html").write_text("<html>v1</html>", encoding="utf-8")
    with local_http_server(tmp_path) as server:
        r = httpx.get(server.url_for("v1/page.html"), timeout=5.0)
        assert r.status_code == 200
        assert r.text == "<html>v1</html>"


def test_server_404_on_missing(tmp_path: Path) -> None:
    with local_http_server(tmp_path) as server:
        r = httpx.get(server.url_for("missing.html"), timeout=5.0)
        assert r.status_code == 404


def test_server_etag_probe(tmp_path: Path) -> None:
    (tmp_path / "page.html").write_text("hello", encoding="utf-8")
    with local_http_server(tmp_path) as server:
        r1 = httpx.get(f"{server.base_url}/__bench__/etag/page.html", timeout=5.0)
        assert r1.status_code == 200
        assert "etag" in r1.headers
        etag = r1.headers["etag"]
        assert etag.startswith('W/"')
        # A 404 path doesn't go through the etag handler
        r2 = httpx.get(f"{server.base_url}/__bench__/etag/missing.html", timeout=5.0)
        assert r2.status_code == 404


def test_server_serves_gzip(tmp_path: Path) -> None:
    raw = b"<html>" + b"x" * 1000 + b"</html>"
    (tmp_path / "page.html").write_bytes(raw)
    with local_http_server(tmp_path) as server:
        r = httpx.get(
            server.url_for("page.html"),
            headers={"Accept-Encoding": "gzip"},
            timeout=5.0,
        )
        assert r.status_code == 200
        assert r.headers.get("content-encoding") == "gzip"
        assert r.content == raw


def test_server_serves_brotli(tmp_path: Path) -> None:
    raw = b"<html>" + b"y" * 1000 + b"</html>"
    (tmp_path / "page.html").write_bytes(raw)
    with local_http_server(tmp_path) as server:
        r = httpx.get(
            server.url_for("page.html"),
            headers={"Accept-Encoding": "br"},
            timeout=5.0,
        )
        assert r.status_code == 200
        assert r.headers.get("content-encoding") == "br"
        assert r.content == raw


def test_server_gzip_304(tmp_path: Path) -> None:
    raw = b"<html>" + b"z" * 200 + b"</html>"
    (tmp_path / "page.html").write_bytes(raw)
    with local_http_server(tmp_path) as server:
        r1 = httpx.get(
            server.url_for("page.html"),
            headers={"Accept-Encoding": "gzip"},
            timeout=5.0,
        )
        etag = r1.headers["etag"]
        r2 = httpx.get(
            server.url_for("page.html"),
            headers={"Accept-Encoding": "gzip", "If-None-Match": etag},
            timeout=5.0,
        )
        assert r2.status_code == 304
        assert r2.content == b""


def test_server_path_traversal_blocked(tmp_path: Path) -> None:
    (tmp_path / "safe.html").write_text("safe", encoding="utf-8")
    with local_http_server(tmp_path) as server:
        r = httpx.get(server.url_for("../etc/passwd"), timeout=5.0)
        # Either 404 (translation failed) or 400; never 200 with /etc/passwd
        assert r.status_code in (400, 404)
        assert "root:x:" not in r.text


def test_server_start_stop_lifecycle(tmp_path: Path) -> None:
    server = LocalHTTPServer(tmp_path)
    server.start()
    try:
        assert server.base_url.startswith("http://127.0.0.1:")
    finally:
        server.stop()
