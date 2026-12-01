//! Table emitter (simplified GFM).

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::state::{BlockFrame, ConvertState};
use crate::walker::walk_node;

pub fn emit_table_open(state: &mut ConvertState) {
    state.flush_inline();
    state.ensure_blank();
    state.stack.push(BlockFrame::new("table", 0));
    state.stats.tables += 1;
}

pub fn emit_table_close(state: &mut ConvertState) {
    state.flush_inline();
    state.stack.pop();
    state.ensure_blank();
}

pub fn emit_table_row(
    tag: &str,
    _attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    if tag == "tr" {
        let mut cells: Vec<String> = Vec::new();
        let mut max_cols_seen = state
            .stack
            .last()
            .map(|f| f.headers.len())
            .unwrap_or(0);
        for child in children {
            if let NodeData::Element { name, attrs, .. } = &child.data {
                if matches!(name.local.as_ref(), "th" | "td") {
                    state.inline_buf.clear();
                    for gc in child.children.borrow().iter() {
                        walk_node(gc, state);
                    }
                    let body: String = state
                        .inline_buf
                        .iter()
                        .map(|s| s.as_str())
                        .collect::<Vec<_>>()
                        .join("");
                    // Honour ``colspan``/``rowspan`` by padding the
                    // current cell count (matches the Python
                    // ``handle_table`` behaviour).
                    let colspan = attrs
                        .borrow()
                        .iter()
                        .find(|a| a.name.local.as_ref() == "colspan")
                        .and_then(|a| a.value.parse::<usize>().ok())
                        .unwrap_or(1);
                    cells.push(body);
                    for _ in 1..colspan {
                        cells.push(String::new());
                    }
                }
            }
        }
        state.inline_buf.clear();

        if cells.is_empty() {
            return;
        }
        max_cols_seen = max_cols_seen.max(cells.len());
        // Pad short rows to the max column count so the separator has
        // a cell per column.
        let ncols = max_cols_seen;
        while cells.len() < ncols {
            cells.push(String::new());
        }
        let cell_strs: Vec<String> = cells
            .iter()
            .map(|c| if c.is_empty() { " ".to_string() } else { c.clone() })
            .collect();
        state.emit_line(&format!("| {} |", cell_strs.join(" | ")));

        let header_needed = state
            .stack
            .last()
            .map(|f| !f.header_emitted)
            .unwrap_or(false);
        if header_needed {
            let aligns: Vec<String> = (0..ncols).map(|_| "---".to_string()).collect();
            state.emit_line(&format!("|{}|", aligns.join("|")));
            if let Some(frame) = state.stack.last_mut() {
                frame.header_emitted = true;
                frame.headers = (0..ncols).map(|_| String::new()).collect();
            }
        } else if let Some(frame) = state.stack.last_mut() {
            frame.headers = (0..ncols).map(|_| String::new()).collect();
        }
    } else {
        for child in children {
            walk_node(child, state);
        }
    }
}
