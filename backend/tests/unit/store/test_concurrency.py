"""Acceptance test: N processes claim jobs without duplicates.

The test:

1. Creates a SQLite file with one ``Run`` and 20 queued jobs.
2. Spawns 4 worker processes (each with its own connection) using
   :class:`multiprocessing.get_context("spawn")` so each gets a fresh
   interpreter.
3. Each worker claims 5 jobs and marks them ``succeeded``.
4. After the workers exit, asserts that:

   * all 20 jobs are ``succeeded``;
   * the set of ``claimed_by`` values contains all 4 workers;
   * no worker claimed the same job twice.
"""

from __future__ import annotations

import multiprocessing
import sys
from collections import Counter
from pathlib import Path

from docscraper.core.models import Job, JobKind, JobStatus, new_id, utcnow
from docscraper.store import Store


def _make_jobs(run_id: str, count: int) -> list[Job]:
    return [
        Job(
            id=new_id(),
            run_id=run_id,
            kind=JobKind.DISCOVER,
            payload={},
            status=JobStatus.QUEUED,
            max_attempts=3,
            created_at=utcnow(),
        )
        for _ in range(count)
    ]


def _worker_main(db_path: str, worker_id: str, target_count: int) -> None:
    """Process entry point: claim ``target_count`` jobs and mark them succeeded."""
    store = Store.open(Path(db_path))
    try:
        claimed = 0
        while claimed < target_count:
            job = store.queue.claim_next(worker_id, lease_seconds=10)
            if job is None:
                break
            # Simulate a tiny bit of work then mark succeeded.
            store.queue.complete(job.id, worker_id)
            claimed += 1
    finally:
        store.close()


def test_concurrent_claim_no_duplicates(tmp_path: Path) -> None:
    db = tmp_path / "store.sqlite"

    # Seed 1 run + 20 jobs in the main process.
    store = Store.open(db)
    run_id = new_id()
    from docscraper.core.models import Run, RunStage, RunStatus

    now = utcnow()
    store.runs.create(
        Run(
            id=run_id,
            tech="react",
            version="19.0",
            stages=list(RunStage),
            status=RunStatus.QUEUED,
            created_at=now,
            updated_at=now,
        )
    )
    store.jobs.bulk_enqueue(_make_jobs(run_id, 20))
    store.close()

    ctx = multiprocessing.get_context("spawn")
    procs = [
        ctx.Process(
            target=_worker_main,
            args=(str(db), f"w{i}", 5),
            name=f"w{i}",
        )
        for i in range(4)
    ]
    for p in procs:
        p.start()
    for p in procs:
        p.join(timeout=15)
        assert p.exitcode == 0, f"worker {p.name} exited with {p.exitcode}"

    # Verify the state.
    store = Store.open(db)
    try:
        succeeded = store.jobs.list_for_run(run_id, status=JobStatus.SUCCEEDED)
        assert len(succeeded) == 20, f"expected 20 succeeded, got {len(succeeded)}"
        # Each worker must have claimed exactly 5.
        claims = Counter(j.claimed_by for j in succeeded)
        assert claims == Counter({"w0": 5, "w1": 5, "w2": 5, "w3": 5})
        # Each job appears at most once.
        ids = [j.id for j in succeeded]
        assert len(set(ids)) == 20
    finally:
        store.close()


if __name__ == "__main__":
    import pytest

    sys.exit(pytest.main([__file__, "-v"]))
