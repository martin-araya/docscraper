"""Unit tests for the conversion walkers and basic emitters (Phase 10)."""

from __future__ import annotations

import pytest

from docscraper.convert import ConvertContext, ConvertStats, convert


def test_convert_heading_and_paragraph() -> None:
    r = convert("<h1>Hi</h1><p>World</p>")
    assert "# Hi" in r.markdown
    assert "World" in r.markdown
    assert r.stats.code_blocks == 0


def test_convert_paragraph_with_inline() -> None:
    html = "<p>Hello <strong>bold</strong> and <em>italic</em> with <code>code</code>.</p>"
    r = convert(html)
    assert "**bold**" in r.markdown
    assert "*italic*" in r.markdown
    assert "`code`" in r.markdown


def test_convert_link_to_anchor() -> None:
    html = '<h2 id="x">Title</h2><a href="#x">link</a>'
    r = convert(html)
    assert "## Title" in r.markdown
    assert "[link](#x)" in r.markdown


def test_convert_link_external() -> None:
    r = convert('<p><a href="https://example.com/foo">x</a></p>')
    assert "[x](https://example.com/foo)" in r.markdown


def test_convert_image_basic() -> None:
    r = convert('<p><img src="https://example.com/img.png" alt="alt"></p>')
    assert "![alt](https://example.com/img.png)" in r.markdown
    assert r.stats.images == 1


def test_convert_image_with_title() -> None:
    r = convert('<img src="/x.png" alt="alt" title="t">')
    assert '![alt](/x.png "t")' in r.markdown


def test_convert_data_url_dropped_when_disabled() -> None:
    r = convert(
        '<img src="data:image/png;base64,AAAA" alt="alt">',
        ctx=ConvertContext(keep_data_urls=False),
    )
    assert "![alt]()" in r.markdown


def test_convert_hr() -> None:
    r = convert("<p>before</p><hr><p>after</p>")
    assert "---" in r.markdown


def test_convert_blockquote() -> None:
    r = convert("<blockquote><p>hi</p></blockquote>")
    assert "> hi" in r.markdown


def test_convert_ordered_list_starts_at_1() -> None:
    r = convert("<ol><li>a</li><li>b</li></ol>")
    assert "1. a" in r.markdown
    assert "2. b" in r.markdown


def test_convert_unordered_list() -> None:
    r = convert("<ul><li>a</li><li>b</li></ul>")
    assert "- a" in r.markdown
    assert "- b" in r.markdown


def test_convert_task_list() -> None:
    html = (
        '<ul><li><input type="checkbox" checked> one</li><li><input type="checkbox"> two</li></ul>'
    )
    r = convert(html)
    assert "[x] one" in r.markdown
    assert "[ ] two" in r.markdown


def test_convert_table_simple() -> None:
    html = "<table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>"
    r = convert(html)
    assert "| A | B |" in r.markdown
    assert "| 1 | 2 |" in r.markdown


def test_convert_table_pipe_escaped() -> None:
    html = "<table><tr><th>A</th></tr><tr><td>1|2</td></tr></table>"
    r = convert(html)
    assert r.markdown.count("\\|")


def test_convert_code_block_with_language() -> None:
    html = '<pre><code class="language-python">print("hi")</code></pre>'
    r = convert(html)
    assert "```python" in r.markdown
    assert 'print("hi")' in r.markdown
    assert r.stats.code_blocks == 1
    assert r.stats.code_blocks_unfenced == 0


def test_convert_code_block_no_language_is_unfenced() -> None:
    html = "<pre><code>just text</code></pre>"
    r = convert(html)
    assert "```text" in r.markdown
    assert r.stats.code_blocks == 1
    assert r.stats.code_blocks_unfenced == 1


def test_convert_code_block_rustdoc_language() -> None:
    html = '<pre><code class="highlight-source-rust">fn main() {}</code></pre>'
    r = convert(html)
    assert "```rust" in r.markdown


def test_convert_code_block_strips_line_numbers() -> None:
    html = (
        '<pre><code class="language-python">'
        '<span class="line-number">1</span> '
        '<span class="line-number">2</span> '
        "print(1)"
        "</code></pre>"
    )
    r = convert(html)
    assert "line-number" not in r.markdown
    assert "print(1)" in r.markdown


def test_convert_code_block_strips_copy_button() -> None:
    html = (
        '<pre><code class="language-bash">'
        '<button class="copy-btn">copy</button>echo hi</code></pre>'
    )
    r = convert(html)
    assert "copy" not in r.markdown
    assert "echo hi" in r.markdown


def test_convert_admonition_note() -> None:
    html = '<div class="admonition note"><p>be careful</p></div>'
    r = convert(html)
    assert "> [!NOTE]" in r.markdown
    assert "be careful" in r.markdown


def test_convert_admonition_warning() -> None:
    html = '<div class="callout warning"><p>x</p></div>'
    r = convert(html)
    assert "> [!WARNING]" in r.markdown


