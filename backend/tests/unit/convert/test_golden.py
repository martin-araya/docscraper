"""Golden tests: convert each ``tests/golden/convert/<name>.html`` to
Markdown and compare against the corresponding ``.md`` snapshot.

If the ``.md`` file does not exist or the environment variable
``DOCSCRAPER_UPDATE_GOLDEN=1`` is set, the snapshot is regenerated and
the test is skipped.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from docscraper.convert import convert

GOLDEN_DIR = Path(__file__).resolve().parents[2] / "golden" / "convert"


def _iter_golden_names() -> list[str]:
    return sorted(p.stem for p in GOLDEN_DIR.rglob("*.html"))


@pytest.mark.parametrize("name", _iter_golden_names())
def test_golden(name: str) -> None:
    html_path = next(GOLDEN_DIR.rglob(f"{name}.html"))
    md_path = html_path.with_suffix(".md")
    html = html_path.read_text(encoding="utf-8")
    result = convert(html)
    actual = result.markdown.rstrip() + "\n"
    if os.environ.get("DOCSCRAPER_UPDATE_GOLDEN") == "1" or not md_path.exists():
        md_path.write_text(actual, encoding="utf-8")
        pytest.skip(f"{md_path.name} updated")
    expected = md_path.read_text(encoding="utf-8")
    assert actual == expected, (
        f"snapshot mismatch for {name}; rerun with DOCSCRAPER_UPDATE_GOLDEN=1"
    )
