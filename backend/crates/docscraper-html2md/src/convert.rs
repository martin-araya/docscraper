//! Top-level convert entry point.
//!
//! Parses ``html`` with html5ever and walks the resulting DOM through
//! the state machine. Returns a Markdown body plus a [`ConvertStats`]
//! snapshot.

use html5ever::driver::ParseOpts;
use html5ever::tendril::TendrilSink;
use html5ever::tree_builder::TreeBuilderOpts;
use markup5ever_rcdom::RcDom;
use serde::Serialize;

use crate::ctx::ConvertContext;
use crate::state::ConvertState;
use crate::walker::walk;

/// Public result of a single `convert_html` call.
#[derive(Debug, Serialize)]
pub struct ConvertResult {
    pub markdown: String,
    pub stats: crate::state::ConvertStats,
}

#[derive(Debug)]
pub struct ConvertError(pub String);

impl std::fmt::Display for ConvertError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str(&self.0)
    }
}

impl std::error::Error for ConvertError {}

pub fn convert_html(html: &str, ctx: serde_json::Value) -> Result<ConvertResult, ConvertError> {
    let parsed_ctx = ConvertContext::from_json(&ctx);
    let dom = parse(html).map_err(ConvertError)?;
    let mut state = ConvertState::new();
    state.source_url = parsed_ctx.source_url.clone();
    walk(&dom.document, &mut state, &parsed_ctx);

    state.flush_inline();
    // Append footnote definitions, one per line. No blank separator
    // (matches the Python contract; the last block element's trailing
    // ensure_blank already provides the gap).
    if !state.footnote_defs.is_empty() {
        let count = state.footnote_defs.len();
        for (label, body) in state.footnote_defs.drain(..) {
            state.lines.push(format!("[^{label}]: {body}"));
        }
        state.stats.footnotes = count;
    }
    while state.lines.last().map(|l| l.is_empty()).unwrap_or(false) {
        state.lines.pop();
    }

    Ok(ConvertResult {
        markdown: state.lines.join("\n") + "\n",
        stats: state.stats,
    })
}

fn parse(html: &str) -> Result<RcDom, String> {
    let opts = ParseOpts {
        tree_builder: TreeBuilderOpts {
            drop_doctype: true,
            ..Default::default()
        },
        ..Default::default()
    };
    // ``one`` returns ``RcDom`` directly; html5ever is infallible in
    // practice (parse errors are reported via ``parse_error`` on the
    // sink, not via this return value).
    Ok(html5ever::parse_document(RcDom::default(), opts)
        .from_utf8()
        .one(html.as_bytes()))
}
