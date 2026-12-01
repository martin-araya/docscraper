"""Integration tests for 'docscraper run-links' CLI command (Fase 63)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from bench.server import local_http_server
from typer.testing import CliRunner

from docscraper.cli import app
from docscraper.frontmatter.parse import parse_frontmatter


@pytest.fixture
def synthetic_docs_server(tmp_path: Path):
    """Spins up a local HTTP server serving 5 distinct synthetic doc pages."""
    site_dir = tmp_path / "web_root"
    site_dir.mkdir(parents=True, exist_ok=True)

    (site_dir / "page1.html").write_text(
        """<!DOCTYPE html>
        <html>
        <head><title>First Guide</title></head>
        <body>
            <nav><a href="/">Home</a></nav>
            <main>
                <h1>First Guide Header</h1>
                <p>Detailed documentation about system installation and setup procedures.</p>
            </main>
            <footer>Footer note</footer>
        </body>
        </html>
        """,
        encoding="utf-8",
    )

    (site_dir / "page2.html").write_text(
        """<!DOCTYPE html>
        <html>
        <head><title>Second Article</title></head>
        <body>
            <header>Banner</header>
            <article>
                <h2>Second Article Section</h2>
                <p>In-depth explanation of core configuration options and environment vars.</p>
            </article>
        </body>
        </html>
        """,
        encoding="utf-8",
    )

    (site_dir / "page3.html").write_text(
        """<!DOCTYPE html>
        <html>
        <body>
            <div role="main">
                <h3>Third Role Main Title</h3>
                <p>Architecture overview and background task execution model specifications.</p>
            </div>
        </body>
        </html>
        """,
        encoding="utf-8",
    )

    (site_dir / "page4.html").write_text(
        """<!DOCTYPE html>
        <html>
        <body>
            <div class="sidebar">Nav</div>
            <div class="content-body">
                <h4>Fourth Density Section</h4>
                <p>"""
        + ("High text density content block discussing database locking and WAL mode. " * 5)
        + """</p>
            </div>
        </body>
        </html>
        """,
        encoding="utf-8",
    )

    (site_dir / "page5.html").write_text(
        """<!DOCTYPE html>
        <html>
        <body>
            <p>"""
        + ("Unstructured text block processed by trafilatura fallback engine gracefully. " * 8)
        + """</p>
        </body>
        </html>
        """,
        encoding="utf-8",
    )

    with local_http_server(site_dir) as srv:
        yield srv


def test_cli_run_links_txt_file(synthetic_docs_server, tmp_path: Path) -> None:
    base_url = synthetic_docs_server.base_url
    urls = [
        f"{base_url}/page1.html",
        f"{base_url}/page2.html",
        f"{base_url}/page3.html",
        f"{base_url}/page4.html",
        f"{base_url}/page5.html",
    ]

    txt_file = tmp_path / "links.txt"
    txt_file.write_text("\n".join(urls) + "\n", encoding="utf-8")

    out_dir = tmp_path / "out_adhoc"
    db_file = tmp_path / "adhoc.sqlite"
    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "run-links",
            str(txt_file),
            "--output-dir",
            str(out_dir),
            "--db-path",
            str(db_file),
            "--tech",
            "adhoc",
            "--concurrency",
            "2",
            "--wait",
            "--json",
        ],
    )
    assert result.exit_code == 0, f"CLI failed: {result.stdout}"
    data = json.loads(result.stdout)
    assert data["ok"] is True
    assert data["total_links"] == 5
    assert data["converted_count"] == 5

    # Check generated files
    md_files = list(out_dir.rglob("*.md"))
    assert len(md_files) == 5

    # Verify frontmatter on generated files
    for md_path in md_files:
        content = md_path.read_text(encoding="utf-8")
        fm_dict, _body = parse_frontmatter(content)
        assert fm_dict.get("source_url") is not None
        assert str(fm_dict["source_url"]).startswith(base_url)
        assert fm_dict.get("tech") == "adhoc"
        assert fm_dict.get("scraped_at") is not None
        # Enriched frontmatter extra fields
        assert fm_dict.get("source_type") == "file"
        assert "extracted_at" in fm_dict


def test_cli_run_links_md_file(synthetic_docs_server, tmp_path: Path) -> None:
    base_url = synthetic_docs_server.base_url
    md_file = tmp_path / "links.md"
    md_file.write_text(
        f"""# Test Document
