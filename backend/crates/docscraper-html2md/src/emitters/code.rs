//! Inline `<code>` and block `<pre><code>` emitters.

use std::cell::RefCell;

use markup5ever::Attribute;
use markup5ever_rcdom::{Handle, NodeData};

use crate::language::{detect_from_classes, is_noise_class, LanguageMatch};
use crate::state::ConvertState;
use crate::walker::{attr_class, attr_value, walk_node};

pub fn emit_code(
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    if state.in_pre {
        for child in children {
            walk_node(child, state);
        }
        return;
    }
    let mut buf = String::new();
    for child in children {
        collect_text(child, &mut buf);
    }
    let text = buf.replace('`', "\\`");
    state.inline_buf.push(format!("`{}`", text));
    let _ = attrs;
}

pub fn emit_pre(
    attrs: &RefCell<Vec<Attribute>>,
    children: &[Handle],
    state: &mut ConvertState,
) {
    state.flush_inline();
    state.ensure_blank();

    let class_str = attr_class(attrs);
    let mut lang: Option<String> = None;
    match detect_from_classes(&class_str) {
        LanguageMatch::Known(s) => lang = Some(s.to_string()),
        LanguageMatch::Unknown(s) => lang = Some(s),
        LanguageMatch::None => {}
    }
    if lang.is_none() {
        for child in children {
            if let NodeData::Element { name, attrs, .. } = &child.data {
                if name.local.as_ref() == "code" {
                    let c = attr_class(attrs);
                    if !c.is_empty() {
                        match detect_from_classes(&c) {
                            LanguageMatch::Known(s) => lang = Some(s.to_string()),
                            LanguageMatch::Unknown(s) => lang = Some(s),
                            LanguageMatch::None => {}
                        }
                    }
                    for k in ["data-language", "data-highlight-language", "data-lang"] {
                        if let Some(v) = attr_value(attrs, k) {
                            if !v.is_empty() {
                                lang = Some(v.to_lowercase());
                                break;
                            }
                        }
                    }
                }
            }
        }
    }

    state.in_pre = true;
    state.pre_lang = lang.clone();
    state.pre_buffer.clear();
    for child in children {
        walk_node(child, state);
    }
    state.in_pre = false;

    let mut lines = std::mem::take(&mut state.pre_buffer);

    // Strip lines whose content looks like a noise marker (line number,
    // copy button text). Mirrors the Python ``_strip_noise`` +
    // ``_strip_leading_num`` pipeline.
    lines.retain(|l| !is_noise_class(l));
    let lines: Vec<String> = lines
        .into_iter()
        .map(|l| strip_leading_num(&l).trim_end().to_string())
        .collect();
    let lines: Vec<String> = lines
        .into_iter()
        .skip_while(|l| l.trim().is_empty())
        .collect::<Vec<_>>()
        .into_iter()
        .rev()
        .skip_while(|l| l.trim().is_empty())
        .collect::<Vec<_>>()
        .into_iter()
        .rev()
        .collect();

    let fence = lang.clone().unwrap_or_else(|| "text".to_string());
    state.stats.code_blocks += 1;
    if lang.is_none() {
        state.stats.code_blocks_unfenced += 1;
    }
    state.emit_line(&format!("```{}", fence));
    for line in lines {
        state.emit_line(&line);
    }
    state.emit_line("```");
    state.ensure_blank();
    state.pre_lang = None;
}

fn strip_leading_num(line: &str) -> String {
    // Match ``   1 `` / ``  2 `` prefixes that some doc themes use,
    // preserving the leading whitespace (only one space is consumed
    // along with the digits, matching the Python contract).
    let mut leading_ws = String::new();
    let mut chars = line.chars().peekable();
    while let Some(&c) = chars.peek() {
        if c == ' ' || c == '\t' {
            leading_ws.push(c);
            chars.next();
        } else {
            break;
        }
    }
    let mut digits = String::new();
    while let Some(&c) = chars.peek() {
        if c.is_ascii_digit() {
            digits.push(c);
            chars.next();
        } else {
            break;
        }
    }
    if digits.is_empty() {
        return line.to_string();
    }
    if let Some(&c) = chars.peek() {
        if c == ' ' || c == '\t' {
            chars.next();
            // Preserve one leading space (Python leaves the
            // first space from the original ``   1 `` gap).
            let rest: String = chars.collect();
            return format!("{}{}", leading_ws.chars().next().unwrap_or(' '), rest);
        }
    }
    line.to_string()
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
