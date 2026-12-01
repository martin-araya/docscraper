//! Image (`<img>`) emitter.

use std::cell::RefCell;

use markup5ever::Attribute;

use crate::state::ConvertState;
use crate::walker::attr_value;

pub fn emit_image(attrs: &RefCell<Vec<Attribute>>, state: &mut ConvertState) {
    let src = attr_value(attrs, "src").unwrap_or_default();
    let alt = attr_value(attrs, "alt").unwrap_or_default();
    let title = attr_value(attrs, "title");
    let alt_escaped = alt.replace(']', "\\]").replace('[', "\\[");
    let title_part = title
        .as_deref()
        .map(|t| format!(" \"{}\"", t.replace('"', "\\\"")))
        .unwrap_or_default();
    state.stats.images += 1;
    if src.is_empty() {
        state.inline_buf.push(format!("![{}]()", alt_escaped));
    } else {
        state
            .inline_buf
            .push(format!("![{}]({}{})", alt_escaped, src, title_part));
    }
}
