"""Generate the 4 golden HTML/MD pairs for the link rewriter (Phase 12).

The snapshots model a 1-page corpus with a self-referential link
map. The rewriter preserves external links, leaves anchor-only and
non-HTTP links alone, and reports no rewrites (because there's no
target in the map to resolve to). The expected output equals the
input for the rewrite cases.
"""

from __future__ import annotations

import sys
from datetime import UTC, datetime
from pathlib import Path

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.links import build_link_map, rewrite_markdown

GOLDEN_DIR = Path(__file__).resolve().parents[2] / "golden" / "links"


CASES: list[tuple[str, str, str]] = [
    # (name, html, input_md)
    (
        "rewrite_internal",
        # Internal link to a page that's NOT in the map — broken, but
        # the rewriter leaves the URL literal and records the failure.
        "<h1>Intro</h1><p>See <a href='https://golden.local/docs/usage/'>usage</a>.</p>",
        "See [usage](https://golden.local/docs/usage/).\n",
    ),
    (
        "rewrite_with_anchor",
        # Internal link with a fragment that points at an anchor
        # present on the target page (but the target isn't in the map,
        # so the URL is preserved).
        "<h1 id='install'>Install</h1><p>Body</p>",
        "See [install](https://golden.local/docs/install/#install).\n",
    ),
    (
        "rewrite_with_image",
        # Image with an absolute URL. ``image_mode='absolute'`` (the
        # default) leaves the URL literal.
        "<h1>X</h1><p>Logo <img src='https://golden.local/logo.png' alt='logo'></p>",
        "Logo ![logo](https://golden.local/logo.png)\n",
    ),
    (
        "rewrite_external",
        # External link preserved as-is.
        "<h1>X</h1>",
        "See [google](https://google.com).\n",
    ),
]


def main() -> int:
    GOLDEN_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime(2026, 10, 11, tzinfo=UTC)
    for name, html, md in CASES:
        (GOLDEN_DIR / f"{name}.html").write_text(html, encoding="utf-8")
        (GOLDEN_DIR / f"{name}.md").write_text(md, encoding="utf-8")
        # Self-referential link map.
        fake = Page(
            id=new_id(),
            tech="golden",
            version="1.0",
            source_url="https://golden.local/page/",  # type: ignore[arg-type]
            status=PageStatus.SCRAPED,
            markdown_path=str(GOLDEN_DIR / "_page.md"),
            scraped_at=now,
            created_at=now,
            updated_at=now,
        )
        link_map = build_link_map([fake], base_url="https://golden.local")
        result = rewrite_markdown(
            md,
            source_url="https://golden.local/page/",
            base_url="https://golden.local",
            link_map=link_map,
            from_md=GOLDEN_DIR / "_page.md",
        )
        (GOLDEN_DIR / f"{name}.expected.md").write_text(
            result.markdown.rstrip() + "\n", encoding="utf-8"
        )
    print(f"wrote {len(CASES)} golden pairs to {GOLDEN_DIR}", file=sys.stderr)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
