# docscraper-html2md

Rust binding of the docscraper HTML→Markdown converter. Built with
PyO3 + maturin and consumed by `docscraper.convert` when the wheel
is available; the Python `selectolax`-based converter is the
fallback and the source of truth for the differential test suite.

See `.kilo/plans/1791736703022-phase-30-31-rust-converter-and-playwright-tuning.md`
for the full plan.
