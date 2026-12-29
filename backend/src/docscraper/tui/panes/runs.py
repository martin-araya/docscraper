"""Mode 4: history and live detail of every run."""

from __future__ import annotations

import asyncio
import sqlite3
from pathlib import Path

from rich.text import Text
from textual import on, work
from textual.app import ComposeResult
from textual.containers import Horizontal, VerticalScroll
from textual.content import Content
from textual.widgets import Button, DataTable, Label, Log, Static, TabbedContent, TabPane

from docscraper.tui import data
from docscraper.tui.widgets import POLL_SECONDS, ConfirmScreen, Pane, format_seconds, plural

_STYLES = {
    "en curso": "bold cyan",
    "en cola": "cyan",
    "completada": "green",
    "con fallos": "yellow",
    "fallida": "red",
    "cancelada": "dim",
}


class RunsPane(Pane):
    """Table on top, progress/errors/log of the highlighted run below."""

    BINDINGS = [("c", "cancel_run", "Cancelar corrida")]

    def __init__(self, id: str) -> None:
        super().__init__(id=id)
        self._rows: dict[str, data.RunRow] = {}
        self._wanted: str | None = None
        self._failures: list[tuple[str, str]] | None = None
        self._log: tuple[Path, int] | None = None

    def compose(self) -> ComposeResult:
        with Horizontal(classes="toolbar"):
            yield Label("Corridas", classes="pane-title")
            yield Button("Cancelar corrida", id="cancel-run", variant="error")
        yield Static("Todavía no hay corridas. Empieza en Rastrear (1).", id="runs-empty")
        yield DataTable(id="run-list", cursor_type="row", zebra_stripes=True)
        with TabbedContent(id="run-tabs"):
            with TabPane("Progreso", id="tab-progress"), VerticalScroll():
                yield Static("", id="run-progress")
            with TabPane("Errores", id="tab-errors"):
                yield DataTable(id="run-errors", cursor_type="row")
            with TabPane("Registro", id="tab-log"):
                yield Log(id="run-log", max_lines=5000)

    def on_mount(self) -> None:
        table = self.query_one("#run-list", DataTable)
        for label, key in (
            ("Inicio", "started"),
            ("Tipo", "kind"),
            ("Estado", "status"),
            ("Páginas", "pages"),
            ("Fallos", "failed"),
            ("Tiempo", "time"),
            ("Qué", "title"),
        ):
            table.add_column(label, key=key)
        self.query_one("#run-errors", DataTable).add_columns("Error", "URL")
        self.query_one("#cancel-run").display = False
        self._poll()

    @property
    def selected(self) -> str | None:
        table = self.query_one("#run-list", DataTable)
        if not table.row_count:
            return None
        return table.coordinate_to_cell_key(table.cursor_coordinate).row_key.value

    def select(self, run_id: str) -> None:
        """Highlight ``run_id`` now or as soon as it is listed."""
        self._wanted = run_id
        self._move_to_wanted()

    def _move_to_wanted(self) -> None:
        if self._wanted in self._rows:
            table = self.query_one("#run-list", DataTable)
            table.move_cursor(row=table.get_row_index(self._wanted))
            self._wanted = None

    @work
    async def _poll(self) -> None:
        while True:
            if self.display:
                try:
                    await self._refresh()
                except sqlite3.Error as error:
                    self.log.warning(f"runs: {error}")
            await asyncio.sleep(POLL_SECONDS)

    async def _refresh(self) -> None:
        app = self.docscraper
        rows = await asyncio.to_thread(data.list_runs, app.db_path)
        self._update_table(rows)
        run_id = self.selected
        if run_id is None:
            return
        detail = await asyncio.to_thread(data.run_detail, app.db_path, app.output_dir, run_id)
        # The cursor may have moved while the query was running.
        if detail is not None and run_id == self.selected:
            self._show_detail(detail)

    def _update_table(self, rows: list[data.RunRow]) -> None:
        table = self.query_one("#run-list", DataTable)
        self.query_one("#runs-empty").display = not rows
        table.display = bool(rows)
        self.query_one("#run-tabs").display = bool(rows)
        ids = [row.id for row in rows]
        if ids != list(self._rows):
            keep = self.selected
            table.clear()
            for row in rows:
                table.add_row(*_cells(row), key=row.id)
            if keep in ids:
                table.move_cursor(row=ids.index(str(keep)))
        else:
            for row in rows:
                if row != self._rows[row.id]:
                    for column, cell in zip(table.columns, _cells(row), strict=True):
                        table.update_cell(row.id, column, cell, update_width=True)
        self._rows = {row.id: row for row in rows}
        self._move_to_wanted()
        current = self._rows.get(self.selected or "")
        self.query_one("#cancel-run").display = current is not None and current.active

    def _show_detail(self, detail: data.RunDetail) -> None:
        self.query_one("#run-progress", Static).update(Content(_progress_text(detail)))
        if detail.failures != self._failures:
            self._failures = detail.failures
            errors = self.query_one("#run-errors", DataTable)
            errors.clear()
            for url, error in detail.failures:
                errors.add_row(Text(error), Text(url))
            tab = self.query_one(TabbedContent).get_tab("tab-errors")
            tab.label = Content(
                f"Errores ({len(detail.failures)})" if detail.failures else "Errores"
            )
        self._follow_log(detail.log_path)

    def _follow_log(self, path: Path) -> None:
        """Append what is new in the log, or start over on another file."""
        log = self.query_one("#run-log", Log)
        try:
            size = path.stat().st_size
        except OSError:
            log.clear()
            log.write_line("Esta corrida no tiene archivo de registro.")
            self._log = None
            return
        if self._log is None or self._log[0] != path or size < self._log[1]:
            log.clear()
            log.write(data.tail(path))
        elif size > self._log[1]:
            log.write(_read_from(path, self._log[1]))
        self._log = (path, size)

    @on(DataTable.RowHighlighted, "#run-list")
    @work(exclusive=True, group="detail")
    async def _highlighted(self) -> None:
        run_id = self.selected
        current = self._rows.get(run_id or "")
        self.query_one("#cancel-run").display = current is not None and current.active
        if run_id is None:
            return
        app = self.docscraper
        detail = await asyncio.to_thread(data.run_detail, app.db_path, app.output_dir, run_id)
        if detail is not None and run_id == self.selected:
            self._show_detail(detail)

    @on(Button.Pressed, "#cancel-run")
    def action_cancel_run(self) -> None:
        row = self._rows.get(self.selected or "")
        if row is None or not row.active:
            return

        def answer(yes: bool | None) -> None:
            if yes:
                self.docscraper.cancel_run(row.id)

        self.app.push_screen(
            ConfirmScreen(
                "¿Cancelar esta corrida?",
                f"{row.title}\nLo que ya se descargó se conserva.",
                "Cancelar corrida",
            ),
            answer,
        )


