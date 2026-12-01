//! `<details>` / `<summary>` emitter (collapsible block).
//!
//! Mirrors the Python ``handle_details`` behaviour: extract the
//! ``<summary>`` text, emit it as a ``> **…**`` blockquote-style
//! heading, then walk the body children.

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::state::{BlockFrame, ConvertState};
use crate::walker::{attr_class, walk_node};

pub fn emit_details_open(state: &mut ConvertState) {
    state.flush_inline();
    state.ensure_blank();
}

pub fn emit_details_close(state: &mut ConvertState) {
    state.flush_inline();
    state.stack.pop();
    state.ensure_blank();
}

/// Collect the summary text and body children from a ``<details>``
/// element. Returns ``(summary_text, body_handles)``.
pub fn split_details(
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) -> (String, Vec<Handle>) {
    let _ = (attrs, attr_class);
    let mut summary = String::new();
    let mut body: Vec<Handle> = Vec::new();
    for child in children {
        if let NodeData::Element { name, .. } = &child.data {
            if name.local.as_ref() == "summary" && summary.is_empty() {
                let mut buf = String::new();
                collect_text(child, &mut buf);
                summary = buf.trim().to_string();
                continue;
            }
        }
        body.push(child.clone());
    }
    state.stack.push(BlockFrame::new("details", 0));
    (summary, body)
}

fn collect_text(handle: &Handle, buf: &mut String) {
    match &handle.data {
        NodeData::Text { contents } => {
            buf.push_str(&contents.borrow());
        }
        _ => {
            for child in handle.children.borrow().iter() {
                collect_text(child, buf);
            }
        }
    }
}
