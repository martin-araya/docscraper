# Rust ↔ Python converter parity audit (Fase 47)

This document tracks the remaining differences between the Rust
converter (`docscraper_html2md`) and the Python converter
(`src/docscraper/convert/convert.py`). It is the source of truth for
the differential test ceiling and for any future work to close the
remaining gaps.

## State

- **Differential corpus:** 101 inputs (33 golden + 64 bench fixtures + 4 misc).
- **Differential count after Fase 47 work:** **74 / 101 diverge** (down from 90).
- **Areas closed in Fase 47:** paragraph spacing, blockquote `> ` prefix,
  table separator (no spaces), code data-language detection, code noise
  stripping (line numbers, copy buttons), task list checkbox, anchor
  `<a id="…">`, footnote `[^N]` syntax, admonition `> [!KIND]`, details
  block summary, tab panel markers, head/title/meta stripping, nested
  list mixed content, table colspan padding.
- **Test ceiling:** `DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT` is set to
  the current count (74) so the differential test stays green while
  the remaining gaps are worked. The goal is to drop the ceiling to
  0 once the open items below are closed.
- **Default backend:** `python` (see `docs/decisions.md` — Fase 47
  entry). The wheel is opt-in via `DOCSCRAPER_CONVERT_BACKEND=rust`
  or `auto`.

## Closed areas (Fase 47)

| Area | Before | After | Notes |
|---|---|---|---|
| Paragraph spacing | Rust emitted a blank between consecutive `<p>`; Python emits none | Match | `pending_blank = true` after `<p>` body walk |
| Blockquote prefix | Rust dropped `> ` | Match | Buffer + prefix, collapse consecutive blanks |
| Table separator | `| --- | --- |` (spaces) | `|---|---|` (GFM) | Matches Python exactly |
| Code data-language | `<code data-language="sql">` → `text` | Detects `sql` | New `data-language`/`data-highlight-language`/`data-lang` attribute check |
| Code noise stripping | Line numbers and copy buttons leaked through | Stripped | `is_noise_class` on element class in walker; `<button>` dropped |
| Task list | `-  one` (no marker) | `- [x] one` / `- [ ] one` | `<input type="checkbox">` detection |
| Anchor | `{#x}` (Pandoc) | `<a id="x"></a>` | Matches Python; external links keep working |
| Footnote ref | `^[1](#fn-1)` | `[^1]` | `<sup id="fnref-N">` detection |
| Footnote def | inline `<ol>` | `[^N]: text` at end | `<li id="fn-N">` collected to `state.footnote_defs` |
| Admonition | Not detected | `> [!NOTE]` blockquote | Class-based + `<aside role="note">` detection |
| Details block | Emitted raw `<details>` | `> **summary**` + body | Mirrors Python `handle_details` |
| Tab panels | Labels merged, no markers | `<!-- tab: X -->` per panel | `role="tablist"` / `.tablist` / `.tabs` detection |
| Head/title | `<title>` text leaked | Stripped | `head`/`title`/`meta`/`link` now no-op |
| Nested lists | Inner list content merged into outer `<li>` | Separate marker + walk | Block vs inline child split in `emit_li` |
| Table colspan | Single cell per `<th colspan>` | Padded with empty cells | Matches Python padding |

## Open areas (divergences still in the differential corpus)

### O.1 — Bench fixture nav/header handling (≈50 inputs)

**Symptom:** The bench fixtures (`bench/fixtures/{angular,react,docs,multi_version,static_medium,static_small,micronaut,api_reference,…}/*.html`) include `<nav>` and `<header>` elements at the top. The Python converter renders the nav links on separate lines; the Rust converter joins them on a single line with extra whitespace.

**Root cause:** The Rust walker doesn't treat `<nav>`/`<header>` as block elements; the inline `<a>` children get joined without line breaks.

**Status:** Open. Not on the critical path for Fase 47 (the 33 golden tests pass; these are synthetic bench fixtures). To be closed in a follow-up phase.

### O.2 — Paragraph in blockquote blank line

**Symptom:** `<blockquote><p>hi</p></blockquote>` → Python `>\n> hi\n` (empty `>` line between), Rust `> hi\n`.

