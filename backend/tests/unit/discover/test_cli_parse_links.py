"""Unit tests for the CLI `docscraper parse-links` command (Fase 62)."""

from __future__ import annotations

import json
from pathlib import Path

import respx
from typer.testing import CliRunner

from docscraper.cli import app

runner = CliRunner()


def test_cli_parse_links_txt_human_readable(tmp_path: Path) -> None:
    sample = tmp_path / "urls.txt"
    sample.write_text(
        "https://example.com/one\n# comment\nhttps://example.com/two [tech=react]\n",
        encoding="utf-8",
    )

    result = runner.invoke(app, ["parse-links", str(sample)])
    assert result.exit_code == 0
    assert "Found: 2 valid URLs" in result.output
    assert "https://example.com/one" in result.output
    assert "https://example.com/two" in result.output


def test_cli_parse_links_json_output(tmp_path: Path) -> None:
    sample = tmp_path / "urls.txt"
    sample.write_text(
        "https://example.com/item\ninvalid-url\nhttps://example.com/item\n",
        encoding="utf-8",
    )

    result = runner.invoke(app, ["parse-links", str(sample), "--json"])
    assert result.exit_code == 0
    data = json.loads(result.output)
    assert data["total_found"] == 1
    assert data["duplicates_dropped"] == 1
    assert data["errors_count"] == 1
    assert len(data["links"]) == 1
    assert data["links"][0]["url"] == "https://example.com/item"


def test_cli_parse_links_markdown_file(tmp_path: Path) -> None:
    md = tmp_path / "links.md"
    md.write_text(
        "# Header\n[Documentation](https://doc.rust-lang.org/book)\n",
        encoding="utf-8",
    )

    result = runner.invoke(app, ["parse-links", str(md), "--json"])
    assert result.exit_code == 0
    data = json.loads(result.output)
    assert data["total_found"] == 1
    assert data["links"][0]["label"] == "Documentation"
    assert data["links"][0]["url"] == "https://doc.rust-lang.org/book"


def test_cli_parse_links_direct_url() -> None:
    result = runner.invoke(app, ["parse-links", "https://news.ycombinator.com"])
    assert result.exit_code == 0
    assert "https://news.ycombinator.com" in result.output


def test_cli_parse_links_stdin() -> None:
    result = runner.invoke(
        app,
        ["parse-links", "-"],
        input="https://example.com/from-stdin\n",
    )
    assert result.exit_code == 0
    assert "https://example.com/from-stdin" in result.output


def test_cli_parse_links_missing_file_exits_1(tmp_path: Path) -> None:
    missing = tmp_path / "does_not_exist.txt"
    result = runner.invoke(app, ["parse-links", str(missing)])
    assert result.exit_code == 1
    assert "File not found" in result.output


def test_cli_parse_links_no_valid_urls_exits_1(tmp_path: Path) -> None:
    empty = tmp_path / "empty.txt"
    empty.write_text("# only comments\n\n", encoding="utf-8")
    result = runner.invoke(app, ["parse-links", str(empty)])
    assert result.exit_code == 1
    assert "Found: 0 valid URLs" in result.output


def test_cli_parse_links_empty_file_exits_1(tmp_path: Path) -> None:
    empty = tmp_path / "zero_bytes.txt"
    empty.write_text("", encoding="utf-8")
    result = runner.invoke(app, ["parse-links", str(empty), "--json"])
    assert result.exit_code == 1
    data = json.loads(result.output)
    assert data["ok"] is False
    assert data["errors_count"] == 1
    assert "File is empty" in data["errors"][0]["error"]


def test_cli_parse_links_garbage_file_exits_1(tmp_path: Path) -> None:
    garbage = tmp_path / "garbage.txt"
    garbage.write_text("esto no es una URL\nni esto\n", encoding="utf-8")
    result = runner.invoke(app, ["parse-links", str(garbage), "--json"])
    assert result.exit_code == 1
    data = json.loads(result.output)
    assert data["ok"] is False
    assert data["total_found"] == 0
    assert data["errors_count"] == 2
    assert "Invalid scheme" in data["errors"][0]["error"]


def test_cli_parse_links_multiple_positional_sources() -> None:
    result = runner.invoke(
        app,
        ["parse-links", "https://example.com/one", "https://example.com/two", "--json"],
    )
    assert result.exit_code == 0
    data = json.loads(result.output)
    assert data["ok"] is True
    assert data["total_found"] == 2
    assert len(data["links"]) == 2
    assert data["links"][0]["url"] == "https://example.com/one"
    assert data["links"][1]["url"] == "https://example.com/two"
    assert data["sources"] == ["https://example.com/one", "https://example.com/two"]


def test_cli_parse_links_validate_uses_head(tmp_path: Path) -> None:
    sample = tmp_path / "urls.txt"
    sample.write_text("https://example.com/one\nhttps://example.com/missing\n", encoding="utf-8")
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/robots.txt").respond(404)
        rmock.head("/one").respond(200)
        rmock.head("/missing").respond(404)
        result = runner.invoke(app, ["parse-links", str(sample), "--json", "--validate"])
    assert result.exit_code == 0
    data = json.loads(result.output)
    by_url = {link["url"]: link for link in data["links"]}
    assert by_url["https://example.com/one"]["validation"] == {"status": 200, "ok": True}
    assert by_url["https://example.com/missing"]["validation"] == {"status": 404, "ok": False}


def test_cli_parse_links_validate_head_fallback_to_get(tmp_path: Path) -> None:
    sample = tmp_path / "urls.txt"
    sample.write_text("https://example.com/no-head\n", encoding="utf-8")
    with respx.mock(base_url="https://example.com") as rmock:
        rmock.get("/robots.txt").respond(404)
        rmock.head("/no-head").respond(405)
        rmock.get("/no-head").respond(200, text="ok")
        result = runner.invoke(app, ["parse-links", str(sample), "--json", "--validate"])
    assert result.exit_code == 0
    data = json.loads(result.output)
    assert data["links"][0]["validation"] == {"status": 200, "ok": True}
