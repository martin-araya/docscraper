"""Tests for the link checker (Phase 12)."""

from __future__ import annotations

from pathlib import Path

import pytest

from docscraper.links import check_links


def _write(tmp_path: Path, rel: str, body: str) -> Path:
    p = tmp_path / "actix" / "1.0" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body, encoding="utf-8")
    return p


def test_reports_no_broken_for_consistent_corpus(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "intro/index.md",
        (
            "---\n"
            "source_url: https://actix.rs/intro/\n"
            "---\n"
            "# Intro\n\n"
            "See [usage](../usage/index.md).\n"
        ),
    )
    _write(
        tmp_path,
        "usage/index.md",
        ("---\nsource_url: https://actix.rs/usage/\n---\n# Usage\n"),
    )
    report = check_links(tmp_path, tech="actix", version="1.0", base_url="https://actix.rs")
    assert report.ok
    assert report.total_links == 1
    assert report.internal_total == 1
    assert report.files_scanned == 2


def test_reports_broken_when_target_missing(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "intro/index.md",
        (
            "---\n"
            "source_url: https://actix.rs/intro/\n"
            "---\n"
            "See [missing](https://actix.rs/missing/).\n"
        ),
    )
    report = check_links(tmp_path, tech="actix", version="1.0", base_url="https://actix.rs")
    assert not report.ok
    assert len(report.internal_broken) == 1
    assert report.internal_broken[0].raw_url == "https://actix.rs/missing/"


def test_reports_broken_anchor_when_id_missing(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "intro/index.md",
        ('---\nsource_url: https://actix.rs/intro/\n---\n<a id="install"></a>\n# Install\n'),
    )
    _write(
        tmp_path,
        "usage/index.md",
        ("---\nsource_url: https://actix.rs/usage/\n---\nSee [install](../intro/index.md#nope).\n"),
    )
    report = check_links(tmp_path, tech="actix", version="1.0", base_url="https://actix.rs")
    assert not report.ok
    assert len(report.anchor_broken) == 1
    assert report.anchor_broken[0].raw_fragment == "nope"


def test_external_links_not_reported_as_broken(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "intro/index.md",
        ("---\nsource_url: https://actix.rs/intro/\n---\nSee [google](https://google.com).\n"),
    )
    report = check_links(tmp_path, tech="actix", version="1.0", base_url="https://actix.rs")
    assert report.ok
    assert report.external_total == 1
    assert report.internal_broken == []


def test_aggregates_across_files(tmp_path: Path) -> None:
    for i in range(3):
        _write(
            tmp_path,
            f"page{i}/index.md",
            (
                f"---\nsource_url: https://actix.rs/page{i}/\n---\n"
                f"See [x](https://actix.rs/missing/).\n"
            ),
        )
    report = check_links(tmp_path, tech="actix", version="1.0", base_url="https://actix.rs")
    assert report.files_scanned == 3
    assert len(report.internal_broken) == 3


def test_empty_corpus(tmp_path: Path) -> None:
    report = check_links(tmp_path, tech="actix", version="1.0", base_url="https://actix.rs")
    assert report.ok
    assert report.total_links == 0
    assert report.files_scanned == 0
