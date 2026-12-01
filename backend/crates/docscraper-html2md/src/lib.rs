//! HTML to Markdown converter for docscraper.
//!
//! The public entry point is [`convert::convert_html`]; the PyO3
//! binding exposes a single `convert(html, ctx) -> (markdown, stats_json)`.

#![cfg_attr(feature = "extension", deny(unsafe_op_in_unsafe_fn))]
#![warn(missing_debug_implementations)]

pub mod convert;
pub mod ctx;
pub mod diff;
pub mod emitters;
pub mod language;
pub mod state;
pub mod walker;

#[cfg(feature = "extension")]
mod py_binding;

#[cfg(feature = "extension")]
use pyo3::prelude::*;

#[cfg(feature = "extension")]
#[pymodule]
fn docscraper_html2md(_py: Python<'_>, m: &Bound<'_, PyModule>) -> PyResult<()> {
    py_binding::register(m)?;
    m.add("__version__", env!("CARGO_PKG_VERSION"))?;
    Ok(())
}
