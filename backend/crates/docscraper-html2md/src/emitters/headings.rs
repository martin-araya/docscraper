//! Heading emitter (`<h1>` through `<h6>`).

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::state::ConvertState;
use crate::walker::attr_value;

pub fn emit_heading(
    tag: &str,
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    state.flush_inline();
    state.ensure_blank();
    let level = tag.chars().last().and_then(|c| c.to_digit(10)).unwrap_or(1) as usize;
    let prefix: String = "#".repeat(level);
    let id = attr_value(attrs, "id");

    let mut buf = String::new();
    for child in children {
        collect_text(child, &mut buf);
    }
    let text = buf.trim().to_string();

    let final_id = if let Some(raw) = id {
        let count = state.anchor_seen.entry(raw.clone()).or_insert(0);
        let resolved = if *count == 0 {
            raw.clone()
        } else {
            format!("{}-{}", raw, *count + 1)
        };
        *count += 1;
        state.stats.anchors += 1;
        state.stats.anchor_map.insert(resolved.clone(), text.clone());
        Some(resolved)
    } else {
        None
    };

    if let Some(fid) = final_id {
        // Mirrors the Python ``handle_heading`` behaviour: emit an
        // explicit ``<a id="..."></a>`` so external links keep working.
        state.emit_line(&format!("{} {} <a id=\"{}\"></a>", prefix, text, fid));
    } else {
        state.emit_line(&format!("{} {}", prefix, text));
    }
    state.ensure_blank();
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
