//! List (`<ul>`, `<ol>`, `<li>`) emitter.

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::state::{BlockFrame, ConvertState};
use crate::walker::{attr_value, walk_node};

pub fn emit_list_open(tag: &str, _attrs: &RefCell<Vec<Attribute>>, state: &mut ConvertState) {
    state.flush_inline();
    state.ensure_blank();
    let depth = state.current_depth();
    state
        .stack
        .push(BlockFrame::new(if tag == "ol" { "ol" } else { "ul" }, depth));
}

pub fn emit_list_close(state: &mut ConvertState) {
    state.flush_inline();
    state.stack.pop();
    state.ensure_blank();
}

pub fn emit_li(
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    // Footnote definition: <li id="fn-N">…</li> -> record and skip
    // normal list emission. The definition is emitted at the end of
    // the document from ``state.flush()``.
    if let Some(id) = attr_value(attrs, "id") {
        if let Some(label) = id.strip_prefix("fn-") {
            state.flush_inline();
            state.inline_buf.clear();
            for child in children {
                walk_node(child, state);
            }
            let body: String = state
                .inline_buf
                .iter()
                .map(|s| s.as_str())
                .collect::<Vec<_>>()
                .join("")
                .trim()
                .to_string();
            state.inline_buf.clear();
            state.footnote_defs.push((label.to_string(), body));
            return;
        }
    }

    let frame = state.stack.last_mut();
    let (marker, depth) = match frame {
        Some(f) if f.kind == "ol" => {
            f.counter += 1;
            let m = format!("{}. ", f.counter);
            (m, f.depth)
        }
        Some(f) if f.kind == "ul" => ("- ".to_string(), f.depth),
        _ => ("- ".to_string(), 0),
    };
    let indent = "    ".repeat(depth);
    let task = detect_task_checkbox(children);

    // Separate inline children (text, links, inline formatting) from
    // block children (nested <ul>/<ol>/<table>/<pre>/…). Mirrors the
    // Python ``handle_li`` mixed-content path.
    let mut inline_handles: Vec<Handle> = Vec::new();
    let mut block_handles: Vec<Handle> = Vec::new();
    for child in children {
        if is_block_child(child) {
            block_handles.push(child.clone());
        } else {
            inline_handles.push(child.clone());
        }
    }

    state.inline_buf.clear();
    for child in &inline_handles {
        walk_node(child, state);
    }
    let body: String = state
        .inline_buf
        .iter()
        .map(|s| s.as_str())
        .collect::<Vec<_>>()
        .join("")
        .trim()
        .to_string();
    state.inline_buf.clear();

    let prefix = match task {
        Some(true) => format!("{indent}- [x] "),
        Some(false) => format!("{indent}- [ ] "),
        None => format!("{indent}{marker}"),
    };
    state.emit_line(&format!("{prefix}{body}"));

    // Walk block children (nested lists, tables, etc.) so they emit
    // their own lines with the proper indent.
    state.flush_inline();
    for child in &block_handles {
        walk_node(child, state);
    }
}

fn is_block_child(child: &Handle) -> bool {
    if let NodeData::Element { name, .. } = &child.data {
        matches!(
            name.local.as_ref(),
            "ul" | "ol" | "table" | "pre" | "blockquote" | "details"
        )
    } else {
        false
    }
}

fn detect_task_checkbox(children: &[Handle]) -> Option<bool> {
    for child in children {
        if let NodeData::Element { name, attrs, .. } = &child.data {
            if name.local.as_ref() == "input"
                && attr_value(attrs, "type").as_deref() == Some("checkbox")
            {
                let checked = attr_value(attrs, "checked").is_some();
                return Some(checked);
            }
        }
    }
    None
}
