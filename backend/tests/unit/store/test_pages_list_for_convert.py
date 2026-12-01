"""Tests for PageRepository.list_for_convert (Phase 11)."""

from __future__ import annotations

from docscraper.core.models import PageStatus


def test_list_for_convert_returns_only_ready_pages(store, make) -> None:
    """Only ``status='scraped'`` AND ``markdown_path IS NULL`` AND
    ``file_path IS NOT NULL`` should be returned."""
    ready = make.page(
        source_url="https://react.dev/learn",
        status=PageStatus.SCRAPED,
    )
    ready = ready.model_copy(update={"file_path": "/tmp/learn.html"})
    store.pages.upsert(ready)

    pending = make.page(
        source_url="https://react.dev/intro",
        status=PageStatus.PENDING,
    ).model_copy(update={"file_path": "/tmp/intro.html"})
    store.pages.upsert(pending)

    failed = make.page(
        source_url="https://react.dev/broken",
        status=PageStatus.FAILED,
    ).model_copy(update={"file_path": "/tmp/broken.html"})
    store.pages.upsert(failed)

    no_html = make.page(
        source_url="https://react.dev/no-html",
        status=PageStatus.SCRAPED,
    )
    store.pages.upsert(no_html)

    already_converted = make.page(
        source_url="https://react.dev/done",
        status=PageStatus.SCRAPED,
    ).model_copy(
        update={
            "file_path": "/tmp/done.html",
            "markdown_path": "/tmp/done.md",
        }
    )
    store.pages.upsert(already_converted)

    listed = store.pages.list_for_convert("react", "19.0")
    assert [p.id for p in listed] == [ready.id]


def test_list_for_convert_filters_by_tech_and_version(store, make) -> None:
    a = make.page(tech="actix", version="1.0", source_url="https://actix.rs/a").model_copy(
        update={"file_path": "/tmp/a.html"}
    )
    b = make.page(tech="react", version="19.0", source_url="https://react.dev/b").model_copy(
        update={"file_path": "/tmp/b.html"}
    )
    c = make.page(tech="actix", version="2.0", source_url="https://actix.rs/c").model_copy(
        update={"file_path": "/tmp/c.html"}
    )
    store.pages.upsert(a)
    store.pages.upsert(b)
    store.pages.upsert(c)

    assert [p.id for p in store.pages.list_for_convert("actix", "1.0")] == [a.id]
    assert [p.id for p in store.pages.list_for_convert("actix", "2.0")] == [c.id]
    assert [p.id for p in store.pages.list_for_convert("react", "19.0")] == [b.id]


def test_list_for_convert_orders_by_order_then_id(store, make) -> None:
    a = make.page(source_url="https://react.dev/a", order=2).model_copy(
        update={"file_path": "/tmp/a.html"}
    )
    b = make.page(source_url="https://react.dev/b", order=0).model_copy(
        update={"file_path": "/tmp/b.html"}
    )
    c = make.page(source_url="https://react.dev/c", order=1).model_copy(
        update={"file_path": "/tmp/c.html"}
    )
    store.pages.upsert(a)
    store.pages.upsert(b)
    store.pages.upsert(c)
    listed = store.pages.list_for_convert("react", "19.0")
    assert [p.id for p in listed] == [b.id, c.id, a.id]


def test_list_for_convert_respects_limit(store, make) -> None:
    ids: list[str] = []
    for i in range(5):
        p = make.page(source_url=f"https://react.dev/p{i}", order=i).model_copy(
            update={"file_path": f"/tmp/p{i}.html"}
        )
        store.pages.upsert(p)
        ids.append(p.id)
    listed = store.pages.list_for_convert("react", "19.0", limit=2)
    # Ordering is by (order, id); all orders are distinct so we get the
    # first two by ascending order.
    assert [p.id for p in listed] == ids[:2]


def test_list_for_convert_empty(store) -> None:
    assert store.pages.list_for_convert("react", "19.0") == []
