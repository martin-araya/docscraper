"""Shared widgets and dialogs."""

from __future__ import annotations

import asyncio
import sqlite3
from typing import TYPE_CHECKING, cast

from textual import on, work
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.content import Content
from textual.screen import ModalScreen
from textual.widget import Widget
from textual.widgets import Button, Input, Label, ProgressBar, Static

from docscraper.core.models import RunStatus
from docscraper.tui import data
from docscraper.tui.commands import FormError
from docscraper.tui.tasks import Task, TaskState

if TYPE_CHECKING:
    from docscraper.tui.app import DocscraperApp

POLL_SECONDS = 1.0


def format_seconds(seconds: float | None) -> str:
    """``75`` -> ``1m 15s``."""
    if seconds is None:
        return "-"
    total = int(seconds)
    if total < 60:
        return f"{total}s"
    minutes, rest = divmod(total, 60)
    if minutes < 60:
        return f"{minutes}m {rest:02d}s"
    hours, minutes = divmod(minutes, 60)
    return f"{hours}h {minutes:02d}m"


def plural(count: int, one: str, many: str) -> str:
    return f"{count} {one if count == 1 else many}"


class Pane(VerticalScroll, can_focus=False):
    """Base of every mode."""

    @property
    def docscraper(self) -> DocscraperApp:
        return cast("DocscraperApp", self.app)

    def show_form_error(self, error: FormError) -> None:
        """Say what is wrong and put the cursor there."""
        self.notify(str(error), severity="error", markup=False)
        matches = self.query(f"#{error.field}")
        if matches:
            matches.first().focus()

    def value(self, selector: str) -> str:
        return self.query_one(selector, Input).value


class Field(Vertical):
    """A label on top of one widget, with an optional hint."""

    def __init__(self, label: str, *children: Widget, id: str | None = None):
        super().__init__(Label(label, classes="field-label"), *children, id=id)


class ConfirmScreen(ModalScreen[bool]):
    """Yes/no question. Escape means no."""

    BINDINGS = [("escape", "dismiss(False)", "Volver")]

    def __init__(self, question: str, detail: str, yes: str, no: str = "Volver") -> None:
        super().__init__()
        self._texts = (question, detail, yes, no)

    def compose(self) -> ComposeResult:
        question, detail, yes, no = self._texts
        with Vertical(classes="dialog"):
            yield Label(Content(question), classes="dialog-title")
            yield Static(Content(detail))
            with Horizontal(classes="buttons"):
                yield Button(no, id="no")
                yield Button(yes, id="yes", variant="error")

    @on(Button.Pressed)
    def _answer(self, event: Button.Pressed) -> None:
        self.dismiss(event.button.id == "yes")


class RunTracker(Vertical):
    """Follows the run started from a form until it ends."""

    def __init__(self, id: str | None = None) -> None:
        super().__init__(id=id)
        self._job: Task | None = None

    def compose(self) -> ComposeResult:
        yield Label("", classes="tracker-title")
        yield ProgressBar(show_eta=False)
        yield Static("", classes="tracker-info")
        with Horizontal(classes="buttons"):
            yield Button("Cancelar", classes="tracker-cancel", variant="error")
            yield Button("Ver en Corridas", classes="tracker-open")

    def on_mount(self) -> None:
        self.display = False

    def follow(self, task: Task) -> None:
        self._job = task
        self.display = True
        self.query_one(".tracker-title", Label).update(Content(task.title))
        self.query_one(ProgressBar).update(total=None, progress=0)
        self._info("Descubriendo páginas...")
        self.query_one(".tracker-cancel").display = True
        self.query_one(".tracker-open").display = False
        self.call_after_refresh(self.scroll_visible)
        self._watch(task)

    def _info(self, text: str) -> None:
        self.query_one(".tracker-info", Static).update(Content(text))

    @work(exclusive=True)
    async def _watch(self, task: Task) -> None:
        app = cast("DocscraperApp", self.app)
        while await self._refresh(app, task):
            await asyncio.sleep(POLL_SECONDS)
        self.query_one(".tracker-cancel").display = False

    async def _refresh(self, app: DocscraperApp, task: Task) -> bool:
        """Update the texts; return whether there is more to follow."""
        # Read the state first: if the command has already ended, whatever
        # the store says next is final.
        state = task.state
        bar = self.query_one(ProgressBar)
        run_ids = task.run_ids
        if not run_ids:
            if state is TaskState.RUNNING:
                if task.cancel_requested is not None:
                    self._info("Cancelando...")
                return True
            bar.update(total=1, progress=0)
            self._info("Cancelada." if state is TaskState.CANCELLED else f"✗ {task.error_text()}")
            return False
        self.query_one(".tracker-open").display = True
        try:
            detail = await asyncio.to_thread(
                data.run_detail, app.db_path, app.output_dir, run_ids[-1]
            )
        except sqlite3.Error:
            return True
        if detail is None:
            return state is TaskState.RUNNING
        progress = detail.progress
        metrics = progress.progress
        if metrics.total_pages:
            bar.update(total=metrics.total_pages, progress=metrics.processed_pages)
        counts = f"{metrics.processed_pages}/{metrics.total_pages} páginas"
        if progress.counts.failed:
            counts += f" · {plural(progress.counts.failed, 'fallo', 'fallos')}"
        active = progress.status in {RunStatus.QUEUED.value, RunStatus.RUNNING.value}
        if active and state is TaskState.FAILED:
            self._info(f"✗ {task.error_text()}")
            return False
        if active:
            if task.cancel_requested is not None:
                self._info(f"Cancelando... {counts}")
            else:
                speed = f"{metrics.speed_pages_per_sec:.1f} pág/s"
                left = (
                    f" · faltan {format_seconds(metrics.eta_seconds)}"
                    if metrics.eta_seconds is not None
                    else ""
                )
                self._info(f"{counts} · {speed}{left}")
            return True
        label = data.status_label(RunStatus(progress.status), progress.counts.scraped)
        self._info(f"{label.capitalize()} · {counts} en {format_seconds(metrics.elapsed_seconds)}")
        # Deduplication and summaries are written after the last page.
        return state is TaskState.RUNNING

    @on(Button.Pressed, ".tracker-cancel")
    def _cancel(self) -> None:
        if self._job is not None:
            cast("DocscraperApp", self.app).cancel_task(self._job)

    @on(Button.Pressed, ".tracker-open")
    def _open(self) -> None:
        if self._job is not None and self._job.run_ids:
            cast("DocscraperApp", self.app).show_run(self._job.run_ids[-1])


__all__ = ["ConfirmScreen", "Field", "Pane", "RunTracker", "format_seconds", "plural"]
