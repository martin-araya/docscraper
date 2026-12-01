"""Regression suite: re-run the converter over frozen HTML fixtures
(Fase 37). Catches regressions in the converter, the adapter
selectors, and the frontmatter writer.

The fixtures live in ``bench/fixtures/<tech>/<name>.html``. The
expected Markdown (if any) lives in
``bench/fixtures/<tech>/<name>.expected.md`` and is compared with
whitespace-normalized equality.

If the ``*.expected.md`` file is missing, the test is skipped (so
the suite starts green and grows as we add expectations).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from docscraper.convert import ConvertContext
from docscraper.convert import convert as md_convert

FIXTURES_ROOT = Path(__file__).resolve().parents[3] / "bench" / "fixtures"


def _discover_fixtures() -> list[Path]:
    return sorted(FIXTURES_ROOT.rglob("*.html"))


def _normalize(text: str) -> str:
    """Normalize whitespace for stable comparison."""
    # Collapse runs of whitespace, strip trailing spaces, drop
    # any timestamp / generated-by metadata that the converter
    # embeds in frontmatter.
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\s*[\r\n]\s*", "\n", text)
    return text.strip()


@pytest.mark.parametrize(
    "html_path",
    [str(p) for p in _discover_fixtures()],
    ids=[str(p.relative_to(FIXTURES_ROOT)) for p in _discover_fixtures()],
)
def test_frozen_html_converts(html_path: str) -> None:
    path = Path(html_path)
    expected_path = path.with_suffix(".expected.md")
    if not expected_path.exists():
        pytest.skip(f"no expectation file at {expected_path}")
    html = path.read_text(encoding="utf-8")
    result = md_convert(html, ctx=ConvertContext(source_url=None))
    actual = result.markdown.strip()
    expected = expected_path.read_text(encoding="utf-8").strip()
    if _normalize(actual) != _normalize(expected):
        debug_path = path.with_suffix(".actual.md")
        debug_path.write_text(actual, encoding="utf-8")
        pytest.fail(
            f"converter output for {path.relative_to(FIXTURES_ROOT)} "
            f"differs from expectation. Actual saved to {debug_path.name}."
        )
