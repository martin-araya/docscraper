"""The docscraper terminal app."""

from __future__ import annotations

import asyncio
import sqlite3
from pathlib import Path

from textual import on, work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.content import Content
from textual.theme import Theme
from textual.widgets import ContentSwitcher, Footer, Label, OptionList, Static
from textual.widgets.option_list import Option

from docscraper import __version__
from docscraper.core.config import Settings
from docscraper.tui import data
from docscraper.tui.panes.corpus import CorpusPane
from docscraper.tui.panes.crawl import CrawlPane
from docscraper.tui.panes.links import LinksPane
from docscraper.tui.panes.pipeline import PipelinePane
from docscraper.tui.panes.runs import RunsPane
from docscraper.tui.panes.system import SystemPane
from docscraper.tui.panes.web import WebPane
from docscraper.tui.tasks import Task, TaskManager
from docscraper.tui.widgets import POLL_SECONDS, ConfirmScreen, plural

MODES: tuple[tuple[str, str], ...] = (
    ("crawl", "Rastrear"),
    ("web", "Web a .md"),
    ("links", "Lista URLs"),
    ("pipeline", "Pipeline"),
    ("runs", "Corridas"),
    ("corpus", "Corpus"),
    ("system", "Sistema"),
)

_THEME = Theme(
    name="docscraper",
    primary="#4fb3bf",
    secondary="#7aa2c4",
    accent="#e0a458",
    success="#7fb069",
    warning="#e0a458",
    error="#d1605e",
    foreground="#d8dee4",
    background="#12171c",
    surface="#192027",
    panel="#222b34",
    dark=True,
)


