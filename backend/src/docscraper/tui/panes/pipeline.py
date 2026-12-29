"""Mode 3: run the staged pipeline for a configured technology."""

from __future__ import annotations

import asyncio

from textual import on, work
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.content import Content
from textual.widgets import Button, Checkbox, Input, Label, Select, SelectionList, Static

from docscraper.core.sites import load_site_configs
from docscraper.tui.commands import (
    DEFAULT_STAGES,
    STAGES,
    FormError,
    PipelineForm,
    check_slug,
    parse_count,
)
from docscraper.tui.tasks import Task, TaskState
from docscraper.tui.widgets import Field, Pane, RunTracker


class PipelinePane(Pane):
    """Technology, version and stages."""

    def compose(self) -> ComposeResult:
        sites = load_site_configs()
        yield Label("Pipeline por etapas", classes="pane-title")
        yield Static(
            "Usa la configuración afinada de cada tecnología. Se puede repetir sin "
            "volver a procesar lo que no cambió.",
            classes="hint",
        )
        if not sites:
            yield Static("No hay tecnologías configuradas en configs/sites.", classes="empty")
        with Horizontal(classes="row"):
            yield Field(
                "Tecnología",
                Select(
                    [(Content(f"{site.name} ({site.tech})"), site.tech) for site in sites],
                    prompt="Elige una",
                    id="pipe-tech",
                ),
            )
            yield Field("Versión", Input("latest", id="pipe-version"))
        with Horizontal(classes="row"):
            yield Field(
                "Etapas",
                SelectionList[str](
                    *((label, stage, stage in DEFAULT_STAGES) for label, stage in STAGES),
                    id="stages",
                ),
            )
            with Vertical():
                yield Field("Máx. páginas", Input(placeholder="todas", id="pipe-limit"))
                yield Field("Workers", Input("2", id="pipe-workers"))
                yield Checkbox("Reprocesar todo", id="force")
        with Horizontal(classes="buttons"):
            yield Button("Iniciar", id="pipe-start", variant="primary", disabled=not sites)
        yield RunTracker()

    @on(Button.Pressed, "#pipe-start")
    def _start(self) -> None:
        select = self.query_one("#pipe-tech", Select)
        try:
            if select.is_blank():
                raise FormError("pipe-tech", "Elige una tecnología.")
            chosen = set(self.query_one("#stages", SelectionList).selected)
            form = PipelineForm(
                tech=str(select.value),
                version=check_slug("pipe-version", "Versión", self.value("#pipe-version")),
                stages=tuple(stage for _label, stage in STAGES if stage in chosen),
                limit=parse_count(
                    "pipe-limit", "Máx. páginas", self.value("#pipe-limit"), optional=True
                ),
                force=self.query_one("#force", Checkbox).value,
            )
            workers = parse_count("pipe-workers", "Workers", self.value("#pipe-workers")) or 1
            args = form.start_args()
        except FormError as error:
            self.show_form_error(error)
            return
        task = self.docscraper.start_task("pipeline", f"{form.tech} {form.version}", args)
        self.query_one(RunTracker).follow(task)
        self._ensure_workers(task, workers)

    @work
    async def _ensure_workers(self, task: Task, count: int) -> None:
        """``run`` only queues the job: something has to process it."""
        while task.running:
            await asyncio.sleep(0.1)
        if task.state is TaskState.DONE:
            self.docscraper.ensure_workers(count)


__all__ = ["PipelinePane"]
