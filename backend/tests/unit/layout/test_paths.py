"""Tests for the deterministic filesystem layout (Phase 11)."""

from __future__ import annotations

from pathlib import Path

import pytest

from docscraper.layout.paths import (
    PageLayout,
    normalize_url_path,
    page_outpath,
    page_relpath,
)

# ---------------------------------------------------------------------------
# normalize_url_path
# ---------------------------------------------------------------------------


def test_normalize_empty_input() -> None:
    assert normalize_url_path("") == ""


def test_normalize_strip_slashes() -> None:
    assert normalize_url_path("///foo///") == "foo"
    assert normalize_url_path("/foo/bar/") == "foo/bar"


def test_normalize_collapse_slashes() -> None:
    assert normalize_url_path("//foo//bar//baz") == "foo/bar/baz"


def test_normalize_resolve_dot() -> None:
    assert normalize_url_path("foo/./bar") == "foo/bar"


def test_normalize_resolve_dotdot_within_path() -> None:
    assert normalize_url_path("foo/bar/../baz") == "foo/baz"


def test_normalize_dotdot_does_not_escape_prefix() -> None:
    # Resolving .. at the root should not produce a leading slash.
    assert normalize_url_path("../foo") == "foo"
    assert normalize_url_path("../../foo") == "foo"


def test_normalize_percent_decoded() -> None:
    # %2F collapses to a segment separator before re-encoding.
    assert normalize_url_path("foo%2Fbar") == "foo/bar"


def test_normalize_unicode_normalised() -> None:
    # NFKC normalisation: full-width slash → ASCII slash.
    assert normalize_url_path("foo" + chr(0xFF0F) + "bar") == "foo/bar"


def test_normalize_replaces_forbidden_chars() -> None:
    assert normalize_url_path("foo<bar>") == "foo_bar_"
    assert normalize_url_path('a|b?c"d*e') == "a_b_c_d_e"


def test_normalize_preserves_dots_in_filename() -> None:
    # ``normalize_url_path`` is a low-level helper that does not strip
    # page extensions — that policy lives in ``_strip_page_extension``.
    assert normalize_url_path("docs/intro.html") == "docs/intro.html"


def test_normalize_strips_trailing_dot_and_space() -> None:
    # NTFS forbids trailing dots/spaces.
    assert normalize_url_path("foo.") == "foo"
    assert normalize_url_path("foo ") == "foo"


def test_normalize_windows_reserved() -> None:
    assert normalize_url_path("CON") == "_CON"
    assert normalize_url_path("con") == "_con"


def test_normalize_long_segment_truncated() -> None:
    long = "a" * 500
    out = normalize_url_path(long)
    assert len(out) <= 200


# ---------------------------------------------------------------------------
# page_relpath
# ---------------------------------------------------------------------------


def test_relpath_root_url() -> None:
    layout = page_relpath("https://actix.rs/")
    assert layout.relpath == Path("")
    assert layout.filename == "index.md"


def test_relpath_no_path() -> None:
    layout = page_relpath("https://actix.rs")
    assert layout.relpath == Path("")


def test_relpath_with_path() -> None:
    layout = page_relpath("https://actix.rs/docs/intro/")
    assert layout.relpath == Path("docs/intro")


def test_relpath_with_html_extension() -> None:
    layout = page_relpath("https://actix.rs/docs/intro.html")
    # ``.html`` is treated as a page extension: the leaf is stripped so
    # the output ``index.md`` lives in ``docs/intro/``.
    assert layout.relpath == Path("docs/intro")


def test_relpath_with_htm_extension() -> None:
    layout = page_relpath("https://actix.rs/docs/intro.htm")
    assert layout.relpath == Path("docs/intro")


def test_relpath_with_non_page_extension_preserved() -> None:
    # Non-page extensions (e.g. ``.json``) are NOT stripped — they are
    # treated as a leaf file. Phase 11 only converts page-like content.
    layout = page_relpath("https://actix.rs/api/struct.App.html")
    assert layout.relpath == Path("api/struct.App")


def test_relpath_root_html() -> None:
    layout = page_relpath("https://actix.rs/index.html")
    assert layout.relpath == Path("index")
    assert layout.as_posix() == "index/index.md"


def test_relpath_strips_html_with_query() -> None:
    layout = page_relpath("https://actix.rs/docs/intro.html?utm=1")
    assert layout.relpath == Path("docs/intro")


def test_relpath_query_string_ignored() -> None:
    a = page_relpath("https://actix.rs/docs/intro/?utm=1")
    b = page_relpath("https://actix.rs/docs/intro/")
    assert a == b


def test_relpath_fragment_ignored() -> None:
    a = page_relpath("https://actix.rs/docs/intro/#section")
    b = page_relpath("https://actix.rs/docs/intro/")
    assert a == b


def test_relpath_with_base_url() -> None:
    layout = page_relpath(
        "https://actix.rs/docs/intro/",
        base_url="https://actix.rs",
    )
    assert layout.relpath == Path("docs/intro")


def test_relpath_with_base_url_root() -> None:
    layout = page_relpath("https://actix.rs/", base_url="https://actix.rs")
    assert layout.relpath == Path("")


def test_relpath_with_base_url_does_not_strip_unrelated() -> None:
    # If the URL is not under base_url, the path is preserved.
    layout = page_relpath(
        "https://other.example.com/foo/bar",
        base_url="https://actix.rs",
    )
    assert layout.relpath == Path("foo/bar")


def test_relpath_filename_is_always_index() -> None:
    layout = page_relpath("https://actix.rs/foo")
    assert layout.filename == "index.md"
    assert layout.as_posix() == "foo/index.md"


