//! Integration tests for the public convert API.
//!
//! These tests use the rlib interface (no Python linker required)
//! so they can run in plain `cargo test` without maturin.

use docscraper_html2md::convert::convert_html;

#[test]
fn empty_html_returns_empty() {
    let out = convert_html("", serde_json::Value::Null).unwrap();
    assert!(out.markdown.is_empty() || out.markdown == "\n");
}

#[test]
fn plain_text_paragraph() {
    let html = "<p>Hello world</p>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("Hello world"));
}

#[test]
fn heading_with_id() {
    let html = "<h1 id=\"intro\">Introduction</h1>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("# Introduction"));
    // Phase 47: emit an explicit HTML anchor instead of Pandoc's
    // ``{#id}`` syntax (matches the Python contract).
    assert!(out.markdown.contains("<a id=\"intro\"></a>"));
    assert_eq!(out.stats.anchors, 1);
}

#[test]
fn anchor_collision_suffix() {
    let html = "<h2 id=\"x\">A</h2><h2 id=\"x\">B</h2>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("<a id=\"x\"></a>"));
    assert!(out.markdown.contains("<a id=\"x-2\"></a>"));
    assert_eq!(out.stats.anchors, 2);
}

#[test]
fn flat_list_markers() {
    // Nested <ul> elements (the parent <ul>'s <li> wrapping a child <ul>)
    // exercise the depth counter; the smoke check just verifies that
    // both items appear with the standard list marker.
    let html = "<ul><li>one</li><li>two</li></ul>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("- one"), "got: {}", out.markdown);
    assert!(out.markdown.contains("- two"), "got: {}", out.markdown);
}

#[test]
fn ordered_list_counter() {
    let html = "<ol><li>first</li><li>second</li><li>third</li></ol>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("1. first"));
    assert!(out.markdown.contains("2. second"));
    assert!(out.markdown.contains("3. third"));
}

#[test]
fn code_block_with_language() {
    let html = r#"<pre><code class="language-rust">fn main() {}</code></pre>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("```rust"));
    assert!(out.markdown.contains("fn main() {}"));
    assert!(out.markdown.contains("```"));
    assert_eq!(out.stats.code_blocks, 1);
    assert_eq!(out.stats.code_blocks_unfenced, 0);
}

#[test]
fn code_block_no_language_is_unfenced() {
    let html = "<pre><code>plain text</code></pre>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("```text"));
    assert_eq!(out.stats.code_blocks, 1);
    assert_eq!(out.stats.code_blocks_unfenced, 1);
}

#[test]
fn table_basic() {
    let html = "<table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("| A | B |"));
    // Phase 47: GFM separator with no surrounding spaces (matches the
    // Python contract; most renderers accept either form).
    assert!(out.markdown.contains("|---|---|"));
    assert!(out.markdown.contains("| 1 | 2 |"));
    assert_eq!(out.stats.tables, 1);
}

#[test]
fn link_inline() {
    let html = r#"<a href="https://example.com" title="Ex">click</a>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("[click](https://example.com \"Ex\")"));
}

#[test]
fn image_with_alt() {
    let html = r#"<img src="/a.png" alt="alt text" />"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("![alt text](/a.png)"));
    assert_eq!(out.stats.images, 1);
}

#[test]
fn emphasis_and_strong() {
    let html = "<p>an <em>italic</em> and a <strong>bold</strong> word</p>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("*italic*"));
    assert!(out.markdown.contains("**bold**"));
}

#[test]
fn blockquote() {
    let html = "<blockquote><p>quoted</p></blockquote>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("quoted"));
}

#[test]
fn details_preserved() {
    // Fase 47: emit the summary as a ``> **…**`` blockquote-style
    // heading, then walk the body (matches the Python contract).
    let html = "<details><summary>click</summary>body</details>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("> **click**"), "got: {}", out.markdown);
    assert!(out.markdown.contains("body"));
}

#[test]
fn script_and_style_stripped() {
    let html = r#"<p>before</p><script>alert(1)</script><style>x{}</style><p>after</p>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("before"));
    assert!(out.markdown.contains("after"));
    assert!(!out.markdown.contains("alert"));
    assert!(!out.markdown.contains("x{}"));
}

// ---- Fase 47 parity tests ----

#[test]
fn paragraph_no_blank_between() {
    let html = "<p>First paragraph.</p><p>Second paragraph with <strong>bold</strong>.</p>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    // Consecutive paragraphs flow together (no blank line between).
    assert_eq!(
        out.markdown.trim(),
        "First paragraph.\nSecond paragraph with **bold**."
    );
}

#[test]
fn blockquote_prefixed_with_gt() {
    let html = "<blockquote><p>quoted</p></blockquote>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("> quoted"), "got: {}", out.markdown);
}

#[test]
fn admonition_emits_alert_syntax() {
    let html = r#"<div class="admonition note"><p>remember this</p></div>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("> [!NOTE]"), "got: {}", out.markdown);
    assert!(out.markdown.contains("> remember this"), "got: {}", out.markdown);
}

#[test]
fn admonition_warning_kind() {
    let html = r#"<div class="admonition warning"><p>be careful</p></div>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("> [!WARNING]"));
}

#[test]
fn task_list_checkbox() {
    let html = r#"<ul><li><input type="checkbox" checked> one</li><li><input type="checkbox"> two</li></ul>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("- [x] one"), "got: {}", out.markdown);
    assert!(out.markdown.contains("- [ ] two"), "got: {}", out.markdown);
}

#[test]
fn code_data_language_detected() {
    let html = r#"<pre><code data-language="sql">SELECT 1;</code></pre>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("```sql"), "got: {}", out.markdown);
}

