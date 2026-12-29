"""Real redirects versus pages that only mention one."""

from __future__ import annotations

import pytest

from docscraper.extract.generic import GenericAdapter
from docscraper.extract.redirects import client_side_redirect

TEXT = "Un párrafo con contenido de verdad. " * 10


@pytest.mark.parametrize(
    "html",
    [
        '<meta http-equiv="refresh" content="0; url=/new/">',
        "<script>window.location.href = '/new/'</script><p>Redirecting...</p>",
        '<script>location.replace("/new/")</script>',
    ],
)
def test_redirect_stubs(html: str) -> None:
    assert client_side_redirect(html) == "/new/"


@pytest.mark.parametrize(
    "extra",
    [
        "<script>if (old) window.location = '/login'</script>",
        "<pre><code>window.location = '/x'</code></pre>",
        '<noscript><meta http-equiv="refresh" content="0; url=/nojs"></noscript>',
    ],
)
async def test_a_page_with_text_is_not_a_redirect(extra: str) -> None:
    html = f"<html><body><main><h1>T</h1><p>{TEXT}</p>{extra}</main></body></html>"
    assert client_side_redirect(html) is None
    page = await GenericAdapter().extract(html, "https://e.com/")
    assert "contenido de verdad" in page.content
