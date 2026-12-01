//! Tree walker for HTML5ever's rcdom.
//!
//! Consumes a `markup5ever_rcdom::Handle` (the parsed DOM root) and
//! drives the state machine in [`crate::state`]. The walker visits
//! each node in document order and dispatches to the appropriate
//! emitter in [`crate::emitters`].

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::ctx::ConvertContext;
use crate::emitters;
use crate::language::is_noise_class;
use crate::state::{BlockFrame, ConvertState};

/// Walk the DOM rooted at ``root`` and emit Markdown into ``state``.
pub fn walk(root: &Handle, state: &mut ConvertState, _ctx: &ConvertContext) {
    walk_node(root, state);
}

pub fn walk_node(handle: &Handle, state: &mut ConvertState) {
    let node = handle;
    match &node.data {
        NodeData::Document => {
            for child in node.children.borrow().iter() {
                walk_node(child, state);
            }
        }
        NodeData::Doctype { .. } => {}
        NodeData::Comment { .. } => {}
        NodeData::Text { contents } => {
            let s = contents.borrow();
            emit_text(&s, state);
        }
        NodeData::Element { name, attrs, .. } => {
            let tag = name.local.to_string();
            // Drop noise elements (line-number spans, copy buttons).
            // Mirrors the Python ``_strip_noise`` pipeline.
            if tag == "button" || is_noise_class(&attr_class(attrs)) {
                return;
            }
            let child_handles: Vec<Handle> = node.children.borrow().clone();
            emit_element(&tag, attrs, &child_handles, state);
        }
        NodeData::ProcessingInstruction { .. } => {}
    }
}

pub fn attr_value(attrs: &RefCell<Vec<Attribute>>, name: &str) -> Option<String> {
    attrs
        .borrow()
        .iter()
        .find(|a| a.name.local.as_ref() == name)
        .map(|a| a.value.to_string())
}

pub fn attr_class(attrs: &RefCell<Vec<Attribute>>) -> String {
    attr_value(attrs, "class").unwrap_or_default()
}

fn emit_text(text: &str, state: &mut ConvertState) {
    if state.in_pre {
        for line in text.split('\n') {
            state.pre_buffer.push(line.to_string());
        }
        return;
    }
    let s = text;
    let mut buf = String::with_capacity(s.len());
    for ch in s.chars() {
        match ch {
            '\n' => {
                if !buf.trim_end().is_empty() {
                    buf.push(' ');
                }
            }
            c => buf.push(c),
        }
    }
    if !buf.is_empty() {
        if !state.inline_buf.is_empty()
            && !buf.starts_with(char::is_whitespace)
            && !state
                .inline_buf
                .last()
                .map(|s| s.is_empty())
                .unwrap_or(false)
        {
            state.inline_buf.push(String::new());
        }
        state.inline_buf.push(buf);
    }
}

