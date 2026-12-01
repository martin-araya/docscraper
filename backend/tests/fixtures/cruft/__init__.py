"""A doc-style HTML page with the standard cruft docscraper must strip:

* a top navigation bar
* a cookie/consent banner
* a "Edit this page on GitHub" link
* a search form
* a footer

The main content lives inside ``<main>`` and must survive extraction.
"""

from __future__ import annotations

from docscraper.fixtures.build import FixtureMeta, _write_meta, _write_text


def build_cruft_doc(root) -> FixtureMeta:
    """Write a single cruft-heavy HTML page under ``root``."""
    out_dir = root / "cruft"
    html = """<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\">
  <title>Cruft Doc — Docscraper Test</title>
</head>
<body>
  <header>
    <nav class=\"site-nav\"><a href=\"/docs\">Docs</a><a href=\"/api\">API</a></nav>
  </header>
  <aside class=\"sidebar\">
    <ul><li>Sidebar item 1</li><li>Sidebar item 2</li></ul>
  </aside>
  <main>
    <h1>Main Content</h1>
    <p>This is the main content. It should survive extraction.</p>
    <a href=\"https://github.com/example/repo/edit/main/README.md\"
       class=\"edit-page-link\">Edit this page on GitHub</a>
    <form role=\"search\"><input name=\"q\" placeholder=\"Search\"></form>
    <p>More main content here.</p>
  </main>
  <div class=\"cookie-banner\">We use cookies.</div>
  <footer><p>Footer content — should be removed.</p></footer>
  <script>console.log('inline script')</script>
  <style>.foo { color: red; }</style>
</body>
</html>
"""
    _write_text(out_dir / "page.html", html)
    out_dir.mkdir(parents=True, exist_ok=True)
    size = (out_dir / "page.html").stat().st_size
    meta = FixtureMeta(
        name="cruft",
        pages=1,
        expected_size_bytes=size,
        content_hash="",
        notes="Doc page with standard cruft for the extract golden test.",
    )
    import hashlib

    meta.content_hash = hashlib.sha256((out_dir / "page.html").read_bytes()).hexdigest()
    _write_meta(out_dir / "meta.json", meta)
    return meta