**Root cause:** Python's blockquote renders the inner `<p>` which adds a leading blank via `emit_blank`, then the blockquote prefixes `> ` to every line including the blank. Rust's blockquote buffer doesn't capture the inner `<p>`'s leading blank the same way.

**Fix sketch:** In `emit_blockquote`, ensure the saved/restore round-trip preserves the inner paragraph's leading blank.

### O.3 — `<details>` trailing blank

**Symptom:** `> **more**\n\n\nbody\n` (Python) vs `> **more**\n\n\nbody\n\n` (Rust) — Rust emits a trailing blank after the body.

**Root cause:** `emit_details_close` calls `state.ensure_blank()` which adds a blank even when one is already pending.

**Fix sketch:** Skip the trailing `ensure_blank` when `state.pending_blank` is already true.

### O.4 — Footnote extra blank between ref and def

**Symptom:** `Ref[^1]\n\n\n[^1]: First footnote text.\n` (Rust) vs `Ref[^1]\n[^1]: First footnote text.\n` (Python).

**Root cause:** The Rust `convert_html` appends footnote defs without a separator, but the preceding `</p>` block already has a trailing `ensure_blank` that adds a blank. Python's `state.flush()` handles this differently.

**Fix sketch:** In `convert_html`, check if the last line is already blank before deciding to add a separator.

### O.5 — Nested list indent (4 vs 2 spaces)

**Symptom:** Python emits `  - inner 1` (2-space indent), Rust emits `    - inner 1` (4-space indent).

**Root cause:** Python uses 2 spaces per level (`"  " * depth`); Rust uses 4 spaces (`"    ".repeat(depth)`).

**Fix sketch:** Change `emit_list_open` and `emit_li` to use 2-space indent. Caveat: the existing Rust unit tests assert 4-space indent — they'd need updating, and the bench `convert_rust` stage may shift slightly.

### O.6 — Tabs extra blank between panels

**Symptom:** `<!-- tab: pip -->\n\n```…```\n\n\n<!-- tab: npm -->` (Rust) vs single blank between panels (Python).

**Root cause:** The tab emitter adds `ensure_blank` after each panel; the inner `<pre>` already leaves `pending_blank = true`, so the total is two blanks. The `pending_blank` pop I added helps but only for the line above the marker, not the line after.

**Status:** Partially fixed in current build; residual single blank between panels remains in some cases.

### O.7 — Table rowspan not implemented

**Symptom:** `<td rowspan="2">` → Python pads the next row with an empty cell; Rust doesn't.

**Status:** Open. Colspan was addressed in Fase 47; rowspan is the mirror case. Tracked for follow-up.

### O.8 — `bench/fixtures/spa_shell/page.html` content

**Symptom:** Python output is empty (the page is a SPA shell with no real content). Rust emits a `<noscript>` fallback line.

**Root cause:** Rust's `<noscript>` branch walks children; Python's walker skips it.

**Fix sketch:** Drop `<noscript>` from the transparent-tag list in the walker.

### O.9 — Inline link in heading (anchor_link_to_first)

**Symptom:** Rust emits a blank line between a heading and a following inline link; Python doesn't.

**Root cause:** The heading's trailing `ensure_blank` is followed by the link's leading `ensure_blank` (or the normalizer's behaviour on the trailing pattern).

**Status:** Low impact; one input in the corpus.

## How to read this document

- **"Closed"** areas: the differential count for that input family is 0.
- **"Open"** areas: the differential still reports a divergence. Each
  entry has a symptom, root cause, and a fix sketch.
- **The differential test** (`tests/integration/convert/test_differential.py`)
  uses `DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT` (default 74, the current
  count) as a ceiling. As areas are closed, drop the ceiling. The
  goal is 0.
- **New divergences** discovered by the fuzz differential
  (`tests/integration/convert/test_fuzz_differential.py`, gated)
  should be added here.

## What "done" looks like

A new phase (Fase 47b or a dedicated parity phase) should:
1. Close all O.x items above.
2. Re-run the differential with ceiling 0.
3. Re-measure `convert_rust` vs `convert_prop` to confirm the speedup
   is still ≥ 1.5×.
4. If both pass, flip the default back to `auto` and update
   `docs/decisions.md` and `ROADMAP.md` accordingly.
5. If either fails, leave the default at `python` and document the
   reason.