def _read_from(path: Path, offset: int) -> str:
    with open(path, "rb") as handle:
        handle.seek(offset)
        return handle.read().decode("utf-8", errors="replace")


def _cells(row: data.RunRow) -> list[Text]:
    return [
        Text(row.started.astimezone().strftime("%d/%m %H:%M")),
        Text(row.kind),
        Text(row.status, style=_STYLES.get(row.status, "")),
        Text(f"{row.done}/{row.total}", justify="right"),
        Text(str(row.failed or "-"), style="red" if row.failed else "dim", justify="right"),
        Text(format_seconds(row.seconds), justify="right"),
        Text(row.title),
    ]


def _progress_text(detail: data.RunDetail) -> str:
    progress = detail.progress
    metrics = progress.progress
    lines = [
        detail.row_title,
        "",
        f"Páginas      {metrics.processed_pages} de {metrics.total_pages} ({metrics.percent:.0f}%)",
        f"Convertidas  {progress.counts.converted}",
        f"Fallidas     {progress.counts.failed}",
        f"Velocidad    {metrics.speed_pages_per_sec:.1f} pág/s",
        f"Tiempo       {format_seconds(metrics.elapsed_seconds)}",
    ]
    if metrics.eta_seconds is not None:
        lines.append(f"Falta        {format_seconds(metrics.eta_seconds)}")
    if progress.active_tasks:
        lines += ["", plural(len(progress.active_tasks), "tarea activa", "tareas activas")]
        lines += [f"  {t.kind:<14} {t.url or ''}" for t in progress.active_tasks]
    if progress.recent_activity:
        lines += ["", "Últimas páginas"]
        lines += [
            f"  {'✗' if item.status == 'failed' else '✓'} {item.url}"
            for item in progress.recent_activity
        ]
    lines += ["", f"ID           {progress.run_id}", f"Registro     {detail.log_path}"]
    return "\n".join(lines)


__all__ = ["RunsPane"]
