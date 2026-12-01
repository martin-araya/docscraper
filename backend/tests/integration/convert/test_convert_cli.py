"""End-to-end tests for ``docscraper convert`` (Phases 10/11)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import pytest
import yaml

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.store import Store


def _run_cli(args: list[str], cwd: Path) -> dict[str, object]:
    env = os.environ.copy()
    env["DOCSCRAPER_SKIP_LOG_CONFIG"] = "1"
    proc = subprocess.run(
        [sys.executable, "-m", "docscraper", *args],
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"CLI failed: {proc.stderr}\nSTDOUT: {proc.stdout}"
    return json.loads(proc.stdout.strip())


def test_docscraper_convert_end_to_end(tmp_path: Path) -> None:
    """Two pages with realistic URLs: the .md lands at the URL-derived
    path and contains the converted body. The on-disk HTML lives at
    the same URL-derived directory so the layout is internally consistent.
    """
    src = tmp_path / "out" / "static_site" / "1.0"
    (src / "docs" / "intro").mkdir(parents=True)
    (src / "docs" / "intro" / "index.html").write_text(
        "<h1>Intro</h1><p>Hello <strong>world</strong>.</p>",
        encoding="utf-8",
    )
    (src / "docs" / "usage").mkdir(parents=True)
    (src / "docs" / "usage" / "index.html").write_text(
        '<h1>Usage</h1><pre><code class="language-python">print(1)</code></pre>',
        encoding="utf-8",
    )

    payload = _run_cli(
        [
            "convert",
            "static_site",
            "--version",
            "1.0",
            "--source",
            str(src),
        ],
        cwd=tmp_path,
    )
    assert payload["ok"] is True
    assert payload["converted"] == 2
    assert payload["failed"] == 0

    # The synthetic URL ``https://static_site.local/docs/intro/index.html``
    # maps to ``docs/intro/index/index.md`` (.html stripped, leaf becomes
    # a directory containing the MD).
    intro_md = (src / "docs" / "intro" / "index" / "index.md").read_text(encoding="utf-8")
    usage_md = (src / "docs" / "usage" / "index" / "index.md").read_text(encoding="utf-8")
    assert "# Intro" in intro_md
    assert "**world**" in intro_md
    assert "```python" in usage_md
    assert "print(1)" in usage_md


def test_docscraper_convert_is_idempotent(tmp_path: Path) -> None:
    src = tmp_path / "out" / "static_site" / "1.0" / "docs"
    (src / "x").mkdir(parents=True)
    (src / "x" / "index.html").write_text("<h1>X</h1>", encoding="utf-8")

    first = _run_cli(
        ["convert", "static_site", "--version", "1.0", "--source", str(src.parent)],
        cwd=tmp_path,
    )
    assert first["converted"] == 1
    second = _run_cli(
        ["convert", "static_site", "--version", "1.0", "--source", str(src.parent)],
        cwd=tmp_path,
    )
    # Second run should not re-convert (md is newer than html).
    assert second["converted"] == 0
    assert second["skipped"] == 1


def test_docscraper_convert_with_limit(tmp_path: Path) -> None:
    src = tmp_path / "out" / "static_site" / "1.0"
    for i in range(5):
        (src / f"p{i}").mkdir(parents=True, exist_ok=True)
        (src / f"p{i}" / "index.html").write_text(f"<h1>P{i}</h1>", encoding="utf-8")
    payload = _run_cli(
        [
            "convert",
            "static_site",
            "--version",
            "1.0",
            "--source",
            str(src),
            "--limit",
            "2",
        ],
        cwd=tmp_path,
    )
    assert payload["converted"] == 2
    md_files = list(src.rglob("index.md"))
    assert len(md_files) == 2


def test_docscraper_convert_writes_frontmatter_when_db_row_exists(
    tmp_path: Path,
) -> None:
    """When the ``pages`` table has a row for the page, the CLI writes
    a YAML frontmatter block above the Markdown body. When the row
    is missing (ad-hoc disk-walk mode), the body is emitted alone.
    """
    # Lay out the HTML.
    src = tmp_path / "out" / "static_site" / "1.0" / "docs" / "intro"
    src.mkdir(parents=True)
    html_path = src / "index.html"
    html_path.write_text("<h1>Intro</h1><p>Hello.</p>", encoding="utf-8")

    # Seed a SQLite store with one scraped page pointing at the HTML
    # file and a deterministic source_url.
    db_path = tmp_path / ".data" / "docscraper.sqlite"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    store = Store.open(db_path)
    page = Page(
        id=new_id(),
        tech="static_site",
        version="1.0",
        source_url="https://static_site.local/docs/intro/",  # type: ignore[arg-type]
        title="Intro",
        status=PageStatus.SCRAPED,
        file_path=str(html_path),
        content_hash="h1",
        scraped_at=datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
        created_at=datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
        updated_at=datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
    )
    store.pages.upsert(page)
    store.close()

    payload = _run_cli(
        ["convert", "static_site", "--version", "1.0"],
        cwd=tmp_path,
    )
    assert payload["ok"] is True
    assert payload["converted"] == 1
    assert payload["frontmatter"] is True

    # The URL has no .html so the MD lands at
    # ``out/static_site/1.0/docs/intro/index.md``.
    md_path = tmp_path / "out" / "static_site" / "1.0" / "docs" / "intro" / "index.md"
    assert md_path.exists()
    text = md_path.read_text(encoding="utf-8")
    # The frontmatter must round-trip via PyYAML.
    assert text.startswith("---\n")
    end = text.find("\n---\n", 4)
    assert end > 0
    parsed = yaml.safe_load(text[4:end])
    assert parsed["title"] == "Intro"
    assert parsed["source_url"] == "https://static_site.local/docs/intro/"
    assert parsed["tech"] == "static_site"
    assert parsed["version"] == "1.0"
    assert parsed["content_hash"] == "h1"
    # The body follows after the closing ``---``.
    body = text[end + 5 :]
    assert "# Intro" in body


def test_docscraper_convert_without_db_writes_body_only(tmp_path: Path) -> None:
    """No DB row, no frontmatter: the CLI emits the Markdown body alone."""
    src = tmp_path / "out" / "static_site" / "1.0" / "docs" / "x"
    src.mkdir(parents=True)
    (src / "index.html").write_text("<h1>X</h1>", encoding="utf-8")
    payload = _run_cli(
        [
            "convert",
            "static_site",
            "--version",
            "1.0",
            "--source",
            str(tmp_path / "out" / "static_site" / "1.0"),
        ],
        cwd=tmp_path,
    )
    assert payload["converted"] == 1
    md = tmp_path / "out" / "static_site" / "1.0" / "docs" / "x" / "index" / "index.md"
    text = md.read_text(encoding="utf-8")
    # No frontmatter because no DB row exists.
    assert not text.startswith("---\n")
    assert "# X" in text


def test_docscraper_convert_no_frontmatter_flag(tmp_path: Path) -> None:
    src = tmp_path / "out" / "static_site" / "1.0" / "docs" / "x"
    src.mkdir(parents=True)
    (src / "index.html").write_text("<h1>X</h1>", encoding="utf-8")
    # Seed a DB row so the CLI normally would emit a frontmatter.
    db_path = tmp_path / ".data" / "docscraper.sqlite"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    store = Store.open(db_path)
    page = Page(
        id=new_id(),
        tech="static_site",
        version="1.0",
        source_url="https://static_site.local/docs/x/",  # type: ignore[arg-type]
        title="X",
        status=PageStatus.SCRAPED,
        file_path=str(src / "index.html"),
        content_hash="h1",
        scraped_at=datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
        created_at=datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
        updated_at=datetime(2026, 10, 11, 0, 0, 0, tzinfo=UTC),
    )
    store.pages.upsert(page)
    store.close()

    _run_cli(
        [
            "convert",
            "static_site",
            "--version",
            "1.0",
            "--no-frontmatter",
        ],
        cwd=tmp_path,
    )
    md = tmp_path / "out" / "static_site" / "1.0" / "docs" / "x" / "index.md"
    text = md.read_text(encoding="utf-8")
    assert not text.startswith("---\n")
