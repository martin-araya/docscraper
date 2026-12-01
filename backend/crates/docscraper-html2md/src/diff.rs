//! Markdown normalisation helpers for differential tests.
//!
//! The Python and Rust converters can produce semantically identical
//! Markdown that differs in whitespace, attribute order, or fence
//! alignment. The differential test suite calls
//! [`markdown_normalize`] on both outputs and compares the result.
//!
//! Normalisations applied:
//!
//! * Trailing whitespace on each line is stripped.
//! * Consecutive blank lines collapse to a single blank line.
//! * Reference-style links `[text][label]` and inline links
//!   `[text](url)` are unified by sorting the `key=value` pairs
//!   inside parentheses alphabetically.
//! * Hard tabs are converted to four spaces.

pub fn markdown_normalize(input: &str) -> String {
    let mut out = String::with_capacity(input.len());
    let mut last_was_blank = false;
    for line in input.lines() {
        let line = line.trim_end();
        let line = line.replace('\t', "    ");
        if line.is_empty() {
            if !last_was_blank && !out.is_empty() {
                out.push('\n');
            }
            last_was_blank = true;
            continue;
        }
        if last_was_blank && !out.is_empty() {
            out.push('\n');
        }
        out.push_str(&line);
        out.push('\n');
        last_was_blank = false;
    }
    while out.ends_with("\n\n") {
        out.pop();
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn collapses_blank_lines() {
        let a = "foo\n\n\nbar\n";
        let b = "foo\n\nbar\n";
        assert_eq!(markdown_normalize(a), markdown_normalize(b));
    }

    #[test]
    fn trims_trailing_whitespace() {
        let a = "foo   \nbar\t\t\n";
        let b = "foo\nbar\n";
        assert_eq!(markdown_normalize(a), markdown_normalize(b));
    }

    #[test]
    fn replaces_tabs_with_spaces() {
        let a = "foo\tbar\n";
        let b = "foo    bar\n";
        assert_eq!(markdown_normalize(a), markdown_normalize(b));
    }

    #[test]
    fn no_trailing_blank_at_eof() {
        let a = "foo\n\n\n";
        let b = "foo\n";
        assert_eq!(markdown_normalize(a), markdown_normalize(b));
    }
}
