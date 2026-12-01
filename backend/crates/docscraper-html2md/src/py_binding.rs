//! PyO3 binding for the docscraper Rust converter.
//!
//! Only compiled when the ``extension`` Cargo feature is enabled
//! (i.e. by maturin). Keeps `cargo test` working without the Python
//! linker and the abi3 runtime.

#![cfg(feature = "extension")]

use pyo3::prelude::*;

use crate::convert;

#[pyfunction]
pub fn convert_md(html: &str, ctx: Option<&str>) -> PyResult<(String, String)> {
    let ctx = match ctx {
        Some(s) => serde_json::from_str(s)
            .map_err(|e| pyo3::exceptions::PyValueError::new_err(format!("ctx: {e}")))?,
        None => serde_json::Value::Null,
    };
    let out = convert::convert_html(html, ctx)
        .map_err(|e| pyo3::exceptions::PyRuntimeError::new_err(e.to_string()))?;
    let stats = serde_json::to_string(&out.stats)
        .map_err(|e| pyo3::exceptions::PyRuntimeError::new_err(e.to_string()))?;
    Ok((out.markdown, stats))
}

pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(convert_md, m)?)?;
    Ok(())
}
