//! Anchor (`<a>`) emitter.

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::state::ConvertState;
use crate::walker::attr_value;

pub fn emit_anchor(
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    let href = attr_value(attrs, "href").unwrap_or_default();
    let title = attr_value(attrs, "title");
    let mut text = String::new();
    for child in children {
        collect_text(child, &mut text);
    }
    let text = text.trim();
    if href.is_empty() {
        state.inline_buf.push(text.to_string());
        return;
    }
    let title_part = title
        .as_deref()
        .map(|t| format!(" \"{}\"", t.replace('"', "\\\"")))
        .unwrap_or_default();
    state
        .inline_buf
        .push(format!("[{}]({}{})", text, href, title_part));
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
