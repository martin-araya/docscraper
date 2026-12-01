"""Synthetic fixture builder for the docscraper bench harness.

Each builder is deterministic (no randomness, no timestamps) so the
generated HTML is byte-identical between runs. The fixtures live under
``bench/fixtures/<profile>/`` and are committed to the repository.

Profiles (6):

* ``static_small`` — single static page with navbar, article, footer, code block.
* ``static_medium`` — single page with 50 sections and 5 levels of nesting.
* ``spa_shell`` — empty SPA shell with ``<div id="root"></div>``.
* ``multi_version`` — three versions (v1, v2, latest) of a small index.
* ``api_reference`` — index + 50 function pages (rustdoc-style).
* ``giant_single`` — single page with 10 000 anchors (~2 MB).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from pathlib import Path

FIXTURES_ROOT = Path(__file__).resolve().parent
DEFAULT_ROOT = FIXTURES_ROOT


@dataclass
class FixtureMeta:
    name: str
    version: str = "1.0"
    pages: int = 1
    expected_size_bytes: int = 0
    content_hash: str = ""
    notes: str = ""
    extra: dict[str, str] = field(default_factory=dict)

    def to_json(self) -> dict[str, object]:
        d = asdict(self)
        return d


def _hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_text(path: Path, text: str) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    path.write_bytes(data)
    return len(data)


def _write_meta(path: Path, meta: FixtureMeta) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(meta.to_json(), indent=2) + "\n", encoding="utf-8")


# -- builders ---------------------------------------------------------------


def build_static_small(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Static Small — Docscraper Bench</title>
</head>
<body>
  <nav class="site-nav">
    <a href="/">Home</a>
    <a href="/docs">Docs</a>
  </nav>
  <main>
    <article>
      <h1>Hello, world</h1>
      <p>This is a small static page used by the docscraper bench harness.</p>
      <h2>Section 1</h2>
      <p>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>
      <table>
        <thead><tr><th>col</th><th>val</th></tr></thead>
        <tbody><tr><td>a</td><td>1</td></tr><tr><td>b</td><td>2</td></tr></tbody>
      </table>
      <pre><code class="language-python">def hello() -> str:
    return "world"
</code></pre>
    </article>
  </main>
  <footer>&copy; 2026 Docscraper Bench</footer>
</body>
</html>
"""
    out_dir = root / "static_small"
    page_path = out_dir / "page.html"
    size = _write_text(page_path, html)
    meta = FixtureMeta(
        name="static_small",
        pages=1,
        expected_size_bytes=size,
        content_hash=_hash(html.encode("utf-8")),
        notes="Single static page with navbar, article, table, code block.",
    )
    _write_meta(out_dir / "meta.json", meta)
    return meta