#[test]
fn code_noise_strips_copy_button() {
    let html = r#"<pre><code class="language-bash"><button class="copy-btn">copy</button>echo hi</code></pre>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("echo hi"));
    assert!(!out.markdown.contains("copy"));
}

#[test]
fn code_noise_strips_line_numbers() {
    let html = r#"<pre><code class="language-python"><span class="line-number">1</span> <span class="line-number">2</span> print(1)</code></pre>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("print(1)"));
    // Line numbers (standalone "1" and "2" lines) are stripped.
    let body: Vec<&str> = out.markdown.lines().collect();
    assert!(!body.iter().any(|l| l.trim() == "1" || l.trim() == "2"));
}

#[test]
fn head_and_title_stripped() {
    let html = r#"<!DOCTYPE html><html><head><title>Should not appear</title></head><body><p>body</p></body></html>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("body"));
    assert!(!out.markdown.contains("Should not appear"));
}

#[test]
fn footnote_reference_and_definition() {
    let html = "<p>Ref<sup id=\"fnref-1\"><a href=\"#fn-1\">1</a></sup></p><ol><li id=\"fn-1\">First footnote text.</li></ol>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("Ref[^1]"), "got: {}", out.markdown);
    assert!(
        out.markdown.contains("[^1]: First footnote text."),
        "got: {}",
        out.markdown
    );
    assert_eq!(out.stats.footnotes, 1);
}

#[test]
fn tab_markers_emitted() {
    let html = r#"<div role="tablist"><button role="tab">pip</button><button role="tab">npm</button><div role="tabpanel"><pre><code class="language-bash">pip install foo</code></pre></div><div role="tabpanel"><pre><code class="language-bash">npm install foo</code></pre></div></div>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("<!-- tab: pip -->"), "got: {}", out.markdown);
    assert!(out.markdown.contains("<!-- tab: npm -->"), "got: {}", out.markdown);
    assert!(out.markdown.contains("pip install foo"));
    assert!(out.markdown.contains("npm install foo"));
}

#[test]
fn details_block_summary() {
    let html = r#"<details><summary>click</summary>body</details>"#;
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    assert!(out.markdown.contains("> **click**"), "got: {}", out.markdown);
    assert!(out.markdown.contains("body"));
}

#[test]
fn table_colspan_pads_cells() {
    let html = "<table><tr><th>A</th><th colspan=\"2\">B</th></tr><tr><td>1</td><td>2</td><td>3</td></tr></table>";
    let out = convert_html(html, serde_json::Value::Null).unwrap();
    // Both rows should have 3 columns.
    let lines: Vec<&str> = out.markdown.lines().collect();
    let header = lines.iter().find(|l| l.starts_with("| A |")).unwrap();
    let body = lines.iter().find(|l| l.starts_with("| 1 |")).unwrap();
    assert_eq!(header.matches('|').count(), body.matches('|').count());
}
