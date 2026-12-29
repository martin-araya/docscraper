"""Run ``docscraper`` commands as child processes.

A child keeps the interface responsive (converting pages is CPU work),
cannot take the app down, and is stopped the same way a user would stop
the command: cancel its run, then Ctrl+C, then kill.
"""

from __future__ import annotations

import contextlib
import os
import signal
import subprocess
import sys
import time
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

from docscraper.core.errors import ConflictError
from docscraper.crawl.recorder import RUN_IDS_FILE_ENV
from docscraper.store import Store
from docscraper.tui.commands import extract_json

CANCEL_GRACE_SECONDS = 8.0


class TaskState(Enum):
    RUNNING = "en curso"
    DONE = "terminada"
    FAILED = "fallida"
    CANCELLED = "cancelada"


@dataclass(eq=False)
class Task:
    """One child process. ``service`` marks the API and the workers."""

    kind: str
    title: str
    process: subprocess.Popen[bytes]
    out_path: Path
    err_path: Path
    ids_path: Path
    service: bool = False
    started: float = field(default_factory=time.monotonic)
    cancel_requested: float | None = None
    signals_sent: int = 0

    @property
    def state(self) -> TaskState:
        code = self.process.poll()
        if code is None:
            return TaskState.RUNNING
        if self.cancel_requested is not None:
            return TaskState.CANCELLED
        return TaskState.DONE if code == 0 else TaskState.FAILED

    @property
    def running(self) -> bool:
        return self.state is TaskState.RUNNING

    @property
    def run_ids(self) -> list[str]:
        """Runs created by the command so far."""
        try:
            return self.ids_path.read_text(encoding="utf-8").split()
        except OSError:
            return []

    def stdout(self) -> str:
        return _read(self.out_path)

    def error_text(self) -> str:
        """Explain a failure with the command's own words."""
        out, err = _read(self.out_path), _read(self.err_path)
        with contextlib.suppress(ValueError):
            reported = extract_json(out).get("error")
            if reported:
                return str(reported)[:400]
        for text in (err, out):
            lines = [line.strip() for line in text.splitlines() if line.strip()]
            marked = [line for line in lines if line.lower().startswith("error")]
            if lines:
                return (marked or lines)[-1][:400]
        return f"el comando terminó con código {self.process.returncode}"


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


class TaskManager:
    """Start, watch and stop child commands."""

    def __init__(self, db_path: Path, scratch: Path) -> None:
        self._db_path = db_path
        self._scratch = scratch
        self.tasks: list[Task] = []

    def start(
        self,
        kind: str,
        title: str,
        args: list[str],
        *,
        service: bool = False,
        module: str = "docscraper",
    ) -> Task:
        """Launch ``python -m <module> <args>``."""
        base = self._scratch / f"{len(self.tasks):04d}-{kind}"
        out_path, err_path, ids_path = (base.with_suffix(s) for s in (".out", ".err", ".ids"))
        with open(out_path, "wb") as out, open(err_path, "wb") as err:
            process = subprocess.Popen(
                [sys.executable, "-m", module, *args],
                stdin=subprocess.DEVNULL,
                stdout=out,
                stderr=err,
                env={**os.environ, RUN_IDS_FILE_ENV: str(ids_path), "PYTHONUNBUFFERED": "1"},
                start_new_session=True,
            )
        task = Task(kind, title, process, out_path, err_path, ids_path, service=service)
        self.tasks.append(task)
        return task

    def running(self, kind: str | None = None) -> list[Task]:
        return [t for t in self.tasks if t.running and kind in (None, t.kind)]

    def task_for_run(self, run_id: str) -> Task | None:
        return next((t for t in self.tasks if run_id in t.run_ids), None)

    def cancel(self, task: Task) -> None:
        """Ask ``task`` to stop. :meth:`tick` insists if it does not."""
        if not task.running or task.cancel_requested is not None:
            return
        task.cancel_requested = time.monotonic()
        if not self.cancel_runs(task.run_ids):
            self._signal(task, signal.SIGINT)

    def cancel_runs(self, run_ids: list[str]) -> int:
        """Cancel the unfinished runs among ``run_ids`` in the store."""
        if not run_ids:
            return 0
        cancelled = 0
        store = Store.open(self._db_path)
        try:
            for run_id in run_ids:
                with contextlib.suppress(ConflictError):
                    store.runs.cancel(run_id)
                    cancelled += 1
        finally:
            store.close()
        return cancelled

    def tick(self, now: float | None = None) -> None:
        """Escalate cancellations that are taking too long."""
        moment = time.monotonic() if now is None else now
        for task in self.running():
            if task.cancel_requested is None:
                continue
            waited = moment - task.cancel_requested
            if waited > 2 * CANCEL_GRACE_SECONDS:
                self._signal(task, signal.SIGKILL)
            elif waited > CANCEL_GRACE_SECONDS and task.signals_sent == 0:
                self._signal(task, signal.SIGINT)

    def shutdown(self, timeout: float = 5.0) -> None:
        """Stop everything before the app exits."""
        for task in self.running():
            self.cancel(task)
        deadline = time.monotonic() + timeout
        while self.running() and time.monotonic() < deadline:
            time.sleep(0.05)
        for task in self.running():
            self._signal(task, signal.SIGKILL)
            task.process.wait()

    @staticmethod
    def _signal(task: Task, sig: signal.Signals) -> None:
        task.signals_sent += 1
        # The child leads its own session, so this also reaches the
        # processes it spawned (browser, API workers).
        with contextlib.suppress(ProcessLookupError, PermissionError):
            os.killpg(task.process.pid, sig)


__all__ = ["CANCEL_GRACE_SECONDS", "Task", "TaskManager", "TaskState"]
