"""Tests for the RunRepository."""

from __future__ import annotations

import pytest

from docscraper.core.errors import ConflictError, NotFoundError
from docscraper.core.models import RunStage, RunStatus


def test_create_and_get(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    fetched = store.runs.get(run.id)
    assert fetched.id == run.id
    assert fetched.tech == run.tech
    assert fetched.stages == list(RunStage)


def test_create_round_trips_counters(store, make) -> None:
    run = make.run()
    run = run.model_copy(update={"counters": {"pages_scraped": 3, "errors": 1}})
    store.runs.create(run)
    fetched = store.runs.get(run.id)
    assert fetched.counters == {"pages_scraped": 3, "errors": 1}


def test_create_idempotency_key_collision(store, make) -> None:
    store.runs.create(make.run(idempotency_key="dup"))
    with pytest.raises(ConflictError):
        store.runs.create(make.run(idempotency_key="dup"))


def test_create_no_idempotency_key_allows_many(store, make) -> None:
    store.runs.create(make.run())
    store.runs.create(make.run())  # both succeed; no key to collide on
    runs = store.runs.list(tech="react")
    assert len(runs) == 2


def test_find_by_idempotency_key(store, make) -> None:
    run = make.run(idempotency_key="k1")
    store.runs.create(run)
    assert store.runs.find_by_idempotency_key("k1").id == run.id
    assert store.runs.find_by_idempotency_key("missing") is None


def test_get_missing_raises(store, make) -> None:
    with pytest.raises(NotFoundError):
        store.runs.get("does-not-exist")


def test_update_status_touches_updated_at(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    original = store.runs.get(run.id).updated_at
    updated = store.runs.update_status(run.id, RunStatus.RUNNING)
    assert updated.status is RunStatus.RUNNING
    assert updated.updated_at >= original


def test_merge_counters(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    store.runs.merge_counters(run.id, {"pages_scraped": 2, "errors": 1})
    store.runs.merge_counters(run.id, {"pages_scraped": 3})
    fetched = store.runs.get(run.id)
    assert fetched.counters["pages_scraped"] == 5
    assert fetched.counters["errors"] == 1


def test_list_filter_by_tech_and_status(store, make) -> None:
    a = make.run(tech="react", version="19.0")
    b = make.run(tech="actix", version="0.1")
    c = make.run(tech="react", version="18.0")
    store.runs.create(a)
    store.runs.create(b)
    store.runs.create(c)
    only_react = store.runs.list(tech="react")
    assert {r.id for r in only_react} == {a.id, c.id}
    only_queued = store.runs.list(status=RunStatus.QUEUED)
    assert {r.id for r in only_queued} == {a.id, b.id, c.id}
