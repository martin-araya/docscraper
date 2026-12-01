"""Integration tests for the render client against the bench server.

Gated by the presence of a Playwright Chromium browser. On machines
without it the tests are skipped. To enable locally:

    uv run playwright install chromium
"""

from __future__ import annotations

from tests.integration.render.conftest import skip_no_browser


@skip_no_browser
def test_render_spa_shell(spa_fixture_root) -> None:  # type: ignore[no-untyped-def]
    """Render the spa_shell fixture in a real Chromium and verify JS ran."""
    from bench.server import local_http_server

    from docscraper.render import RenderClient, RenderConfig

    with local_http_server(spa_fixture_root) as server:
        client = RenderClient(RenderConfig(timeout_s=10.0, wait_until="domcontentloaded"))
        result = client.render_sync(server.url_for("spa_shell/page.html"))
    assert result.ok, f"render failed: {result.error}"
    assert "SPA content" in (result.html or ""), (
        "expected the SPA shell to have JS-injected content; got "
        f"html[:200]={(result.html or '')[:200]!r}"
    )
    assert result.status == 200


@skip_no_browser
def test_render_returns_title(spa_fixture_root) -> None:  # type: ignore[no-untyped-def]
    from bench.server import local_http_server

    from docscraper.render import RenderClient, RenderConfig

    with local_http_server(spa_fixture_root) as server:
        client = RenderClient(RenderConfig())
        result = client.render_sync(server.url_for("spa_shell/page.html"))
    assert result.title == "SPA Shell — Docscraper Bench"


@skip_no_browser
def test_render_with_selector(spa_fixture_root) -> None:  # type: ignore[no-untyped-def]
    from bench.server import local_http_server

    from docscraper.render import RenderClient, RenderConfig

    with local_http_server(spa_fixture_root) as server:
        client = RenderClient(RenderConfig(wait_until="networkidle", timeout_s=15.0))
        result = client.render_sync(
            server.url_for("spa_shell/page.html"),
            selector="h1",
        )
    assert result.ok
    assert result.selector_found == "h1"
    assert result.html is not None
    assert "SPA content" in result.html


@skip_no_browser
def test_render_selector_not_found(spa_fixture_root) -> None:  # type: ignore[no-untyped-def]
    from bench.server import local_http_server

    from docscraper.render import RenderClient, RenderConfig

    with local_http_server(spa_fixture_root) as server:
        client = RenderClient(RenderConfig(timeout_s=2.0))
        result = client.render_sync(
            server.url_for("spa_shell/page.html"),
            selector=".does-not-exist",
        )
    assert result.ok is False
    assert result.status == 0
    assert "does-not-exist" in (result.error or "")
