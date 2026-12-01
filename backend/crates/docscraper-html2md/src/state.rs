//! State carried through a single conversion pass.
//!
//! Mirrors `src/docscraper/convert/state.py` 1:1. The Python
//! implementation is the contract; this is a port.

use std::collections::HashMap;

use serde::Serialize;

#[derive(Debug, Clone, Serialize)]
pub struct BlockFrame {
    pub kind: String, // "ul" | "ol" | "pre" | "table" | "blockquote" | "details" | "dl"
    pub depth: usize,
    pub ordered: bool,
    pub counter: i64,
    pub indent: String,
    pub header_emitted: bool,
    pub headers: Vec<String>,
    pub aligns: Vec<String>,
    pub details_open: bool,
}

impl BlockFrame {
    pub fn new(kind: &str, depth: usize) -> Self {
        Self {
            kind: kind.to_string(),
            depth,
            ordered: kind == "ol",
            counter: 0,
            indent: "    ".repeat(depth),
            header_emitted: false,
            headers: Vec::new(),
            aligns: Vec::new(),
            details_open: true,
        }
    }
}

#[derive(Debug, Clone, Default, Serialize)]
pub struct ConvertStats {
    pub code_blocks: usize,
    pub code_blocks_unfenced: usize,
    pub tables: usize,
    pub images: usize,
    pub footnotes: usize,
    pub anchors: usize,
    pub anchor_map: HashMap<String, String>,
}

impl ConvertStats {
    pub fn unfenced_ratio(&self) -> f64 {
        if self.code_blocks == 0 {
            0.0
        } else {
            self.code_blocks_unfenced as f64 / self.code_blocks as f64
        }
    }
}

#[derive(Debug)]
pub struct ConvertState {
    pub lines: Vec<String>,
    pub stack: Vec<BlockFrame>,
    pub footnote_defs: Vec<(String, String)>,
    pub stats: ConvertStats,
    pub inline_buf: Vec<String>,
    pub pending_blank: bool,
    pub in_pre: bool,
    pub pre_lang: Option<String>,
    pub pre_buffer: Vec<String>,
    pub footnote_counter: usize,
    pub anchor_seen: HashMap<String, usize>,
    pub source_url: Option<String>,
}

impl ConvertState {
    pub fn new() -> Self {
        Self {
            lines: Vec::new(),
            stack: Vec::new(),
            footnote_defs: Vec::new(),
            stats: ConvertStats::default(),
            inline_buf: Vec::new(),
            pending_blank: false,
            in_pre: false,
            pre_lang: None,
            pre_buffer: Vec::new(),
            footnote_counter: 0,
            anchor_seen: HashMap::new(),
            source_url: None,
        }
    }

    pub fn emit_line(&mut self, line: &str) {
        self.lines.push(line.to_string());
        self.pending_blank = line.is_empty();
    }

    pub fn flush_inline(&mut self) {
        if !self.inline_buf.is_empty() {
            let joined = self.inline_buf.join("");
            self.lines.push(joined);
            self.inline_buf.clear();
            // Note: do NOT reset ``pending_blank`` here. The Python
            // contract is that ``flush_inline`` pushes directly to
            // ``lines`` without going through ``emit_line``, so
            // ``pending_blank`` preserves the state set by the
            // preceding ``emit_blank`` call. This is what makes
            // consecutive ``<p>`` blocks flow together without a
            // blank line between them.
        }
    }

    pub fn ensure_blank(&mut self) {
        if !self.lines.is_empty() && !self.pending_blank {
            self.lines.push(String::new());
            self.pending_blank = true;
        }
    }

    pub fn current_depth(&self) -> usize {
        self.stack.iter().filter(|f| f.kind == "ul" || f.kind == "ol").count()
    }
}
