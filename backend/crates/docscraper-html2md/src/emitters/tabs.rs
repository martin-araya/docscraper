//! Tab container emitter (`role="tablist"`, `<div class="tablist/tabs/…">`).
//!
//! Mirrors the Python ``handle_tablist`` behaviour: emits an
//! ``<!-- tab: <label> -->`` HTML comment before each tab panel
//! so the renderer can group panels by label.

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::state::ConvertState;
use crate::walker::{attr_class, attr_value, walk_node};

pub fn emit_tablist(
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    state.flush_inline();
    state.ensure_blank();

    let labels = collect_tab_labels(children);
    let panels = collect_tab_panels(children);
    if panels.is_empty() {
        for child in children {
            walk_node(child, state);
        }
        return;
    }
    let default_label = "default";
    let class_str = attr_class(attrs);
    let _ = class_str;
    for (i, panel) in panels.iter().enumerate() {
        let label = labels
            .get(i)
            .cloned()
            .unwrap_or_else(|| default_label.to_string());
        // Avoid a double blank between consecutive panels: the
        // panel's own trailing ``ensure_blank`` (from the inner
        // ``<pre>``) plus ours would emit two blank lines.
        if state.pending_blank {
            state.lines.pop();
        }
        state.emit_line(&format!("<!-- tab: {} -->", label));
        state.ensure_blank();
        for child in panel.children.borrow().iter() {
            walk_node(child, state);
        }
    }
}

fn collect_tab_labels(children: &[Handle]) -> Vec<String> {
    let mut labels: Vec<String> = Vec::new();
    for child in children {
        if let NodeData::Element { name, attrs, .. } = &child.data {
            if attr_value(attrs, "role").as_deref() == Some("tab") {
                let text = collect_text(child);
                let t = text.trim();
                labels.push(if t.is_empty() { "tab".to_string() } else { t.to_string() });
            }
        }
    }
    if !labels.is_empty() {
        return labels;
    }
    for child in children {
        if let NodeData::Element { name: _, attrs, .. } = &child.data {
            let class = attr_class(attrs);
            for token in class.split_whitespace() {
                if token == "tab" || token == "tab-link" || token == "tabs__tab" {
                    let text = collect_text(child);
                    let t = text.trim();
                    labels.push(if t.is_empty() { "tab".to_string() } else { t.to_string() });
                    break;
                }
            }
        }
    }
    labels
}

fn collect_tab_panels(children: &[Handle]) -> Vec<Handle> {
    let panel_selectors = ["tabpanel", "tab-content", "tab-pane", "tabs__panel"];
    for selector in panel_selectors {
        let mut found: Vec<Handle> = Vec::new();
        for child in children {
            if let NodeData::Element { name: _, attrs, .. } = &child.data {
                if attr_value(attrs, "role").as_deref() == Some(selector)
                    || attr_class(attrs).split_whitespace().any(|t| t == selector)
                {
                    found.push(child.clone());
                }
            }
        }
        if !found.is_empty() {
            return found;
        }
    }
    Vec::new()
}

fn collect_text(handle: &Handle) -> String {
    let mut buf = String::new();
    walk_text(handle, &mut buf);
    buf
}

fn walk_text(handle: &Handle, buf: &mut String) {
    match &handle.data {
        NodeData::Text { contents } => {
            buf.push_str(&contents.borrow());
        }
        _ => {
            for child in handle.children.borrow().iter() {
                walk_text(child, buf);
            }
        }
    }
}
