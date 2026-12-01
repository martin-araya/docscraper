"""Heuristic detector for SPA shells and empty responses.

Used by Fase 9 (Adapter) to decide whether a non-JS HTTP fetch should be
followed by a Playwright render. The heuristic is intentionally simple
so it can be unit-tested without spinning up a browser.
"""

from __future__ import annotations

# Common SPA root markers. Order: most specific first.
_SPA_ROOT_MARKERS: tuple[str, ...] = (
    '<div id="root"></div>',
    '<div id="root" class=',
    '<div id="app"></div>',
    '<div id="__next"></div>',
    '<div id="__nuxt"></div>',
    "<div data-server-rendered",
    "window.__NUXT__",
    "window.__INITIAL_STATE__",
)


class JsDetector:
    """Decide whether a response looks like a SPA shell that needs JS rendering."""

    @staticmethod
    def needs_render(
        html: str | bytes | None,
        *,
        min_bytes: int = 200,
        markers: tuple[str, ...] = _SPA_ROOT_MARKERS,
    ) -> bool:
        """Return True if ``html`` looks like an empty/SPA shell.

        Conservative: any of these conditions triggers render:
        - ``html is None`` (304 with no body) — caller decides, default render.
        - body length below ``min_bytes`` (default 200 bytes).
        - body contains one of the well-known SPA root markers.
        """
        if html is None:
            return True
        text = html if isinstance(html, str) else html.decode("utf-8", errors="replace")
        if len(text) < min_bytes:
            return True
        return any(marker in text for marker in markers)

    @staticmethod
    def text_density(text: str) -> float:
        """Return the ratio of visible text (whitespace-stripped) to total length.

        Used by the Fase 9 Adapter to choose between render and pass-through.
        """
        if not text:
            return 0.0
        stripped = text.strip()
        if not stripped:
            return 0.0
        return len(stripped) / len(text)


__all__ = ["JsDetector"]
