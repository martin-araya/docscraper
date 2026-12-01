//! Code-block language detection.
//!
//! 1:1 port of `src/docscraper/convert/language.py` and
//! `src/docscraper/convert/code.py:_LANG_CLASS_PATTERNS`.

use once_cell::sync::Lazy;
use regex::Regex;

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum LanguageMatch {
    /// An exact language was detected from the class/attribute list.
    Known(&'static str),
    /// A language hint was found but it's not in the known list.
    Unknown(String),
    /// No language could be detected.
    None,
}

/// Whitelist of supported language tags. Mirrors the Python
/// `KNOWN_LANGUAGES` set. Kept conservative: the Python code also
/// passes through unknown languages verbatim, but for the Rust
/// differential test we want a small, well-known set.
pub const KNOWN_LANGUAGES: &[&str] = &[
    "rust",
    "python",
    "javascript",
    "typescript",
    "tsx",
    "jsx",
    "go",
    "java",
    "kotlin",
    "swift",
    "scala",
    "bash",
    "shell",
    "sh",
    "sql",
    "yaml",
    "yml",
    "toml",
    "json",
    "html",
    "css",
    "scss",
    "xml",
    "markdown",
    "md",
    "c",
    "cpp",
    "csharp",
    "ruby",
    "php",
    "makefile",
    "dockerfile",
    "graphql",
    "haskell",
    "lua",
    "rust",
];

/// Order matters: more specific patterns first (mirrors Python).
static LANG_CLASS_PATTERNS: Lazy<Vec<Regex>> = Lazy::new(|| {
    vec![
        Regex::new(r"language-([A-Za-z0-9_+\-]+)").unwrap(),
        Regex::new(r"lang-([A-Za-z0-9_+\-]+)").unwrap(),
        Regex::new(r"highlight-source-([A-Za-z0-9_+\-]+)").unwrap(),
        Regex::new(r"highlight-([A-Za-z0-9_+\-]+)").unwrap(),
        Regex::new(r"source-([A-Za-z0-9_+\-]+)").unwrap(), // rustdoc
        Regex::new(r"brush:\s*([A-Za-z0-9_+\-]+)").unwrap(),
        Regex::new(r#"data-language=['"]([A-Za-z0-9_+\-]+)['"]"#).unwrap(),
        Regex::new(r#"data-highlight-language=['"]([A-Za-z0-9_+\-]+)['"]"#).unwrap(),
    ]
});

static NOISE_CLASS_PATTERNS: Lazy<Vec<Regex>> = Lazy::new(|| {
    vec![
        Regex::new(r"(?i)line[-_]?number").unwrap(),
        Regex::new(r"(?i)(^|\s)ln(\s|$)").unwrap(),
        Regex::new(r"(?i)linenums").unwrap(),
        Regex::new(r"(?i)copy[-_]?(button|btn|to)?[-_]?clipboard").unwrap(),
        Regex::new(r"(?i)\bclipboard\b").unwrap(),
        Regex::new(r"(?i)\bcopy\b").unwrap(),
    ]
});

pub fn detect_from_classes(classes: &str) -> LanguageMatch {
    for re in LANG_CLASS_PATTERNS.iter() {
        if let Some(c) = re.captures(classes) {
            let lang = c.get(1).unwrap().as_str().to_lowercase();
            if KNOWN_LANGUAGES.contains(&lang.as_str()) {
                return LanguageMatch::Known(known_alias(&lang));
            }
            return LanguageMatch::Unknown(lang);
        }
    }
    LanguageMatch::None
}

pub fn is_noise_class(classes: &str) -> bool {
    NOISE_CLASS_PATTERNS.iter().any(|re| re.is_match(classes))
}

/// Normalise language aliases (e.g. ``sh`` -> ``bash``, ``yml`` -> ``yaml``).
fn known_alias(lang: &str) -> &'static str {
    match lang {
        "sh" => "bash",
        "yml" => "yaml",
        "md" => "markdown",
        "js" => "javascript",
        "ts" => "typescript",
        other => {
            // Re-resolve against the static list to satisfy the
            // ``&'static str`` return type; we already validated
            // membership above.
            KNOWN_LANGUAGES
                .iter()
                .copied()
                .find(|k| *k == other)
                .unwrap_or("text")
        }
    }
}