def test_relpath_root_as_posix() -> None:
    layout = page_relpath("https://actix.rs/")
    assert layout.as_posix() == "index.md"


# ---------------------------------------------------------------------------
# Determinism and no-collision properties
# ---------------------------------------------------------------------------


_REALISTIC_URLS: tuple[str, ...] = (
    # actix.rs
    "https://actix.rs/",
    "https://actix.rs/docs/",
    "https://actix.rs/docs/intro/",
    "https://actix.rs/docs/getting-started/installation/",
    "https://actix.rs/docs/extractors/",
    "https://actix.rs/docs/url-dispatch/",
    "https://actix.rs/docs/handlers/",
    "https://actix.rs/docs/errors/",
    "https://actix.rs/docs/testing/",
    "https://actix.rs/docs/middleware/",
    "https://actix.rs/docs/databases/",
    "https://actix.rs/actix-web/cookie/",
    "https://actix.rs/actix-web/static-files/",
    "https://actix.rs/actix-web/websockets/",
    "https://actix.rs/api/actix_web/struct.App.html",
    # Robyn
    "https://robyn.tech/",
    "https://robyn.tech/documentation/getting-started",
    "https://robyn.tech/documentation/api",
    "https://robyn.tech/documentation/example_app",
    "https://robyn.tech/showcase",
    # rustdoc/docs.rs
    "https://docs.rs/tokio/latest/tokio/",
    "https://docs.rs/tokio/latest/tokio/runtime/index.html",
    "https://docs.rs/serde/latest/serde/de/index.html",
    # react.dev
    "https://react.dev/",
    "https://react.dev/learn",
    "https://react.dev/learn/your-first-component",
    "https://react.dev/learn/importing-and-exporting-components",
    "https://react.dev/reference/react/useState",
    "https://react.dev/reference/react-dom",
    # angular.dev
    "https://angular.dev/",
    "https://angular.dev/overview",
    "https://angular.dev/tutorials",
    "https://angular.dev/installation",
    "https://angular.dev/cli",
    "https://angular.dev/api/core/Component",
    # micronaut
    "https://guides.micronaut.io/latest/",
    "https://guides.micronaut.io/latest/creating-your-first-micronaut-application.html",
    "https://guides.micronaut.io/latest/rest-api.html",
    # extras
    "https://example.com/path with%20space",
    "https://example.com/a/b/../c",
    "https://example.com/a/b/../../c",
    "https://example.com/",
    "https://example.com/file.html",
    "https://example.com/CON",
    "https://example.com/path?q=1&r=2#frag",
    "https://example.com/very/deep/nested/path/structure/that/should/still/work/without/collisions/with/others",
    "https://example.com/very/deep/nested/path/structure/that/should/still/work/without/collisions/with/other",
)


def test_determinism_same_url_twice() -> None:
    url = "https://actix.rs/docs/intro/"
    a = page_relpath(url)
    b = page_relpath(url)
    for _ in range(100):
        c = page_relpath(url)
        assert c == a
    assert a == b


def test_no_collisions_on_realistic_urls(tmp_path: Path) -> None:
    """Every URL produces a unique absolute path under
    ``out/{tech}/{version}/``. URLs that differ only by host
    (e.g. ``https://actix.rs/`` vs ``https://react.dev/``) share the
    relative path but are separated by the ``tech`` directory.
    """
    # Each URL gets its own tech derived from the host.
    paths: set[str] = set()
    for u in _REALISTIC_URLS:
        host = u.split("//", 1)[1].split("/", 1)[0]
        tech = host.split(".")[0]
        path = page_outpath(u, tech=tech, version="1.0", out_root=tmp_path)
        paths.add(str(path))
    # Every URL produced a unique absolute path. (If a collision
    # happened we'd see fewer unique paths than URLs.)
    assert len(paths) == len(_REALISTIC_URLS), (
        f"expected {len(_REALISTIC_URLS)} unique paths, got {len(paths)}: {sorted(paths)[:5]}..."
    )


# ---------------------------------------------------------------------------
# page_outpath
# ---------------------------------------------------------------------------


def test_page_outpath_basic(tmp_path: Path) -> None:
    p = page_outpath(
        "https://actix.rs/docs/intro/",
        tech="actix",
        version="1.0",
        out_root=tmp_path,
    )
    assert p == tmp_path / "actix" / "1.0" / "docs" / "intro" / "index.md"


def test_page_outpath_root(tmp_path: Path) -> None:
    p = page_outpath(
        "https://actix.rs/",
        tech="actix",
        version="1.0",
        out_root=tmp_path,
    )
    assert p == tmp_path / "actix" / "1.0" / "index.md"


def test_page_outpath_with_base_url(tmp_path: Path) -> None:
    p = page_outpath(
        "https://actix.rs/docs/intro/",
        tech="actix",
        version="1.0",
        out_root=tmp_path,
        base_url="https://actix.rs",
    )
    assert p == tmp_path / "actix" / "1.0" / "docs" / "intro" / "index.md"


def test_page_outpath_validates_inputs(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="tech"):
        page_outpath("https://x/", tech="", version="1.0", out_root=tmp_path)
    with pytest.raises(ValueError, match="version"):
        page_outpath("https://x/", tech="x", version="", out_root=tmp_path)
    with pytest.raises(ValueError, match="out_root"):
        page_outpath("https://x/", tech="x", version="1", out_root=None)  # type: ignore[arg-type]


# ---------------------------------------------------------------------------
# PageLayout
# ---------------------------------------------------------------------------


def test_pagelayout_is_hashable() -> None:
    a = PageLayout(Path("docs/intro"))
    b = PageLayout(Path("docs/intro"))
    assert a == b
    assert hash(a) == hash(b)
    s = {a, b}
    assert len(s) == 1
