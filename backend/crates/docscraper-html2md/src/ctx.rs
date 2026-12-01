//! Convert context parsing.
//!
//! The Python `ConvertContext` (Pydantic) accepts a small set of
//! fields: `source_url`, `default_language`, and a few
//! well-known strings. We accept the same shape as a JSON dict
//! and validate the fields we actually use.

use serde::Deserialize;
use serde_json::Value;

#[derive(Debug, Clone, Default, Deserialize)]
pub struct ConvertContext {
    #[serde(default)]
    pub source_url: Option<String>,
    #[serde(default)]
    pub default_language: Option<String>,
}

impl ConvertContext {
    pub fn from_json(value: &Value) -> Self {
        if value.is_null() {
            return Self::default();
        }
        serde_json::from_value(value.clone()).unwrap_or_default()
    }
}
