//! Tag-family emitters.
//!
//! Each module handles a coherent set of HTML tags and is the only
//! place that emits Markdown for those tags. The walker
//! ([`crate::walker`]) dispatches to the right module based on the
//! tag name.

pub mod admonitions;
pub mod code;
pub mod details;
pub mod headings;
pub mod images;
pub mod links;
pub mod lists;
pub mod tables;
pub mod tabs;