fn emit_element(
    tag: &str,
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    let tag_lower = tag.to_ascii_lowercase();
    match tag_lower.as_str() {
        "html" | "body" | "main" | "article" | "section" | "span" | "noscript" => {
            for child in children {
                walk_node(child, state);
            }
        }
        "head" | "title" | "meta" | "link" => {
            // Stripped wholesale (matches the Python ``_STRIP_TAGS`` /
            // ``_SKIP_INLINE`` behaviour).
        }
        "div" => {
            // Admonition: class contains one of the admonition bases.
            if emitters::admonitions::is_admonition(attrs) {
                emitters::admonitions::emit_admonition(attrs, children, state);
                return;
            }
            // Tab container: role="tablist" or class contains
            // "tablist"/"tabs".
            let role = attr_value(attrs, "role");
            let class = attr_class(attrs);
            let is_tabs = role.as_deref() == Some("tablist")
                || class
                    .split_whitespace()
                    .any(|t| t == "tablist" || t == "tabs");
            if is_tabs {
                emitters::tabs::emit_tablist(attrs, children, state);
            } else {
                for child in children {
                    walk_node(child, state);
                }
            }
        }
        "aside" => {
            if emitters::admonitions::is_admonition(attrs) {
                emitters::admonitions::emit_admonition(attrs, children, state);
            } else {
                for child in children {
                    walk_node(child, state);
                }
            }
        }
        "section" | "article" => {
            if emitters::admonitions::is_admonition(attrs) {
                emitters::admonitions::emit_admonition(attrs, children, state);
            } else {
                for child in children {
                    walk_node(child, state);
                }
            }
        }
        "script" | "style" => {}
        "h1" | "h2" | "h3" | "h4" | "h5" | "h6" => {
            emitters::headings::emit_heading(tag_lower.as_str(), attrs, children, state);
        }
        "p" => {
            // Mirrors the Python ``handle_paragraph`` behaviour:
            // blank before the paragraph, no blank after (so consecutive
            // paragraphs flow together, like text). We force
            // ``pending_blank = true`` so the next ``<p>`` (or any
            // block that calls ``ensure_blank``) doesn't add a blank
            // between us and the following text.
            state.flush_inline();
            state.ensure_blank();
            state.pending_blank = true;
            for child in children {
                walk_node(child, state);
            }
            state.flush_inline();
        }
        "br" => {
            if state.in_pre {
                state.pre_buffer.push(String::new());
            } else {
                state.flush_inline();
                state.emit_line("");
            }
        }
        "hr" => {
            state.flush_inline();
            state.ensure_blank();
            state.emit_line("---");
            state.ensure_blank();
        }
        "a" => {
            emitters::links::emit_anchor(attrs, children, state);
        }
        "img" => {
            emitters::images::emit_image(attrs, state);
        }
        "em" | "i" => {
            state.inline_buf.push("*".to_string());
            for child in children {
                walk_node(child, state);
            }
            state.inline_buf.push("*".to_string());
        }
        "strong" | "b" => {
            state.inline_buf.push("**".to_string());
            for child in children {
                walk_node(child, state);
            }
            state.inline_buf.push("**".to_string());
        }
        "code" => {
            emitters::code::emit_code(attrs, children, state);
        }
        "pre" => {
            emitters::code::emit_pre(attrs, children, state);
        }
        "ul" | "ol" => {
            emitters::lists::emit_list_open(tag_lower.as_str(), attrs, state);
            for child in children {
                walk_node(child, state);
            }
            emitters::lists::emit_list_close(state);
        }
        "li" => {
            emitters::lists::emit_li(attrs, children, state);
        }
        "table" => {
            emitters::tables::emit_table_open(state);
            for child in children {
                walk_node(child, state);
            }
            emitters::tables::emit_table_close(state);
        }
        "thead" | "tbody" | "tfoot" | "tr" | "th" | "td" => {
            emitters::tables::emit_table_row(tag_lower.as_str(), attrs, children, state);
        }
        "blockquote" => {
            // Render the blockquote into a local buffer, then prefix
            // every emitted line with ``> `` (mirrors the Python
            // ``handle_blockquote`` behaviour). Empty lines become a
            // bare ``>`` so consecutive blank lines collapse to one.
            state.flush_inline();
            state.ensure_blank();
            let saved_lines = std::mem::take(&mut state.lines);
            let saved_inline = std::mem::take(&mut state.inline_buf);
            let saved_blank = state.pending_blank;
            state.pending_blank = false;
            state.stack.push(BlockFrame::new("blockquote", 0));
            for child in children {
                walk_node(child, state);
            }
            state.flush_inline();
            state.stack.pop();
            let buffer = std::mem::take(&mut state.lines);
            state.lines = saved_lines;
            state.inline_buf = saved_inline;
            state.pending_blank = saved_blank;
            // Collapse consecutive blanks in the buffer so we don't
            // emit duplicate ``>`` lines.
            let mut prev_blank = false;
            for line in buffer {
                let is_blank = line.trim().is_empty();
                if is_blank && prev_blank {
                    continue;
                }
                prev_blank = is_blank;
                if is_blank {
                    state.emit_line(">");
                } else {
                    state.emit_line(&format!("> {line}"));
                }
            }
            state.ensure_blank();
        }
        "details" => {
            emitters::details::emit_details_open(state);
            let (summary, body) =
                emitters::details::split_details(attrs, children, state);
            if !summary.is_empty() {
                state.emit_line(&format!("> **{summary}**"));
                state.ensure_blank();
            }
            for child in &body {
                walk_node(child, state);
            }
            emitters::details::emit_details_close(state);
        }
        "summary" => {
            state.flush_inline();
            state.inline_buf.push("<details><summary>".to_string());
            for child in children {
                walk_node(child, state);
            }
            state.inline_buf.push("</summary>".to_string());
            state.flush_inline();
        }
        "dl" | "dt" | "dd" => {
            for child in children {
                walk_node(child, state);
            }
        }
        "sup" => {
            // Footnote reference: <sup id="fnref-N">…</sup> -> [^N]
            if let Some(id) = attr_value(attrs, "id") {
                if let Some(label) = id.strip_prefix("fnref-") {
                    state.inline_buf.push(format!("[^{label}]"));
                    return;
                }
            }
            state.inline_buf.push("^".to_string());
            for child in children {
                walk_node(child, state);
            }
        }
        "sub" => {
            state.inline_buf.push("~".to_string());
            for child in children {
                walk_node(child, state);
            }
        }
        "kbd" => {
            state.inline_buf.push("`".to_string());
            for child in children {
                walk_node(child, state);
            }
            state.inline_buf.push("`".to_string());
        }
        "mark" => {
            state.inline_buf.push("==".to_string());
            for child in children {
                walk_node(child, state);
            }
            state.inline_buf.push("==".to_string());
        }
        _ => {
            for child in children {
                walk_node(child, state);
            }
        }
    }
}
