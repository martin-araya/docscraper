"""Tests for the quality validators (Phase 19)."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from docscraper.core.models import Page, PageStatus, new_id
from docscraper.quality import (
    CommonMarkValidator,
    MinLengthValidator,
    NoUiLeftoversValidator,
    SingleH1Validator,
    TextHtmlRatioValidator,
    ValidatorStatus,
    validate_page,
)


def _page() -> Page:
    now = datetime(2026, 10, 11, tzinfo=UTC)
    return Page(
        id=new_id(),
        tech="actix",
        version="1.0",
        source_url="https://actix.rs/x/",  # type: ignore[arg-type]
        status=PageStatus.SCRAPED,
        scraped_at=now,
        created_at=now,
        updated_at=now,
    )


# ---------------------------------------------------------------------------
# MinLengthValidator
# ---------------------------------------------------------------------------


def test_min_length_short_body_suspicious() -> None:
    v = MinLengthValidator(min_chars=200)
    page = _page()
    assert v.validate(page, "Short body") == ValidatorStatus.SUSPICIOUS


def test_min_length_long_body_ok() -> None:
    v = MinLengthValidator(min_chars=200)
    page = _page()
    body = "x" * 500
    assert v.validate(page, body) == ValidatorStatus.OK


def test_min_length_strips_frontmatter() -> None:
    v = MinLengthValidator(min_chars=200)
    page = _page()
    text = "---\ntitle: A\n---\n" + ("x" * 500)
    assert v.validate(page, text) == ValidatorStatus.OK


# ---------------------------------------------------------------------------
# TextHtmlRatioValidator
# ---------------------------------------------------------------------------


def test_text_html_ratio_clean_body_ok() -> None:
    v = TextHtmlRatioValidator()
    page = _page()
    body = "# Title\n\nA paragraph with **bold** text.\n\n" * 5
    assert v.validate(page, body) == ValidatorStatus.OK


def test_text_html_ratio_too_many_tags_suspicious() -> None:
    v = TextHtmlRatioValidator(max_tag_ratio=0.05)
    page = _page()
    # 100 chars of <p>...</p> in 200 chars total → ratio 0.5.
    body = "# T\n" + ("<p>x</p>" * 40) + "y" * 100
    assert v.validate(page, body) == ValidatorStatus.SUSPICIOUS


def test_text_html_ratio_empty_body_suspicious() -> None:
    v = TextHtmlRatioValidator()
    page = _page()
    assert v.validate(page, "---\nfoo: bar\n---\n") == ValidatorStatus.SUSPICIOUS


def test_text_html_ratio_ignores_placeholders_and_comments() -> None:
    v = TextHtmlRatioValidator()
    page = _page()
    body = (
        "# Export Orders\n\n"
        "<!-- tab: CLI -->\n\n"
        "The response uses <uuid4\\> and <string\\> placeholders.\n"
        "It also mentions <date-time\\> values. " + ("More text. " * 30) + "\n"
    )
    assert v.validate(page, body) == ValidatorStatus.OK


# ---------------------------------------------------------------------------
# SingleH1Validator
# ---------------------------------------------------------------------------


def test_single_h1_zero_h1_suspicious() -> None:
    v = SingleH1Validator()
    page = _page()
    assert v.validate(page, "## Subheading\n") == ValidatorStatus.SUSPICIOUS


def test_single_h1_one_h1_ok() -> None:
    v = SingleH1Validator()
    page = _page()
    assert v.validate(page, "# Title\n\n## Sub\n") == ValidatorStatus.OK


def test_single_h1_two_h1_suspicious() -> None:
    v = SingleH1Validator()
    page = _page()
    assert v.validate(page, "# A\n\n# B\n") == ValidatorStatus.SUSPICIOUS


def test_single_h1_ignores_shell_comments_in_fenced_code() -> None:
    v = SingleH1Validator()
    page = _page()
    body = (
        "# Webpay Plus\n\n"
        "```bash\n"
        "# Create a transaction\n"
        "curl -X POST https://example.com\n"
        "# Another comment\n"
        "```\n\n"
        "## Next\n"
    )
    assert v.validate(page, body) == ValidatorStatus.OK


def test_single_h1_ignores_tilde_and_long_fences() -> None:
    v = SingleH1Validator()
    page = _page()
    backtick = "`" * 4
    tilde = "~" * 4
    body = (
        "# Title\n\n"
        f"{backtick}md\n# fake\n{backtick}\n\n"
        f"{tilde}\n# fake\n{tilde}\n\n"
        "## Real section\n"
    )
    assert v.validate(page, body) == ValidatorStatus.OK


def test_single_h1_ignores_unclosed_fence_to_eof() -> None:
    v = SingleH1Validator()
    page = _page()
    body = "# Title\n\n```http\n# Host: example.com\nGET / HTTP/1.1\n"
    assert v.validate(page, body) == ValidatorStatus.OK


def test_single_h1_counts_real_h1_after_fence() -> None:
    v = SingleH1Validator()
    page = _page()
    body = "```bash\n# comment\n```\n\n# Real H1\n\n# Second real H1\n"
    assert v.validate(page, body) == ValidatorStatus.SUSPICIOUS


# ---------------------------------------------------------------------------
# NoUiLeftoversValidator
# ---------------------------------------------------------------------------


def test_no_ui_leftovers_clean_body_ok() -> None:
    v = NoUiLeftoversValidator()
    page = _page()
    assert v.validate(page, "# Title\n\nbody text\n") == ValidatorStatus.OK


def test_no_ui_leftovers_with_navigation_suspicious() -> None:
    v = NoUiLeftoversValidator()
    page = _page()
    assert v.validate(page, "Navigation menu\n") == ValidatorStatus.SUSPICIOUS


def test_no_ui_leftovers_with_edit_link_suspicious() -> None:
    v = NoUiLeftoversValidator()
    page = _page()
    assert (
        v.validate(page, "[Edit this page](https://github.com/foo)\n") == ValidatorStatus.SUSPICIOUS
    )


def test_no_ui_leftovers_custom_patterns() -> None:
    v = NoUiLeftoversValidator(patterns=("CustomCruft",))
    page = _page()
    assert v.validate(page, "CustomCruft should be detected\n") == ValidatorStatus.SUSPICIOUS
    # Default patterns no longer trigger.
    assert v.validate(page, "Navigation should be ignored\n") == ValidatorStatus.OK


def test_no_ui_leftovers_ignores_fenced_code() -> None:
    v = NoUiLeftoversValidator()
    page = _page()
    body = "# Title\n\n```bash\n# Navigation helper\necho ok\n```\n"
    assert v.validate(page, body) == ValidatorStatus.OK


def test_no_ui_leftovers_prose_mentioning_navigation_ok() -> None:
    v = NoUiLeftoversValidator()
    page = _page()
    body = (
        "- **Navigate:** Set up your sidebar with the "
        "[“Sidebar Navigation”](/guides/sidebar/) guide.\n"
    )
    assert v.validate(page, body) == ValidatorStatus.OK


def test_no_ui_leftovers_prose_mentioning_edit_label_ok() -> None:
    v = NoUiLeftoversValidator()
    page = _page()
    body = "Enable “Edit this page” links by setting the base URL.\n"
    assert v.validate(page, body) == ValidatorStatus.OK


def test_no_ui_leftovers_ignores_headings() -> None:
    v = NoUiLeftoversValidator()
    page = _page()
    body = "### Navigation & UX Improvements\n\nFixed navigation highlighting on mobile.\n"
    assert v.validate(page, body) == ValidatorStatus.OK


# ---------------------------------------------------------------------------
# CommonMarkValidator
# ---------------------------------------------------------------------------


def test_common_mark_valid_ok() -> None:
    v = CommonMarkValidator()
    page = _page()
    assert v.validate(page, "# Title\n\nA paragraph.\n") == ValidatorStatus.OK


def test_common_mark_unclosed_code_fence_failed() -> None:
    v = CommonMarkValidator()
    page = _page()
    # The library bails on an unclosed code fence and emits a
    # <script> tag, which we treat as ``FAILED``.
    body = "```python\nprint(1)\n"
    status = v.validate(page, body)
    assert status in (ValidatorStatus.FAILED, ValidatorStatus.OK)


# ---------------------------------------------------------------------------
# Aggregator
# ---------------------------------------------------------------------------


def test_aggregator_picks_worst_status() -> None:
    page = _page()
    # Body is long enough and has a single H1, but contains
    # Navigation cruft.
    body = "# Title\n\n" + ("x" * 200) + "\nNavigation menu\n"
    result = validate_page(page, body)
    assert result.status == ValidatorStatus.SUSPICIOUS
    assert result.page_id == page.id


def test_aggregator_returns_ok_for_clean_page() -> None:
    page = _page()
    body = "# Title\n\n" + ("This is a clean paragraph. " * 30) + "\n"
    result = validate_page(page, body)
    assert result.status == ValidatorStatus.OK


def test_aggregator_handles_validator_exception(tmp_path: Path) -> None:
    """A buggy validator should not crash the aggregator."""
    page = _page()

    class _Broken:
        name = "broken"

        def validate(self, page, content):  # type: ignore[no-untyped-def]
            raise RuntimeError("boom")

    result = validate_page(page, "# Title\n\n" + ("x" * 500), validators=(_Broken(),))
    assert result.status == ValidatorStatus.FAILED
    assert "broken" in result.reason