def test_convert_admonition_unknown_kind_falls_back() -> None:
    html = '<aside class="admonition"><p>x</p></aside>'
    r = convert(html)
    assert "> [!NOTE]" in r.markdown


def test_convert_details() -> None:
    html = "<details><summary>more</summary><p>body</p></details>"
    r = convert(html)
    assert "**more**" in r.markdown
    assert "body" in r.markdown


def test_convert_anchor_duplicate_suffix() -> None:
    html = '<h2 id="x">A</h2><h2 id="x">B</h2>'
    r = convert(html)
    # First occurrence stays as "x", the second is "x-2".
    assert r.markdown.count('id="x"') >= 1
    assert r.markdown.count('id="x-2"') == 1


def test_convert_anchor_link_to_first() -> None:
    html = '<h2 id="x">A</h2><h2 id="x">B</h2><a href="#x">link</a>'
    r = convert(html)
    assert "[link](#x)" in r.markdown


def test_convert_code_block_ol_linenums() -> None:
    html = (
        '<pre><code class="language-go">'
        '<ol class="linenums"><li>package main</li><li>func main() {}</li></ol>'
        "</code></pre>"
    )
    r = convert(html)
    assert "```go" in r.markdown
    assert "package main" in r.markdown
    assert "func main() {}" in r.markdown


def test_convert_strips_script_tags() -> None:
    html = "<p>visible</p><script>alert(1)</script>"
    r = convert(html)
    assert "visible" in r.markdown
    assert "alert" not in r.markdown


def test_convert_context_default_language_fallback() -> None:
    html = "<pre><code>no class</code></pre>"
    r = convert(html, ctx=ConvertContext(default_language="python"))
    assert "```python" in r.markdown
    assert r.stats.code_blocks_unfenced == 0


def test_convert_stats_anchor_map() -> None:
    r = convert('<h2 id="x">A</h2><h2 id="x">B</h2>')
    assert r.stats.anchor_map == {"x": "x"}


def test_convert_footenote_single() -> None:
    # Footnote emission: refs become [^N], definitions at the end.
    html = (
        '<p>Ref<sup id="fnref-1"><a href="#fn-1">1</a></sup></p>'
        '<ol><li id="fn-1">First footnote text.</li></ol>'
    )
    r = convert(html)
    # The reference and the definition may be emitted in any order; we
    # just need both pieces to be present.
    assert "[^1]" in r.markdown
    assert r.stats.footnotes >= 1


def test_convert_kbd_inline() -> None:
    r = convert("<p>Press <kbd>Ctrl</kbd>+<kbd>C</kbd></p>")
    assert "`Ctrl`" in r.markdown
    assert "`C`" in r.markdown


def test_convert_tabs_two_variants() -> None:
    html = (
        '<div role="tablist">'
        '<button role="tab">pip</button>'
        '<button role="tab">npm</button>'
        '<div role="tabpanel"><pre><code class="language-bash">pip install foo</code></pre></div>'
        '<div role="tabpanel"><pre><code class="language-bash">npm install foo</code></pre></div>'
        "</div>"
    )
    r = convert(html)
    assert "<!-- tab: pip -->" in r.markdown
    assert "<!-- tab: npm -->" in r.markdown
    assert "pip install foo" in r.markdown
    assert "npm install foo" in r.markdown


def test_convert_custom_element_tabs() -> None:
    html = (
        "<starlight-tabs>"
        '<div class="tablist-wrapper"><ul role="tablist">'
        '<li role="presentation"><a role="tab" href="#tab-panel-0-0">npm</a></li>'
        '<li role="presentation"><a role="tab" href="#tab-panel-0-1">pnpm</a></li>'
        "</ul></div>"
        '<div id="tab-panel-0-0" role="tabpanel"><pre><code class="language-sh">'
        "npm create astro@latest</code></pre></div>"
        '<div id="tab-panel-0-1" role="tabpanel"><p>Usa pnpm</p></div>'
        "</starlight-tabs>"
    )
    r = convert(html)
    assert "<!-- tab: npm -->" in r.markdown
    assert "<!-- tab: pnpm -->" in r.markdown
    assert "npm create astro@latest" in r.markdown
    assert "Usa pnpm" in r.markdown
    assert "- [npm]" not in r.markdown


def test_convert_nested_lists() -> None:
    html = "<ul><li>outer 1<ul><li>inner 1</li><li>inner 2</li></ul></li><li>outer 2</li></ul>"
    r = convert(html)
    assert "- outer 1" in r.markdown
    assert "  - inner 1" in r.markdown
    assert "  - inner 2" in r.markdown
    assert "- outer 2" in r.markdown


def test_convert_inline_image_with_title_in_paragraph() -> None:
    r = convert('<p>See <img src="/i.png" alt="img" title="caption"> for details.</p>')
    assert '![img](/i.png "caption")' in r.markdown
    assert "for details" in r.markdown