def build_static_medium(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    parts: list[str] = ["<!DOCTYPE html><html><head><title>Static Medium</title></head><body>"]
    parts.append('<nav class="site-nav"><a href="/">Home</a></nav>')
    parts.append("<main>")
    for i in range(50):
        parts.append(f"<section><h2>Section {i + 1}</h2>")
        for j in range(5):
            parts.append(f"<h3>Subsection {i + 1}.{j + 1}</h3>")
            parts.append("<p>Paragraph with <a href='#anchor'>a link</a> and more text. </p>" * 3)
            for k in range(5):
                parts.append(f'<a href="#item-{i}-{j}-{k}">item {i}.{j}.{k}</a> ')
        parts.append("</section>")
    parts.append("</main></body></html>")
    html = "".join(parts)
    out_dir = root / "static_medium"
    page_path = out_dir / "page.html"
    size = _write_text(page_path, html)
    meta = FixtureMeta(
        name="static_medium",
        pages=1,
        expected_size_bytes=size,
        content_hash=_hash(html.encode("utf-8")),
        notes="Single page with 50 sections, 5 levels of nesting, many anchors.",
    )
    _write_meta(out_dir / "meta.json", meta)
    return meta


def build_spa_shell(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>SPA Shell — Docscraper Bench</title>
</head>
<body>
  <div id="root"></div>
  <script>
    // Simulated SPA bootstrap. Real content is rendered client-side.
    document.getElementById('root').innerHTML =
      '<h1>SPA content</h1>' +
      '<p>' + 'lorem ipsum dolor sit amet. '.repeat(40) + '</p>';
  </script>
  <noscript>This page requires JavaScript.</noscript>
</body>
</html>
"""
    out_dir = root / "spa_shell"
    page_path = out_dir / "page.html"
    size = _write_text(page_path, html)
    meta = FixtureMeta(
        name="spa_shell",
        pages=1,
        expected_size_bytes=size,
        content_hash=_hash(html.encode("utf-8")),
        notes=(
            "SPA shell with inline JS that injects content into #root. "
            "HttpClient sees only the empty shell; RenderClient sees the "
            "post-JS DOM."
        ),
    )
    _write_meta(out_dir / "meta.json", meta)
    return meta


def _make_version_page(version: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head><title>Index {version}</title></head>
<body>
  <header><h1>Documentation Index — {version}</h1></header>
  <nav class="version-nav">
    <a href="/v1/">v1</a>
    <a href="/v2/">v2</a>
    <a href="/latest/">latest</a>
  </nav>
  <main>
    <h2>Getting started with {version}</h2>
    <p>Welcome to version {version} of the documentation.</p>
    <ul>
      <li><a href="/docs/install">Install</a></li>
      <li><a href="/docs/quickstart">Quickstart</a></li>
      <li><a href="/docs/api">API</a></li>
    </ul>
  </main>
  <footer>v={version}</footer>
</body>
</html>
"""


def build_multi_version(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    versions = ["v1", "v2", "latest"]
    out_dir = root / "multi_version"
    total_size = 0
    for v in versions:
        size = _write_text(out_dir / v / "index.html", _make_version_page(v))
        total_size += size
    meta = FixtureMeta(
        name="multi_version",
        pages=len(versions),
        expected_size_bytes=total_size,
        content_hash="",
        notes=f"Three versions ({', '.join(versions)}), each a small index.",
    )
    # Single hash for the directory
    import hashlib as _h

    h = _h.sha256()
    for v in versions:
        h.update((out_dir / v / "index.html").read_bytes())
    meta.content_hash = h.hexdigest()
    _write_meta(out_dir / "meta.json", meta)
    return meta


def _make_fn_page(index: int) -> str:
    name = f"fn_{index:03d}"
    sig = f"pub fn {name}(x: i32, y: &str) -> Result<i32, Error>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head><title>Function {name}</title></head>
<body>
  <header><h1>Function <code>{name}</code></h1></header>
  <main>
    <section>
      <h2>Signature</h2>
      <pre><code class="language-rust">{sig}</code></pre>
    </section>
    <section>
      <h2>Description</h2>
      <p>Function number {index}. Computes a value from <code>x</code> and <code>y</code>.</p>
    </section>
    <section>
      <h2>Examples</h2>
      <pre><code class="language-rust">let result = {name}(42, "hello")?;</code></pre>
    </section>
  </main>
  <footer><a href="/api_reference/index.html">back to index</a></footer>
</body>
</html>
"""


def build_api_reference(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    out_dir = root / "api_reference"
    n_fns = 50
    total_size = 0
    parts = ["<!DOCTYPE html><html><head><title>API Reference</title></head><body><ul>"]
    for i in range(1, n_fns + 1):
        slug = f"fn-{i:03d}.html"
        size = _write_text(out_dir / slug, _make_fn_page(i))
        total_size += size
        parts.append(f'<li><a href="{slug}">fn_{i:03d}</a></li>')
    parts.append("</ul></body></html>")
    index_html = "".join(parts)
    size = _write_text(out_dir / "index.html", index_html)
    total_size += size
    meta = FixtureMeta(
        name="api_reference",
        pages=n_fns + 1,
        expected_size_bytes=total_size,
        content_hash="",
        notes=f"Index + {n_fns} function pages (rustdoc-style).",
    )
    import hashlib as _h

    h = _h.sha256()
    h.update((out_dir / "index.html").read_bytes())
    for i in range(1, n_fns + 1):
        h.update((out_dir / f"fn-{i:03d}.html").read_bytes())
    meta.content_hash = h.hexdigest()
    _write_meta(out_dir / "meta.json", meta)
    return meta


def build_giant_single(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    parts: list[str] = ["<!DOCTYPE html><html><head><title>Giant Single</title></head><body>"]
    parts.append("<main>")
    for i in range(10_000):
        parts.append(f'<a id="a-{i}" href="#a-{i + 1}">anchor {i}</a> <span>word{i} </span>')
    parts.append("</main></body></html>")
    html = "".join(parts)
    out_dir = root / "giant_single"
    page_path = out_dir / "page.html"
    size = _write_text(page_path, html)
    meta = FixtureMeta(
        name="giant_single",
        pages=1,
        expected_size_bytes=size,
        content_hash=_hash(html.encode("utf-8")),
        notes="Single page with 10 000 anchors (~2 MB).",
    )
    _write_meta(out_dir / "meta.json", meta)
    return meta


def build_static_site(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    """A small static site useful for discovery / golden tests.

    Files are written directly under ``root`` (not under
    ``root/static_site``) so the bench server can serve them as a
    top-level site. The generated site has ``/index.html``,
    ``/about.html``, ``/docs/intro.html``, ``/llms.txt``,
    ``/sitemap.xml`` and ``/robots.txt``.
    """
    import hashlib

    root.mkdir(parents=True, exist_ok=True)
    (root / "docs").mkdir(parents=True, exist_ok=True)

    index_html = (
        "<!DOCTYPE html>\n"
        "<html><head><title>Static Site</title></head>\n"
        "<body>\n"
        "  <h1>Static Site Index</h1>\n"
        "  <nav>\n"
        '    <a href="/">Home</a>\n'
        '    <a href="/about.html">About</a>\n'
        '    <a href="/docs/intro.html">Intro</a>\n'
        "  </nav>\n"
        "</body></html>\n"
    )
    about_html = (
        "<!DOCTYPE html>\n"
        "<html><head><title>About</title></head>\n"
        "<body>\n"
        "  <h1>About</h1>\n"
        "  <p>About this site.</p>\n"
        '  <a href="/">Back home</a>\n'
        "</body></html>\n"
    )
    intro_html = (
        "<!DOCTYPE html>\n"
        "<html><head><title>Intro</title></head>\n"
        "<body>\n"
        "  <h1>Intro</h1>\n"
        '  <a href="/">Home</a>\n'
        '    <a href="/about.html">About</a>\n'
        "</body></html>\n"
    )
    llms_txt = (
        "# Static Site llms.txt\n"
        "\n"
        "- [Home](http://127.0.0.1/)\n"
        "- [About](http://127.0.0.1/about.html)\n"
        "- [Intro](http://127.0.0.1/docs/intro.html)\n"
    )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        "  <url><loc>http://127.0.0.1/</loc></url>\n"
        "  <url><loc>http://127.0.0.1/about.html</loc></url>\n"
        "  <url><loc>http://127.0.0.1/docs/intro.html</loc></url>\n"
        "</urlset>\n"
    )
    robots_txt = "User-agent: *\nDisallow:\n"

    _write_text(root / "index.html", index_html)
    _write_text(root / "about.html", about_html)
    _write_text(root / "docs" / "intro.html", intro_html)
    _write_text(root / "llms.txt", llms_txt)
    _write_text(root / "sitemap.xml", sitemap_xml)
    _write_text(root / "robots.txt", robots_txt)

    files = [
        root / "index.html",
        root / "about.html",
        root / "docs" / "intro.html",
    ]
    total = sum(p.stat().st_size for p in files)
    h = hashlib.sha256()
    for p in files:
        h.update(p.read_bytes())
    meta = FixtureMeta(
        name="static_site",
        pages=len(files),
        expected_size_bytes=total,
        content_hash=h.hexdigest(),
        notes=(
            "Static site for discovery tests: index/about/docs/intro "
            "plus /llms.txt and /sitemap.xml. Designed for golden tests."
        ),
    )
    _write_meta(root / "meta.json", meta)
    return meta


# ---------------------------------------------------------------------------
# Bloque E (Fase 13-15) — adapters fixtures
# ---------------------------------------------------------------------------


_REACT_INTRO = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Quick Start - React</title>
  <meta name="description" content="A short intro to React.">
</head>
<body>
  <nav class="Navigation">
    <a href="/">Home</a>
    <a href="/learn">Learn</a>
    <a href="/reference/react">Reference</a>
  </nav>
  <aside class="Sidebar"><a href="/learn/your-first-component">Your first component</a></aside>
  <main>
    <article>
      <h1>Quick Start</h1>
      <p>Welcome to <strong>React</strong>! This page is a quick intro.</p>
      <h2 id="what-is-react">What is React?</h2>
      <p>React is a JavaScript library for building user interfaces.</p>
      <h2 id="try-react">Try React</h2>
      <pre><code class="language-jsx">function Hello() { return &lt;h1&gt;Hello&lt;/h1&gt;; }</code></pre>
      <a href="https://github.com/facebook/react/edit/main/quick-start.md">Edit this page</a>
    </article>
  </main>
  <footer>© Meta Platforms</footer>
  <div class="cookie-banner">We use cookies</div>
</body>
</html>
"""

_ANGULAR_INTRO = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Introduction - Angular</title>
</head>
<body>
  <nav><a href="/">Home</a><a href="/overview">Overview</a><a href="/tutorials">Tutorials</a></nav>
  <main>
    <article>
      <h1>Introduction</h1>
      <p>Angular is a development platform for building mobile and desktop applications.</p>
      <h2 id="getting-started">Getting started</h2>
      <p>Install the Angular CLI and create a new project.</p>
      <pre><code class="language-bash">npm install -g &#64;angular/cli</code></pre>
    </article>
  </main>
  <footer>© Google</footer>
</body>
</html>
"""

_MICRONAUT_LONG = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Creating your first Micronaut application - Guides</title>
</head>
<body>
  <nav><a href="/">Home</a><a href="/latest">Latest</a></nav>
  <main>
    <article>
      <h1>Creating your first Micronaut application</h1>
      <p>Introduction to Micronaut framework.</p>
      <h2>Prerequisites</h2>
      <p>You need a JDK 8+.</p>
      <h2>Generating the application</h2>
      <p>Use the CLI to generate a new project.</p>
      <h2>Adding a controller</h2>
      <p>Controllers handle HTTP requests.</p>
      <h2>Running tests</h2>
      <p>Micronaut tests run fast.</p>
      <h2>Deploying</h2>
      <p>Deploy to your favorite cloud.</p>
      <h2>What's next</h2>
      <p>Read the rest of the guide.</p>
    </article>
  </main>
  <footer>© Micronaut</footer>
</body>
</html>
"""


def build_react(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    """Synthetic react.dev fixture (Phase 13). One page mirroring the
    structure of react.dev/learn."""
    (root / "react").mkdir(parents=True, exist_ok=True)
    n = _write_text(root / "react" / "intro.html", _REACT_INTRO)
    h = _hash(_REACT_INTRO.encode("utf-8"))
    meta = FixtureMeta(
        name="react",
        version="19.0",
        pages=1,
        expected_size_bytes=n,
        content_hash=h,
        notes=(
            "react.dev fixture (Phase 13). One page mirroring react.dev/learn. "
            "Has nav, sidebar, main, footer, cookie banner and an 'Edit this page' link."
        ),
    )
    _write_meta(root / "react" / "meta.json", meta)
    return meta


def build_angular(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    """Synthetic angular.dev fixture (Phase 13). One page mirroring
    angular.dev/overview."""
    (root / "angular").mkdir(parents=True, exist_ok=True)
    n = _write_text(root / "angular" / "intro.html", _ANGULAR_INTRO)
    h = _hash(_ANGULAR_INTRO.encode("utf-8"))
    meta = FixtureMeta(
        name="angular",
        version="19.0",
        pages=1,
        expected_size_bytes=n,
        content_hash=h,
        notes=(
            "angular.dev fixture (Phase 13). One page mirroring angular.dev/overview. "
            "Has nav, main, footer."
        ),
    )
    _write_meta(root / "angular" / "meta.json", meta)
    return meta


def build_micronaut_long(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    """Synthetic Micronaut fixture (Phase 14). One long page with 7 H2
    headings used to exercise split-pages."""
    (root / "micronaut").mkdir(parents=True, exist_ok=True)
    n = _write_text(root / "micronaut" / "long.html", _MICRONAUT_LONG)
    h = _hash(_MICRONAUT_LONG.encode("utf-8"))
    meta = FixtureMeta(
        name="micronaut",
        version="4.0",
        pages=1,
        expected_size_bytes=n,
        content_hash=h,
        notes=(
            "Micronaut fixture (Phase 14). One long page with 7 H2 headings; "
            "exercises the split-pages CLI."
        ),
    )
    _write_meta(root / "micronaut" / "meta.json", meta)
    return meta


# ---------------------------------------------------------------------------
# Phase 15 — API doc fixtures
# ---------------------------------------------------------------------------


def _rustdoc_items_html(crate: str, items: list[str]) -> str:
    item_blocks = []
    for name in items:
        item_blocks.append(
            f'<section class="method" id="method.{name}">\n'
            f'  <h2 id="{name}" class="method-header">{name}</h2>\n'
            f'  <pre class="language-rust">fn {name}(&amp;self) -&gt; Result&lt;T&gt;</pre>\n'
            f"  <p>Documentation for <code>{name}</code>.</p>\n"
            f'  <section class="impl" id="impl.{name}-Send">\n'
            f'    <h3 class="impl-header">impl Send for {name}</h3>\n'
            f"  </section>\n"
            f"</section>"
        )
    return (
        "<!DOCTYPE html><html><head><title>"
        + crate
        + "</title></head><body>"
        + '<main class="docblock">'
        + "<h1>Module <code>"
        + crate
        + "</code></h1>"
        + "".join(item_blocks)
        + "</main></body></html>"
    )


def _javadoc_items_html(_package: str, items: list[str]) -> str:
    item_blocks = []
    for name in items:
        item_blocks.append(
            '<dl class="method-summary">'
            f'<dt id="{name}()"><span class="member-name">{name}</span></dt>'
            f"<dd>Documentation for <code>{name}</code>.</dd>"
            "</dl>"
        )
    return (
        "<!DOCTYPE html><html><head><title>API</title></head><body>"
        '<section class="package-detail">' + "".join(item_blocks) + "</section></body></html>"
    )


def _typedoc_items_html(_module: str, items: list[str]) -> str:
    item_blocks = []
    for name in items:
        item_blocks.append(
            f'<section class="tsd-member tsd-kind-function">\n'
            f'  <h3 id="{name}" class="tsd-member-title">{name}</h3>\n'
            f'  <div class="tsd-comment">Documentation for <code>{name}</code>.</div>\n'
            f"</section>"
        )
    return (
        "<!DOCTYPE html><html><head><title>API</title></head><body>"
        '<section class="tsd-panel">' + "".join(item_blocks) + "</section></body></html>"
    )


def _sphinx_items_html(_module: str, items: list[str]) -> str:
    item_blocks = []
    for name in items:
        item_blocks.append(
            f'<dl class="py function">\n'
            f'  <dt id="id{name}"><code class="sig-name">{name}</code></dt>\n'
            f"  <dd>Documentation for <code>{name}</code>.</dd>\n"
            f"</dl>"
        )
    return (
        "<!DOCTYPE html><html><head><title>API</title></head><body>"
        '<section class="body">' + "".join(item_blocks) + "</section></body></html>"
    )


def _write_api_doc(root: Path, tech: str, html: str) -> FixtureMeta:
    (root / tech).mkdir(parents=True, exist_ok=True)
    n = _write_text(root / tech / "module.html", html)
    h = _hash(html.encode("utf-8"))
    meta = FixtureMeta(
        name=tech,
        version="1.0",
        pages=1,
        expected_size_bytes=n,
        content_hash=h,
        notes=(f"{tech} fixture (Phase 15). Single module page with multiple API items."),
    )
    _write_meta(root / tech / "meta.json", meta)
    return meta


def build_rustdoc(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    items = [f"item_{i}" for i in range(20)]
    return _write_api_doc(root, "docs_rs", _rustdoc_items_html("tokio", items))


def build_javadoc(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    items = [f"item_{i}" for i in range(20)]
    return _write_api_doc(root, "javadoc", _javadoc_items_html("com.example", items))


def build_typedoc(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    items = [f"item_{i}" for i in range(20)]
    return _write_api_doc(root, "typedoc", _typedoc_items_html("mylib", items))


def build_sphinx(root: Path = DEFAULT_ROOT) -> FixtureMeta:
    items = [f"item_{i}" for i in range(20)]
    return _write_api_doc(root, "sphinx", _sphinx_items_html("mymodule", items))


BUILDERS: list[Callable[[Path], FixtureMeta]] = [
    build_static_small,
    build_static_medium,
    build_spa_shell,
    build_multi_version,
    build_api_reference,
    build_giant_single,
    build_static_site,
    build_react,
    build_angular,
    build_micronaut_long,
    build_rustdoc,
    build_javadoc,
    build_typedoc,
    build_sphinx,
]


def build_all(root: Path = DEFAULT_ROOT) -> list[FixtureMeta]:
    out: list[FixtureMeta] = []
    for builder in BUILDERS:
        out.append(builder(root))
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="bench-fixtures",
        description="Generate synthetic HTML fixtures for the docscraper bench.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_ROOT,
        help="Output directory (default: bench/fixtures).",
    )
    args = parser.parse_args(argv)
    out = build_all(args.out)
    for meta in out:
        print(
            f"{meta.name}: {meta.pages} page(s), "
            f"{meta.expected_size_bytes} bytes, hash={meta.content_hash[:12]}"
        )
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
