"""Generate the 30+ golden HTML+MD pairs for the convert tests (Phase 10).

Run with ``uv run python -m tests.unit.convert.generate_golden`` or
``DOCSCRAPER_UPDATE_GOLDEN=1 uv run pytest tests/unit/convert/test_golden.py``
to materialise snapshots from this catalogue of cases.
"""

from __future__ import annotations

import sys
from pathlib import Path

GOLDEN_DIR = Path(__file__).resolve().parents[2] / "golden" / "convert"


# Each entry: (name, html, expected_md)
# The MD is the canonical snapshot the converter should produce. We let the
# converter regenerate the snapshot when DOCSCRAPER_UPDATE_GOLDEN=1, then
# commit the result. This file is the single source of truth for *what*
# each golden file covers, while the .md files are the resulting snapshots.
CASES: list[tuple[str, str]] = [
    (
        "headings",
        "<h1>Title</h1><h2>Sub</h2><h3>Sub sub</h3>",
    ),
    (
        "paragraphs",
        "<p>First paragraph.</p><p>Second paragraph with <strong>bold</strong>.</p>",
    ),
    (
        "inline_emphasis",
        "<p>Mix of <strong>bold</strong>, <em>italic</em>, <code>code</code> and <kbd>Ctrl</kbd>.</p>",
    ),
    (
        "inline_links",
        '<p>External <a href="https://example.com">link</a> and <a href="/local">local</a>.</p>',
    ),
    (
        "lists_unordered",
        "<ul><li>one</li><li>two</li><li>three</li></ul>",
    ),
    (
        "lists_ordered",
        "<ol><li>first</li><li>second</li><li>third</li></ol>",
    ),
    (
        "lists_nested",
        "<ul><li>outer 1<ul><li>inner 1</li><li>inner 2</li></ul></li><li>outer 2</li></ul>",
    ),
    (
        "task_list",
        '<ul><li><input type="checkbox" checked> one</li><li><input type="checkbox"> two</li></ul>',
    ),
    (
        "code_with_lang",
        '<pre><code class="language-python">print("hi")</code></pre>',
    ),
    (
        "code_no_lang",
        "<pre><code>just text</code></pre>",
    ),
    (
        "code_data_lang",
        '<pre><code data-language="sql">SELECT 1;</code></pre>',
    ),
    (
        "code_rustdoc",
        '<pre><code class="highlight-source-rust">fn main() {}</code></pre>',
    ),
    (
        "code_no_line_numbers",
        '<pre><code class="language-python">'
        '<span class="line-number">1</span> '
        '<span class="line-number">2</span> '
        "print(1)"
        "</code></pre>",
    ),
    (
        "code_no_copy_buttons",
        '<pre><code class="language-bash">'
        '<button class="copy-btn">copy</button>echo hi</code></pre>',
    ),
    (
        "tabs_two_variants",
        (
            '<div role="tablist">'
            '<button role="tab">pip</button>'
            '<button role="tab">npm</button>'
            '<div role="tabpanel"><pre><code class="language-bash">pip install foo</code></pre></div>'
            '<div role="tabpanel"><pre><code class="language-bash">npm install foo</code></pre></div>'
            "</div>"
        ),
    ),
    (
        "admonition_note",
        '<div class="admonition note"><p>remember this</p></div>',
    ),
    (
        "admonition_warning",
        '<div class="callout warning"><p>be careful</p></div>',
    ),
    (
        "admonition_tip",
        '<aside class="admonition tip"><strong>Tip:</strong> try this.</aside>',
    ),
    (
        "admonition_callout_fallback",
        '<div class="callout"><p>unknown kind</p></div>',
    ),
    (
        "table_simple",
        "<table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>",
    ),
    (
        "table_colspan",
        '<table><tr><th>A</th><th colspan="2">B</th></tr><tr><td>1</td><td>2</td><td>3</td></tr></table>',
    ),
    (
        "table_rowspan",
        (
            "<table><tr><th>A</th><th>B</th></tr>"
            '<tr><td rowspan="2">1</td><td>2</td></tr>'
            "<tr><td>3</td></tr></table>"
        ),
    ),
    (
        "table_with_links",
        '<table><tr><th>Doc</th></tr><tr><td><a href="/x">x</a></td></tr></table>',
    ),
    (
        "details_block",
        "<details><summary>more</summary><p>body</p></details>",
    ),
    (
        "image_basic",
        '<p><img src="https://example.com/i.png" alt="alt"></p>',
    ),
    (
        "image_data_url",
        '<p><img src="data:image/png;base64,AAAA" alt="alt"></p>',
    ),
    (
        "image_with_title",
        '<img src="/i.png" alt="alt" title="caption">',
    ),
    (
        "footnote_single",
        (
            '<p>Ref<sup id="fnref-1"><a href="#fn-1">1</a></sup></p>'
            '<ol><li id="fn-1">First footnote text.</li></ol>'
        ),
    ),
    (
        "anchor_duplicate",
        '<h2 id="x">First</h2><h2 id="x">Second</h2>',
    ),
    (
        "anchor_link_to_first",
        '<h2 id="x">A</h2><h2 id="x">B</h2><a href="#x">link</a>',
    ),
    (
        "horizontal_rule",
        "<p>before</p><hr><p>after</p>",
    ),
    (
        "blockquote",
        "<blockquote><p>hi</p></blockquote>",
    ),
    (
        "complex_page",
        (
            '<h1 id="intro">Intro</h1>'
            "<p>This is the <strong>intro</strong>.</p>"
            '<h2 id="install">Install</h2>'
            '<pre><code class="language-bash">pip install foo</code></pre>'
            '<div class="admonition note"><p>Requires Python 3.12+.</p></div>'
            '<h2 id="usage">Usage</h2>'
            "<ul><li>Step 1</li><li>Step 2</li></ul>"
        ),
    ),
]


def main() -> int:
    from docscraper.convert import convert

    GOLDEN_DIR.mkdir(parents=True, exist_ok=True)
    written = 0
    for name, html in CASES:
        html_path = GOLDEN_DIR / f"{name}.html"
        md_path = GOLDEN_DIR / f"{name}.md"
        html_path.write_text(html, encoding="utf-8")
        result = convert(html)
        md_path.write_text(result.markdown.rstrip() + "\n", encoding="utf-8")
        written += 1
    print(f"wrote {written} golden files to {GOLDEN_DIR}", file=sys.stderr)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
