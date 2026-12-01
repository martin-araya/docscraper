"""SQLite manifest, queue and event store.

This package is the Fase 3 persistence layer. Each process or worker
owns a :class:`Store`; do not share ``Store`` or its
``sqlite3.Connection`` across threads.

Example
-------
::

    from docscraper.store import Store

    store = Store.open(settings.db_path)
    try:
        store.append_event(run_id=run.id, type="run_started", message="hi")
        # ... read/write via store.runs, store.pages, store.jobs, ...
    finally:
        store.close()
"""

from docscraper.store._dispatch import (
    execute_job,
    finalize_run_if_done,
    reconcile_running_runs,
    record_job_outcome,
)
from docscraper.store.assets import AssetRepository
from docscraper.store.connection import Store
from docscraper.store.diff import RunDiff, diff_runs
from docscraper.store.events import EventRepository
from docscraper.store.exports import ExportRepository
from docscraper.store.jobs import JobRepository, Queue
from docscraper.store.migrations import Migration, MigrationRunner, discover_migrations
from docscraper.store.pages import PageRepository
from docscraper.store.quality import QualityResult, QualityResultRepository
from docscraper.store.row_mapping import (
    dumps_json,
    loads_json,
    model_to_row,
    row_to_model,
    rows_to_models,
)
from docscraper.store.runs import RunRepository

__all__ = [
    "Store",
    "Migration",
    "MigrationRunner",
    "discover_migrations",
    "RunRepository",
    "PageRepository",
    "JobRepository",
    "Queue",
    "EventRepository",
    "ExportRepository",
    "AssetRepository",
    "QualityResult",
    "QualityResultRepository",
    "RunDiff",
    "diff_runs",
    "execute_job",
    "finalize_run_if_done",
    "record_job_outcome",
    "reconcile_running_runs",
    "model_to_row",
    "row_to_model",
    "rows_to_models",
    "dumps_json",
    "loads_json",
]
