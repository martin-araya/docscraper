"""End-to-end tests for the audit-links worker handler (Phase 42).

The handler walks the corpus, extracts unique external links from
the Markdown bodies, HEADs each, and persists the result in
``link_checks``. We exercise the handler directly (not via the
subprocess) to keep the test fast and free of port allocation.

The external link collector filters out ``localhost`` and
``127.0.0.*`` (loopback) to avoid recursing on self-references.
So our test rewrites the corpus links to a public-looking
hostname and uses ``respx`` to mock the HTTP response.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import httpx
import pytest

from docscraper.core.config import Settings
from docscraper.core.models import (
    Job,
    JobKind,
    Page,
    PageStatus,
    new_id,
    utcnow,
)
from docscraper.store.connection import Store
from docscraper.worker import handlers

# Use respx-friendly public-looking hostnames; respx intercepts by
# URL pattern.
HOST_OK = "https://ext.example"
HOST_FAIL = "https://broken.example"


def _seed_md_corpus(
    out_root: Path, tech: str = "actix", version: str = "1.0"
) -> tuple[str, str, str]:
    """Write two MD files with external links."""
    md_root = out_root / tech / version
    md_root.mkdir(parents=True)
    md_a = md_root / "a" / "index.md"
    md_a.parent.mkdir(parents=True)
    md_a.write_text(
        "---\n"
        "title: A\n"
        "source_url: https://actix.rs/docs/a\n"
        "---\n"
        "# A\n\n"
        f"See [ext1]({HOST_OK}/1) and [ext2]({HOST_OK}/2).\n",
        encoding="utf-8",
    )
    md_b = md_root / "b" / "index.md"
    md_b.parent.mkdir(parents=True)
    md_b.write_text(
        "---\n"
        "title: B\n"
        "source_url: https://actix.rs/docs/b\n"
        "---\n"
        "# B\n\n"
        f"Same [ext1]({HOST_OK}/1) plus a [broken]({HOST_FAIL}/missing).\n",
        encoding="utf-8",
    )
    return md_a, md_b


def test_run_audit_links_records_results(tmp_path: Path) -> None:
    settings = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
    )
    md_a, md_b = _seed_md_corpus(settings.output_dir)
    assert md_a.exists() and md_b.exists()

    with httpx.Client() as _client, pytest.MonkeyPatch.context() as mp:
        # ``respx`` is what we'd normally use; here we just
        # monkeypatch ``httpx.Client.request`` to return our canned
        # response. Simpler and self-contained.
        def _fake_request(self, method, url, **kwargs):
            if "broken.example" in str(url):
                return httpx.Response(500, request=httpx.Request(method, url))
            return httpx.Response(200, request=httpx.Request(method, url))

        mp.setattr(httpx.Client, "request", _fake_request)

        store = Store.open(settings.db_path)
        try:
            job = Job(
                id=new_id(),
                kind=JobKind.AUDIT_LINKS,
                run_id="run-1",
                payload={
                    "tech": "actix",
                    "version": "1.0",
                    "sample_size": 50,
                    "method": "HEAD",
                },
                created_at=utcnow(),
            )
            outcome = handlers.run_audit_links(store, job, settings=settings)
        finally:
            store.close()

    assert outcome == "ok"
    store = Store.open(settings.db_path)
    try:
        rows = store.link_checks.list_for_run("run-1")
        ok = store.link_checks.count_for_run("run-1")
        failed = store.link_checks.count_for_run("run-1", only_failed=True)
    finally:
        store.close()
    assert len(rows) >= 3
    # 2 unique OK URLs + 1 broken.
    assert ok >= 2
    assert failed >= 1
    broken_rows = [r for r in rows if "broken.example" in r.target_url]
    assert len(broken_rows) == 1
    assert broken_rows[0].status_code == 500
    assert broken_rows[0].ok == 0


def test_run_audit_links_dedupes_across_pages(tmp_path: Path) -> None:
    settings = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
    )
    md_a, md_b = _seed_md_corpus(settings.output_dir)
    # Both pages should now only reference the same single URL.
    # Page a originally has ext1 + ext2; drop ext2.
    text_a = md_a.read_text(encoding="utf-8")
    text_a = text_a.replace("[ext2](https://ext.example/2)", "")
    md_a.write_text(text_a, encoding="utf-8")
    # Page b originally has ext1 + broken; drop broken.
    text_b = md_b.read_text(encoding="utf-8")
    text_b = text_b.replace("[broken](https://broken.example/missing)", "")
    md_b.write_text(text_b, encoding="utf-8")

    with httpx.Client() as _client, pytest.MonkeyPatch.context() as mp:

        def _fake_request(self, method, url, **kwargs):
            return httpx.Response(200, request=httpx.Request(method, url))

        mp.setattr(httpx.Client, "request", _fake_request)

        store = Store.open(settings.db_path)
        try:
            job = Job(
                id=new_id(),
                kind=JobKind.AUDIT_LINKS,
                run_id="run-2",
                payload={
                    "tech": "actix",
                    "version": "1.0",
                    "sample_size": 50,
                    "method": "HEAD",
                },
                created_at=utcnow(),
            )
            handlers.run_audit_links(store, job, settings=settings)
        finally:
            store.close()
    store = Store.open(settings.db_path)
    try:
        rows = store.link_checks.list_for_run("run-2")
    finally:
        store.close()
    # One unique URL (ext1), recorded once even though referenced
    # from both pages.
    assert len({r.target_url for r in rows}) == 1


def test_run_audit_links_returns_failed_when_corpus_missing(tmp_path: Path) -> None:
    settings = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
    )
    # Don't seed any MD files — the handler should fail loudly
    # so the operator notices (vs silently returning "ok" with
    # an empty result that would mask configuration errors).
    store = Store.open(settings.db_path)
    try:
        job = Job(
            id=new_id(),
            kind=JobKind.AUDIT_LINKS,
            run_id="run-empty",
            payload={
                "tech": "actix",
                "version": "1.0",
                "sample_size": 50,
                "method": "HEAD",
            },
            created_at=utcnow(),
        )
        outcome = handlers.run_audit_links(store, job, settings=settings)
    finally:
        store.close()
    assert outcome == "failed"


def test_run_audit_links_records_failures(tmp_path: Path) -> None:
    settings = Settings(
        data_dir=tmp_path / "data",
        db_path=tmp_path / "data" / "docscraper.sqlite",
        output_dir=tmp_path / "out",
    )
    _seed_md_corpus(settings.output_dir)

    with httpx.Client() as _client, pytest.MonkeyPatch.context() as mp:

        def _fake_request(self, method, url, **kwargs):
            return httpx.Response(500, request=httpx.Request(method, url))

        mp.setattr(httpx.Client, "request", _fake_request)

        store = Store.open(settings.db_path)
        try:
            job = Job(
                id=new_id(),
                kind=JobKind.AUDIT_LINKS,
                run_id="run-fail",
                payload={
                    "tech": "actix",
                    "version": "1.0",
                    "sample_size": 50,
                    "method": "HEAD",
                },
                created_at=utcnow(),
            )
            handlers.run_audit_links(store, job, settings=settings)
        finally:
            store.close()
    store = Store.open(settings.db_path)
    try:
        rows = store.link_checks.list_for_run("run-fail")
        failed = store.link_checks.count_for_run("run-fail", only_failed=True)
    finally:
        store.close()
    assert failed >= 3
    assert all(r.ok == 0 for r in rows)
