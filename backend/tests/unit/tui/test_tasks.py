from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

import pytest

from docscraper.core.models import RunStatus
from docscraper.crawl.recorder import CrawlRecorder
from docscraper.store import Store
from docscraper.tui import tasks as tasks_mod
from docscraper.tui.tasks import CANCEL_GRACE_SECONDS, Task, TaskManager, TaskState


@pytest.fixture
def manager(tmp_path: Path):
    mgr = TaskManager(tmp_path / "store.sqlite", tmp_path)
    yield mgr
    mgr.shutdown(timeout=0.2)


def _spawn(manager: TaskManager, monkeypatch: pytest.MonkeyPatch, code: str) -> Task:
    real = subprocess.Popen
    monkeypatch.setattr(
        tasks_mod.subprocess,
        "Popen",
        lambda _args, **kw: real([sys.executable, "-c", code], **kw),
    )
    return manager.start("test", "prueba", [])


def _wait(condition, seconds: float = 10) -> None:
    deadline = time.monotonic() + seconds
    while not condition():
        assert time.monotonic() < deadline, "timeout"
        time.sleep(0.02)


def test_real_command_succeeds_and_fails(manager: TaskManager) -> None:
    good = manager.start("version", "versión", ["version"])
    bad = manager.start("validate", "validar", ["validate", "nada", "--version", "1"])
    _wait(lambda: not manager.running(), 20)
    assert good.state is TaskState.DONE
    assert bad.state is TaskState.FAILED
    assert "no_pages" in bad.stdout()


def test_error_text_explains_the_failure(manager, monkeypatch) -> None:
    task = _spawn(manager, monkeypatch, "import sys; sys.exit('no hay red')")
    _wait(lambda: not task.running)
    assert task.error_text() == "no hay red"


def test_cancel_before_there_is_a_run_uses_ctrl_c(manager, monkeypatch) -> None:
    task = _spawn(manager, monkeypatch, "import time; print('x', flush=True); time.sleep(60)")
    _wait(lambda: "x" in task.stdout())
    manager.cancel(task)
    _wait(lambda: not task.running)
    assert task.state is TaskState.CANCELLED


def test_stubborn_process_is_killed(manager, monkeypatch) -> None:
    code = (
        "import signal,time; signal.signal(signal.SIGINT, signal.SIG_IGN);"
        "print('x', flush=True); time.sleep(60)"
    )
    task = _spawn(manager, monkeypatch, code)
    _wait(lambda: "x" in task.stdout())
    manager.cancel(task)
    manager.tick(time.monotonic() + CANCEL_GRACE_SECONDS + 1)
    assert task.running
    manager.tick(time.monotonic() + 2 * CANCEL_GRACE_SECONDS + 1)
    _wait(lambda: not task.running)


def test_cancel_marks_the_run(manager, monkeypatch, tmp_path: Path) -> None:
    recorder = CrawlRecorder.start(
        tmp_path / "store.sqlite", tech="t", seed_url="https://x.dev", root_dir=tmp_path, urls=[]
    )
    assert recorder is not None
    task = _spawn(manager, monkeypatch, "import time; time.sleep(60)")
    task.ids_path.write_text(recorder.run_id + "\n")
    assert manager.task_for_run(recorder.run_id) is task
    manager.cancel(task)
    store = Store.open(tmp_path / "store.sqlite")
    assert store.runs.get(recorder.run_id).status is RunStatus.CANCELLED
    assert task.signals_sent == 0  # the command notices by itself


def test_shutdown_leaves_nothing_running(manager, monkeypatch) -> None:
    task = _spawn(manager, monkeypatch, "import time; time.sleep(60)")
    manager.shutdown(timeout=2)
    assert not task.running
