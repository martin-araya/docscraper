"""Verify that docs/cli.md is generated and complete."""

from __future__ import annotations

import sys
from pathlib import Path

from docscraper.cli import app

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tests" / "scripts"))
from render_cli_md import build_markdown


def test_cli_doc_is_up_to_date() -> None:
    docs_path = Path(__file__).resolve().parents[2] / "docs" / "cli.md"
    assert build_markdown() == docs_path.read_text(encoding="utf-8")


def test_cli_doc_covers_every_command() -> None:
    content = build_markdown()
    for info in app.registered_commands:
        name = info.name or (info.callback.__name__ if info.callback else "")
        assert name, "command registered without a name"
        assert f"### `docscraper {name}`" in content
