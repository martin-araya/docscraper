"""Date parsing helpers shared across the pipeline layers.

HTTP responses carry ``Last-Modified`` as an RFC 1123 *HTTP-date*
(``Mon, 23 Nov 2026 17:56:29 GMT``), while the store persists
datetimes as ISO-8601. Both formats show up in the wild — legacy rows
and ``FetchResult`` values carry the raw header — so the pipeline
normalizes them in one place instead of trusting a single format.
"""

from __future__ import annotations

from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from typing import Any


def parse_http_date(value: Any) -> datetime | None:
    """Parse an HTTP-date, an ISO-8601 string, or a datetime.

    Returns a timezone-aware UTC :class:`datetime`, or ``None`` when the
    value is empty or cannot be parsed. Naive values are assumed UTC.
    """
    if value is None:
        return None
    if isinstance(value, datetime):
        return value if value.tzinfo is not None else value.replace(tzinfo=UTC)
    if not isinstance(value, str):
        return None
    raw = value.strip()
    if not raw:
        return None
    try:
        parsed = datetime.fromisoformat(raw)
    except ValueError:
        try:
            parsed = parsedate_to_datetime(raw)
        except (TypeError, ValueError):
            return None
    if parsed is None:
        return None
    return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=UTC)


__all__ = ["parse_http_date"]
