"""Tests for the EventRepository."""

from __future__ import annotations

from docscraper.core.models import EventLevel


def test_append_and_get(store, make) -> None:
    event = make.event(type="run_started", message="hi")
    store.events.append(event)
    fetched = store.events.get(event.id)
    assert fetched.message == "hi"
    assert fetched.type.value == "run_started"
    assert fetched.level is EventLevel.INFO


def test_list_for_run_since_id(store, make) -> None:
    a = make.event(run_id="r1", type="run_started", message="a")
    store.events.append(a)
    b = make.event(run_id="r1", type="page_scraped", message="b")
    store.events.append(b)
    c = make.event(run_id="r1", type="page_failed", message="c")
    store.events.append(c)
    # since_id returns events whose ts is greater than the event with that id
    later = store.events.list_for_run("r1", since_id=a.id)
    assert {e.id for e in later} == {b.id, c.id}


def test_list_for_run_filter_by_level(store, make) -> None:
    store.events.append(make.event(run_id="r1", type="run_started"))
    err = make.event(run_id="r1", type="page_failed", message="boom")
    err = err.model_copy(update={"level": EventLevel.ERROR})
    store.events.append(err)
    errors = store.events.list_for_run("r1", level=EventLevel.ERROR)
    assert [e.id for e in errors] == [err.id]


def test_count(store, make) -> None:
    assert store.events.count() == 0
    store.events.append(make.event())
    store.events.append(make.event())
    assert store.events.count() == 2


def test_append_many(store, make) -> None:
    events = [make.event(message=f"m{i}") for i in range(5)]
    n = store.events.append_many(events)
    assert n == 5
    assert store.events.count() == 5