- [Link 1]({base_url}/page1.html)
- [Link 2]({base_url}/page2.html)
- <{base_url}/page3.html>
""",
        encoding="utf-8",
    )

    out_dir = tmp_path / "out_md"
    db_file = tmp_path / "adhoc_md.sqlite"
    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "run-links",
            str(md_file),
            "--output-dir",
            str(out_dir),
            "--db-path",
            str(db_file),
            "--concurrency",
            "2",
            "--wait",
            "--json",
        ],
    )
    assert result.exit_code == 0, f"CLI failed: {result.stdout}"
    data = json.loads(result.stdout)
    assert data["ok"] is True
    assert data["total_links"] == 3
    assert data["converted_count"] == 3

    md_files = list(out_dir.rglob("*.md"))
    assert len(md_files) == 3


def test_cli_run_links_stdin(synthetic_docs_server, tmp_path: Path) -> None:
    base_url = synthetic_docs_server.base_url
    stdin_input = f"{base_url}/page1.html\n{base_url}/page2.html\n"

    out_dir = tmp_path / "out_stdin"
    db_file = tmp_path / "adhoc_stdin.sqlite"
    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "run-links",
            "-",
            "--output-dir",
            str(out_dir),
            "--db-path",
            str(db_file),
            "--concurrency",
            "2",
            "--wait",
            "--json",
        ],
        input=stdin_input,
    )
    assert result.exit_code == 0, f"CLI failed: {result.stdout}"
    data = json.loads(result.stdout)
    assert data["ok"] is True
    assert data["converted_count"] == 2


def test_cli_run_links_multiple_positional_urls(synthetic_docs_server, tmp_path: Path) -> None:
    base_url = synthetic_docs_server.base_url
    out_dir = tmp_path / "out_multi"
    db_file = tmp_path / "multi.sqlite"
    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "run-links",
            f"{base_url}/page1.html",
            f"{base_url}/page2.html",
            "--output-dir",
            str(out_dir),
            "--db-path",
            str(db_file),
            "--wait",
            "--json",
        ],
    )
    assert result.exit_code == 0, f"CLI failed: {result.stdout}"
    data = json.loads(result.stdout)
    assert data["total_links"] == 2
    assert data["converted_count"] == 2
    assert len(list(out_dir.rglob("*.md"))) == 2


def test_cli_run_links_dedupes_identical_pages(synthetic_docs_server, tmp_path: Path) -> None:
    base_url = synthetic_docs_server.base_url
    root = synthetic_docs_server.root
    (root / "page1-copy.html").write_bytes((root / "page1.html").read_bytes())

    out_dir = tmp_path / "out_dedupe"
    db_file = tmp_path / "dedupe.sqlite"
    runner = CliRunner()
    result = runner.invoke(
        app,
        [
            "run-links",
            f"{base_url}/page1.html",
            f"{base_url}/page1-copy.html",
            "--output-dir",
            str(out_dir),
            "--db-path",
            str(db_file),
            "--wait",
            "--json",
        ],
    )
    assert result.exit_code == 0, f"CLI failed: {result.stdout}"
    data = json.loads(result.stdout)
    assert data["converted_count"] == 1
    assert data["duplicate_count"] == 1
    assert len(data["duplicate_urls"]) == 1
    assert len(list(out_dir.rglob("*.md"))) == 1
    assert data["diagnostics"]["duplicates"] == 1

    keep_dir = tmp_path / "out_dedupe_disabled"
    keep = runner.invoke(
        app,
        [
            "run-links",
            f"{base_url}/page1.html",
            f"{base_url}/page1-copy.html",
            "--output-dir",
            str(keep_dir),
            "--db-path",
            str(tmp_path / "dedupe-off.sqlite"),
            "--no-dedupe",
            "--wait",
            "--json",
        ],
    )
    assert keep.exit_code == 0, keep.stdout
    keep_data = json.loads(keep.stdout)
    assert keep_data["duplicate_count"] == 0
    assert len(list(keep_dir.rglob("*.md"))) == 2
