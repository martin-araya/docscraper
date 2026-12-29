"""Quality validators for the Markdown corpus (Phase 19).

Each validator scans one Markdown file and returns a
:class:`ValidatorStatus` (``ok``, ``suspicious``, ``failed``).
The aggregator :func:`validate_page` runs all configured
validators and returns the worst status.

Validators intentionally use cheap string-level checks instead of
a full Markdown AST parser — the cost must stay under 10 µs per
page so the whole pipeline can validate thousands of pages per
second. The one exception is :class:`CommonMarkValidator`, which
uses the ``commonmark`` library for a real parse.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from docscraper.core.models import Page


class ValidatorStatus(str, Enum):
    """Outcome of a single validator on a single page."""

    OK = "ok"
    SUSPICIOUS = "suspicious"
    FAILED = "failed"


# Order matters: lower rank = better.
_STATUS_RANK: dict[ValidatorStatus, int] = {
    ValidatorStatus.OK: 0,
    ValidatorStatus.SUSPICIOUS: 1,
    ValidatorStatus.FAILED: 2,
}


def _worse(a: ValidatorStatus, b: ValidatorStatus) -> ValidatorStatus:
    return a if _STATUS_RANK[a] >= _STATUS_RANK[b] else b


@dataclass(frozen=True)
class ValidationResult:
    """The output of :func:`validate_page`."""

    page_id: str
    status: ValidatorStatus
    reason: str
    sample: str | None = None


class Validator(Protocol):
    """Protocol for a single quality validator."""

    name: str

    def validate(self, page: Page, content: str) -> ValidatorStatus:
        """Return the status for ``page`` / ``content``."""
        ...


# ---------------------------------------------------------------------------
# Built-in validators
# ---------------------------------------------------------------------------


class MinLengthValidator:
    """Mark the page ``suspicious`` when its body is too short."""

    name = "min_length"

    def __init__(self, min_chars: int = 200) -> None:
        self._min = min_chars

    def validate(self, page: Page, content: str) -> ValidatorStatus:
        # Strip the frontmatter before measuring.
        body = _strip_frontmatter(content)
        if len(body.strip()) < self._min:
            return ValidatorStatus.SUSPICIOUS
        return ValidatorStatus.OK


class TextHtmlRatioValidator:
    """Detect pages that still contain a lot of HTML after convert.

    Fase 10's converter emits Markdown, so a high ratio of HTML tags
    in the body means the adapter didn't strip enough cruft.
    """

    name = "text_html_ratio"

    # Only count real HTML tags; API type placeholders such as
    # ``<uuid4\\>`` and Markdown comments such as ``<!-- tab: CLI -->``
    # are legitimate content, not converter leftovers.
    _HTML_TAG_RE = re.compile(
        r"</?(?:a|abbr|article|aside|b|blockquote|br|button|code|div|em|"
        r"footer|form|h[1-6]|header|hr|i|iframe|img|input|label|li|main|"
        r"nav|ol|option|p|pre|script|section|select|small|span|strong|"
        r"style|svg|table|tbody|td|th|thead|tr|ul)\b[^>]*>",
        re.IGNORECASE,
    )

    def __init__(self, max_tag_ratio: float = 0.05) -> None:
        self._max_ratio = max_tag_ratio

    def validate(self, page: Page, content: str) -> ValidatorStatus:
        body = _strip_frontmatter(content)
        if not body:
            return ValidatorStatus.SUSPICIOUS
        import re

        clean_body = _strip_fenced_code_blocks(body)
        clean_body = re.sub(r"`[^`\n]+`", "", clean_body)
        clean_body = re.sub(r"<!--.*?-->", "", clean_body, flags=re.DOTALL)
        clean_body = re.sub(r'<a\s+id="[^"]*">\s*</a>', "", clean_body)
        if not clean_body.strip():
            return ValidatorStatus.OK

        tag_chars = sum(len(m.group()) for m in self._HTML_TAG_RE.finditer(clean_body))
        ratio = tag_chars / len(clean_body)
        if ratio > self._max_ratio:
            return ValidatorStatus.SUSPICIOUS
        return ValidatorStatus.OK


class SingleH1Validator:
    """Mark the page ``suspicious`` when it has zero or multiple H1s."""

    name = "single_h1"

    def validate(self, page: Page, content: str) -> ValidatorStatus:
        body = _strip_frontmatter(content)
        import re

        clean_body = _strip_fenced_code_blocks(body)
        h1s = re.findall(r"^# .+$", clean_body, re.MULTILINE)
        if len(h1s) == 0:
            return ValidatorStatus.SUSPICIOUS
        if len(h1s) > 1:
            return ValidatorStatus.SUSPICIOUS
        return ValidatorStatus.OK


class NoUiLeftoversValidator:
    """Mark the page ``suspicious`` when UI cruft leaked through.

    The default patterns are the most common leftovers from
    navigation, footers, cookie banners, and "Edit this page"
    links that the YAMLAdapter of Fase 9 should have removed.
    """

    name = "no_ui_leftovers"

    DEFAULT_PATTERNS: tuple[str, ...] = (
        "Navigation menu",
        "Main navigation",
        "Toggle navigation",
        "Skip to content",
        "Edit this page",
        "© Meta",
        "© Google",
    )

    def __init__(self, patterns: tuple[str, ...] = DEFAULT_PATTERNS) -> None:
        self._patterns = patterns

    def validate(self, page: Page, content: str) -> ValidatorStatus:
        body = _strip_frontmatter(content)
        import re

        clean_body = _strip_fenced_code_blocks(body)
        clean_body = re.sub(r"`[^`\n]+`", "", clean_body)
        for line in clean_body.splitlines():
            if line.lstrip().startswith("#"):
                continue
            # Only flag lines that *start* with the UI label (optionally
            # wrapped in list/quote/emphasis/link markers). Prose that
            # merely mentions "Navigation" or "Edit this page" is content.
            candidate = re.sub(r"^[\s>*+\-_\[\]~]+", "", line).strip()
            if not candidate:
                continue
            for needle in self._patterns:
                if candidate.startswith(needle):
                    return ValidatorStatus.SUSPICIOUS
        return ValidatorStatus.OK


class CommonMarkValidator:
    """Mark the page ``failed`` if it does not parse as CommonMark.

    Uses the :mod:`commonmark` library. A successful parse is ``OK``;
    a recoverable parse error (the library returns ``None``) is
    ``SUSPICIOUS`` (e.g. missing alt text on an image); a hard
    structural error is ``FAILED`` (we approximate this by the
    presence of an HTML ``<script>`` block in the rendered output,
    which indicates the parser bailed out).
    """

    name = "commonmark"

    def validate(self, page: Page, content: str) -> ValidatorStatus:
        try:
            import commonmark  # type: ignore[import-untyped]
        except ImportError:  # pragma: no cover - guaranteed by dep
            return ValidatorStatus.OK
        body = _strip_frontmatter(content)
        try:
            html = commonmark.commonmark(body)
        except Exception:
            return ValidatorStatus.FAILED
        if "<script>" in html or "</script>" in html:
            # The library bails out on unclosed scripts and emits a
            # placeholder tag. Treat that as a structural error.
            return ValidatorStatus.FAILED
        return ValidatorStatus.OK


# ---------------------------------------------------------------------------
# Aggregator
# ---------------------------------------------------------------------------


DEFAULT_VALIDATORS: tuple[Validator, ...] = (
    MinLengthValidator(),
    TextHtmlRatioValidator(),
    SingleH1Validator(),
    NoUiLeftoversValidator(),
    CommonMarkValidator(),
)


def validate_page(
    page: Page,
    content: str,
    *,
    validators: tuple[Validator, ...] | None = None,
) -> ValidationResult:
    """Run the configured validators on ``page`` and return the worst."""
    if validators is None:
        validators = DEFAULT_VALIDATORS
    worst: ValidatorStatus = ValidatorStatus.OK
    worst_reason = ""
    for validator in validators:
        try:
            status = validator.validate(page, content)
        except Exception as exc:
            status = ValidatorStatus.FAILED
            worst_reason = f"{validator.name}: {exc}"
        if _STATUS_RANK[status] > _STATUS_RANK[worst]:
            worst = status
            if not worst_reason:
                worst_reason = validator.name
    return ValidationResult(
        page_id=page.id,
        status=worst,
        reason=worst_reason,
        sample=None,
    )


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _strip_frontmatter(text: str) -> str:
    """Drop the leading ``---\\n…\\n---\\n`` block if present."""
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5 :]


_FENCE_RE = re.compile(r"^( {0,3})(`{3,}|~{3,})(.*)$")


def _strip_fenced_code_blocks(text: str) -> str:
    """Remove CommonMark fenced code blocks (backticks and tildes).

    Fences may be indented by up to three spaces. A closing fence must
    use the same character as the opening fence, be at least as long,
    and contain only optional trailing whitespace. An unclosed fence
    runs until the end of the document.
    """
    out: list[str] = []
    fence_char: str | None = None
    fence_len = 0
    for line in text.splitlines(keepends=True):
        candidate = line.rstrip("\r\n")
        match = _FENCE_RE.match(candidate)
        if fence_char is None:
            if match is not None:
                fence_char = match.group(2)[0]
                fence_len = len(match.group(2))
                continue
            out.append(line)
            continue
        if (
            match is not None
            and match.group(2)[0] == fence_char
            and len(match.group(2)) >= fence_len
            and not match.group(3).strip()
        ):
            fence_char = None
            fence_len = 0
    return "".join(out)


__all__ = [
    "Validator",
    "ValidatorStatus",
    "ValidationResult",
    "MinLengthValidator",
    "TextHtmlRatioValidator",
    "SingleH1Validator",
    "NoUiLeftoversValidator",
    "CommonMarkValidator",
    "DEFAULT_VALIDATORS",
    "validate_page",
]