class DocscraperApp(App[None]):
    """Seven modes over the docscraper commands."""

    CSS_PATH = "app.tcss"
    TITLE = "docscraper"
    ENABLE_COMMAND_PALETTE = False
    HORIZONTAL_BREAKPOINTS = [(0, "-narrow"), (100, "-wide")]
    BINDINGS = [
        *(
            Binding(str(number), f"mode('{mode}')", label, show=False)
            for number, (mode, label) in enumerate(MODES, start=1)
        ),
        Binding("escape", "focus_menu", "Menú (1-7)"),
        Binding("question_mark", "toggle_help", "Ayuda", key_display="?"),
        Binding("q", "quit", "Salir"),
        Binding("ctrl+q", "quit", "Salir", show=False, priority=True),
    ]

    def __init__(self, settings: Settings, *, scratch: Path, origin: Path) -> None:
        super().__init__()
        self.settings = settings
        self.scratch = scratch
        self.origin = origin
        self.db_path = settings.db_path.absolute()
        self.output_dir = settings.output_dir.absolute()
        self.manager = TaskManager(self.db_path, scratch)
        self._automatic_workers: list[Task] = []
        self.register_theme(_THEME)
        self.theme = "docscraper"

    def compose(self) -> ComposeResult:
        with Horizontal(id="main"):
            with Vertical(id="sidebar"):
                yield Label(f"docscraper\n[dim]{__version__}[/dim]", id="brand")
                yield OptionList(
                    *(
                        Option(Content(f"{number}  {label}"), id=mode)
                        for number, (mode, label) in enumerate(MODES, start=1)
                    ),
                    id="menu",
                )
            with ContentSwitcher(initial="crawl", id="modes"):
                yield CrawlPane(id="crawl")
                yield WebPane(id="web")
                yield LinksPane(id="links")
                yield PipelinePane(id="pipeline")
                yield RunsPane(id="runs")
                yield CorpusPane(id="corpus")
                yield SystemPane(id="system")
        yield Static("", id="activity")
        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#menu").focus()
        self._watch_tasks()

    # -- navigation -----------------------------------------------------

    def action_mode(self, mode: str) -> None:
        menu = self.query_one("#menu", OptionList)
        menu.highlighted = menu.get_option_index(mode)
        self.query_one("#modes", ContentSwitcher).current = mode

    def action_focus_menu(self) -> None:
        self.query_one("#menu").focus()

    def action_toggle_help(self) -> None:
        if self.screen.query("HelpPanel"):
            self.action_hide_help_panel()
        else:
            self.action_show_help_panel()

    @on(OptionList.OptionHighlighted, "#menu")
    def _menu_moved(self, event: OptionList.OptionHighlighted) -> None:
        self.query_one("#modes", ContentSwitcher).current = event.option_id

    @on(OptionList.OptionSelected, "#menu")
    def _menu_chosen(self) -> None:
        """Enter moves into the mode, to its first control."""
        self.screen.focus_next()

    def show_run(self, run_id: str) -> None:
        self.action_mode("runs")
        pane = self.query_one(RunsPane)
        pane.select(run_id)
        pane.query_one("#run-list").focus()

    def show_file(self, path: Path) -> None:
        """Open a Markdown file of the output folder in the reader."""
        self.action_mode("corpus")
        pane = self.query_one(CorpusPane)
        pane.show_file(path)
        pane.query_one("#pages").focus()

    # -- tasks ----------------------------------------------------------

    def start_task(
        self,
        kind: str,
        title: str,
        args: list[str],
        *,
        service: bool = False,
        module: str = "docscraper",
    ) -> Task:
        task = self.manager.start(kind, title, args, service=service, module=module)
        self._show_activity()
        return task

    def busy(self) -> list[Task]:
        """Running commands, leaving services aside."""
        return [task for task in self.manager.running() if not task.service]

    @work(thread=True)
    def cancel_task(self, task: Task) -> None:
        if task.running:
            self.manager.cancel(task)
        else:
            # A pipeline outlives the command that queued it.
            self.manager.cancel_runs(task.run_ids)

    @work(thread=True)
    def cancel_run(self, run_id: str) -> None:
        task = self.manager.task_for_run(run_id)
        if task is not None and task.running:
            self.manager.cancel(task)
        else:
            self.manager.cancel_runs([run_id])

    def start_worker(self, *, automatic: bool) -> None:
        task = self.start_task("worker", "Worker", ["worker"], service=True)
        if automatic:
            self._automatic_workers.append(task)

    def ensure_workers(self, count: int) -> None:
        """Have at least ``count`` workers running."""
        for _ in range(count - len(self.manager.running("worker"))):
            self.start_worker(automatic=True)

    @work
    async def _watch_tasks(self) -> None:
        while True:
            self.manager.tick()
            self._show_activity()
            await self._retire_workers()
            await asyncio.sleep(POLL_SECONDS)

    async def _retire_workers(self) -> None:
        """Stop the workers started for a pipeline once it is done."""
        self._automatic_workers = [t for t in self._automatic_workers if t.running]
        if not self._automatic_workers or self.manager.running("pipeline"):
            return
        try:
            active = await asyncio.to_thread(data.has_active_pipeline, self.db_path)
        except sqlite3.Error:
            return
        if not active:
            for task in self._automatic_workers:
                self.manager.cancel(task)

    def _show_activity(self) -> None:
        busy = self.busy()
        services = len(self.manager.running()) - len(busy)
        parts = [f"● {task.title}" for task in busy[:2]]
        if len(busy) > 2:
            parts.append(f"y {len(busy) - 2} más")
        if services:
            parts.append(plural(services, "servicio en marcha", "servicios en marcha"))
        bar = self.query_one("#activity", Static)
        bar.set_class(bool(parts), "-busy")
        bar.update(Content("  ".join(parts) or "Sin tareas en curso"))

    # -- exit -----------------------------------------------------------

    async def _shutdown(self) -> None:
        # Textual removes the widgets before it stops the workers, and a
        # refresh in between would fail looking for them.
        self.workers.cancel_all()
        await super()._shutdown()

    async def action_quit(self) -> None:
        if isinstance(self.screen, ConfirmScreen):
            return
        running = self.manager.running()
        if not running:
            self.exit()
            return
        names = "\n".join(f"• {task.title}" for task in running[:8])

        kept = "Lo descargado se conserva."
        if any(task.kind == "web" for task in running):
            kept += " Un escaneo web a medias no deja archivo."

        def answer(yes: bool | None) -> None:
            if yes:
                self.exit()

        self.push_screen(
            ConfirmScreen(
                "Hay tareas en marcha",
                f"{names}\n\nSi sales, se detienen. {kept}",
                "Detener y salir",
            ),
            answer,
        )


__all__ = ["MODES", "DocscraperApp"]
