//! Admonition emitter (`<div class="admonition …">`, `<aside>`, etc.).
//!
//! Mirrors the Python ``handle_admonition`` behaviour: detect the
//! admonition kind from the class list, emit a ``> [!KIND]`` line
//! followed by ``> ``-prefixed content.

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::Handle;

use crate::state::{BlockFrame, ConvertState};
use crate::walker::{attr_class, attr_value, walk_node};

const ADMONITION_BASES: &[&str] = &[
    "admonition",
    "callout",
    "alert",
    "callout-block",
    "callout-blockquote",
    "notice",
];

fn kind_from_class(cls: &str) -> Option<&'static str> {
    let lower = cls.to_ascii_lowercase();
    let mut tokens: Vec<&str> = lower.split_whitespace().collect();
    for base in ADMONITION_BASES {
        tokens.retain(|t| *t != *base);
    }
    for token in &tokens {
        match *token {
            "note" | "info" => return Some("NOTE"),
            "tip" | "hint" => return Some("TIP"),
            "warning" | "warn" | "caution" | "attention" => return Some("WARNING"),
            "important" => return Some("IMPORTANT"),
            "danger" | "error" => return Some("DANGER"),
            _ => {}
        }
    }
    None
}

pub fn emit_admonition(
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    let cls = attr_class(attrs);
    let kind = kind_from_class(&cls).unwrap_or("NOTE");

    state.flush_inline();
    state.ensure_blank();
    state.emit_line(&format!("> [!{}]", kind));
    state.emit_line(">");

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

    for line in buffer {
        if line.trim().is_empty() {
            state.emit_line(">");
        } else {
            state.emit_line(&format!("> {line}"));
        }
    }
    state.ensure_blank();
}

pub fn is_admonition(attrs: &RefCell<Vec<Attribute>>) -> bool {
    let cls = attr_class(attrs);
    if cls.is_empty() {
        // ``<aside role="note">`` style.
        return matches!(
            attr_value(attrs, "role").as_deref(),
            Some("note") | Some("alert") | Some("alertdialog")
        );
    }
    for token in cls.split_whitespace() {
        if ADMONITION_BASES.contains(&token) {
            return true;
        }
    }
    false
}
