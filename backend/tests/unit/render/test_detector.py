"""Tests for the SPA shell detector."""

from __future__ import annotations

import pytest

from docscraper.render.detector import JsDetector


def test_needs_render_on_none() -> None:
    assert JsDetector.needs_render(None) is True


def test_needs_render_on_short_body() -> None:
    assert JsDetector.needs_render(b"<html></html>") is True
    assert JsDetector.needs_render("<html></html>") is True


def test_does_not_need_render_on_large_body() -> None:
    body = "<html>" + ("<p>content</p>" * 100) + "</html>"
    assert JsDetector.needs_render(body) is False


def test_detects_react_root() -> None:
    body = (
        "<!DOCTYPE html><html><head><title>App</title></head>"
        '<body><div id="root"></div></body></html>'
    )
    assert JsDetector.needs_render(body) is True


def test_detects_next_root() -> None:
    body = '<!DOCTYPE html><html><body><div id="__next"></div></body></html>'
    assert JsDetector.needs_render(body) is True


def test_does_not_detect_static_content() -> None:
    body = (
        "<!DOCTYPE html><html><body>"
        "<header>Site</header><main><article>"
        "<h1>Title</h1><p>Lots of content here.</p>"
        "</article></main></body></html>" * 10
    )
    assert JsDetector.needs_render(body) is False


def test_threshold_is_configurable() -> None:
    # With a higher threshold, the small body no longer triggers render.
    body = b"<html>just a tiny bit</html>"  # ~25 bytes
    assert JsDetector.needs_render(body) is True
    assert JsDetector.needs_render(body, min_bytes=10) is False


def test_custom_markers() -> None:
    # Build a body large enough to clear the min_bytes threshold, then
    # verify that the marker test is the deciding factor.
    padding = "<!-- " + ("x" * 250) + " -->"
    body = f"<html>{padding}<div id='my-app'></div></html>"
    # Default markers don't include "my-app" → not flagged on marker
    assert JsDetector.needs_render(body) is False
    # Add it (note: same quote style as the body)
    assert JsDetector.needs_render(body, markers=("<div id='my-app'>",)) is True


def test_text_density_empty() -> None:
    assert JsDetector.text_density("") == 0.0
    assert JsDetector.text_density("   ") == 0.0


def test_text_density_runs() -> None:
    text = "  hello world  "
    # 15 chars total, 11 stripped → 0.7333
    assert JsDetector.text_density(text) == pytest.approx(11 / 15)
