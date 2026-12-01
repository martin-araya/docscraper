"""Tests for the ExportRepository."""

from __future__ import annotations

import pytest

from docscraper.core.errors import NotFoundError
from docscraper.core.models import Export, ExportStatus, ExportTarget, new_id, utcnow


def _make_export(run_id: str, target: ExportTarget = ExportTarget.NOTION) -> Export:
    now = utcnow()
    return Export(
        id=new_id(),
        run_id=run_id,
        page_id=None,
        target=target,
        status=ExportStatus.PENDING,
        created_at=now,
        updated_at=now,
    )


def test_upsert_and_get(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    export = _make_export(run.id)
    stored = store.exports.upsert(export)
    assert stored.id == export.id
    assert stored.status is ExportStatus.PENDING
    fetched = store.exports.get(stored.id)
    assert fetched.target is ExportTarget.NOTION


def test_upsert_idempotent_on_natural_key(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    # Use a non-NULL page_id so the UNIQUE (run_id, page_id, target) fires
    # (SQLite treats NULL as distinct in unique constraints).
    e1 = _make_export(run.id).model_copy(update={"page_id": "page-1"})
    store.exports.upsert(e1)
    from docscraper.core.models import utcnow

    e2 = e1.model_copy(
        update={
            "id": "different-id",
            "status": ExportStatus.SUCCEEDED,
            "external_id": "np-1",
            "updated_at": utcnow(),
        }
    )
    stored = store.exports.upsert(e2)
    assert stored.id == e1.id
    assert stored.status is ExportStatus.SUCCEEDED
    assert stored.external_id == "np-1"


def test_update_status(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    export = store.exports.upsert(_make_export(run.id))
    updated = store.exports.update_status(
        export.id, ExportStatus.SUCCEEDED.value, external_id="np-1"
    )
    assert updated.status is ExportStatus.SUCCEEDED
    assert updated.external_id == "np-1"


def test_list_for_run(store, make) -> None:
    run = make.run()
    store.runs.create(run)
    store.exports.upsert(_make_export(run.id, target=ExportTarget.NOTION))
    store.exports.upsert(_make_export(run.id, target=ExportTarget.ZIP))
    assert len(store.exports.list_for_run(run.id)) == 2


def test_get_missing_raises(store, make) -> None:
    with pytest.raises(NotFoundError):
        store.exports.get("missing")
