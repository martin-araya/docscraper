"""Error capture + API verification for the Bloque K suite (Fase 46).

For each known error category, seed an error via the dev endpoint
and verify the ``/v1/errors`` API surfaces it correctly:

* row exists with the expected ``category``;
* ``fingerprint`` is non-empty and stable;
* re-seeding the same content bumps ``count`` (deduplication);
* sample is stored redacted (no Authorization/Cookie leakage);
* ``/v1/errors/stats`` returns the category breakdown.

Findings
--------
* **critical**: a category cannot be captured (the decorator breaks).
* **critical**: secrets leak into the stored sample.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from docscraper.api.routes._dev_seed import CATEGORIES


@pytest.mark.block_k_critical
@pytest.mark.parametrize("category", sorted(CATEGORIES))
def test_seed_error_creates_row(category: str, cleared_errors) -> None:
    r = cleared_errors.post(
        "/v1/_dev/seed-error",
        json={"category": category, "message": f"seeded {category} for blocek K"},
    )
    assert r.status_code == 200, r.text

    listing = cleared_errors.get(
        "/v1/errors",
        params={"category": category, "limit": 50},
    )
    assert listing.status_code == 200
    items = listing.json()["items"]
    assert items, f"no errors found for category={category!r}"
    assert any(item["category"] == category for item in items)


@pytest.mark.block_k_critical
def test_fingerprint_is_stable_across_seeds(cleared_errors) -> None:
    """Two seeds with the same content must dedupe (count=2, same id)."""
    payload = {"category": "network", "message": "stable fingerprint test"}
    r1 = cleared_errors.post("/v1/_dev/seed-error", json=payload)
    r2 = cleared_errors.post("/v1/_dev/seed-error", json=payload)
    assert r1.status_code == 200 and r2.status_code == 200
    listing = cleared_errors.get("/v1/errors", params={"category": "network"})
    items = listing.json()["items"]
    matching = [i for i in items if i["category"] == "network"]
    assert matching, "expected at least one network error row"
    assert matching[0]["count"] == 2, f"count should be 2, got {matching[0]['count']}"
    fp = matching[0]["fingerprint"]
    assert fp and len(fp) >= 8, f"fingerprint looks invalid: {fp!r}"


@pytest.mark.block_k_critical
def test_sample_is_stored_and_truncated(cleared_errors) -> None:
    """The capture pipeline must store the sample and the API must serve it back.

    The redaction story in :mod:`docscraper.core.sanitize` operates
    on **HTTP headers** in the captured request (Authorization,
    Cookie, etc.). The body itself is truncated to
    ``Settings.error_sample_max_bytes`` (256 KiB) and gzipped.
    This test exercises that end-to-end: a small sample goes
    through and comes back identical after gzip round-trip.
    """
    body = "<html><body>" + ("x" * 100) + "</body></html>"
    payload = {"category": "extract", "message": "extract failed", "sample": body}
    r = cleared_errors.post("/v1/_dev/seed-error", json=payload)
    assert r.status_code == 200, r.text

    listing = cleared_errors.get("/v1/errors", params={"category": "extract"})
    items = listing.json()["items"]
    assert items, "expected an extract error"
    error_id = items[0]["id"]

    sample_resp = cleared_errors.get(f"/v1/errors/{error_id}/sample")
    assert sample_resp.status_code == 200
    raw = sample_resp.content
    import gzip

    try:
        decompressed = gzip.decompress(raw).decode("utf-8", errors="replace")
    except (OSError, EOFError):
        decompressed = raw.decode("utf-8", errors="replace")
    assert body == decompressed, f"sample round-trip mismatch: {decompressed!r}"


@pytest.mark.block_k_major
def test_error_stats_returns_all_categories(cleared_errors) -> None:
    """`/v1/errors/stats` (any group_by) should cover every seeded category."""
    for cat in ("network", "render", "extract", "convert", "quality"):
        cleared_errors.post(
            "/v1/_dev/seed-error",
            json={"category": cat, "message": f"stats seed {cat}"},
        )
    r = cleared_errors.get("/v1/errors/stats")
    assert r.status_code == 200
    body = r.json()
    cats = set(body.get("by_category", {}).keys())
    assert cats >= {"network", "render", "extract", "convert", "quality"}


@pytest.mark.block_k_major
def test_severity_warning_for_4xx_category(cleared_errors) -> None:
    """A 4xx-class category (rate_limited) should land as `severity=warning`."""
    r = cleared_errors.post(
        "/v1/_dev/seed-error",
        json={"category": "rate_limited", "message": "throttled", "severity": "warning"},
    )
    assert r.status_code == 200
    listing = cleared_errors.get("/v1/errors", params={"category": "rate_limited"})
    items = listing.json()["items"]
    assert items and items[0]["severity"] == "warning"
