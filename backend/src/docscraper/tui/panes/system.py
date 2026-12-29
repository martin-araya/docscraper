"""Mode 6: configuration, API and workers."""

from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

from textual import on, work
from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.content import Content
from textual.widgets import Button, Input, Label, Static

from docscraper import __version__
from docscraper.core.sites import load_site_configs
from docscraper.tui.commands import FormError, parse_count
from docscraper.tui.tasks import TaskState
from docscraper.tui.widgets import POLL_SECONDS, Field, Pane, plural


def browser_installed() -> bool:
    """Whether Playwright has a Chromium to render JavaScript pages."""
    custom = os.environ.get("PLAYWRIGHT_BROWSERS_PATH")
    if custom:
        root = Path(custom)
    elif sys.platform == "darwin":
        root = Path.home() / "Library" / "Caches" / "ms-playwright"
    elif os.name == "nt":  # pragma: no cover
        root = Path(os.environ.get("LOCALAPPDATA", "")) / "ms-playwright"
    else:
        root = Path.home() / ".cache" / "ms-playwright"
    return any(root.glob("chromium*"))


class SystemPane(Pane):
    """Paths and long-lived services."""

    def compose(self) -> ComposeResult:
        port = str(self.docscraper.settings.api_port)
        yield Label("Sistema", classes="pane-title")
        yield Static("", id="paths")
        yield Label("API", classes="section-title")
        yield Static("", id="api-status", classes="hint")
        with Horizontal(classes="inline"):
            yield Field("Puerto", Input(port, id="api-port"))
            yield Button("Iniciar API", id="api-start", variant="primary")
            yield Button("Detener API", id="api-stop", variant="error")
        yield Label("Workers", classes="section-title")
        yield Static("", id="worker-status", classes="hint")
        with Horizontal(classes="buttons"):
            yield Button("Añadir worker", id="worker-add")
            yield Button("Detener workers", id="worker-stop", variant="error")
        yield Label("Navegador", classes="section-title")
        yield Static("", id="browser-status", classes="hint")
        with Horizontal(classes="buttons"):
            yield Button("Instalar navegador", id="browser-install")

    def on_mount(self) -> None:
        app = self.docscraper
        rows = (
            ("Versión", __version__),
            ("Carpeta de trabajo", Path.cwd()),
            ("Markdown", app.output_dir),
            ("Base de datos", app.db_path),
            ("Tecnologías", f"{len(load_site_configs())} configuradas"),
            ("Python", sys.version.split()[0]),
        )
        self.query_one("#paths", Static).update(
            Content("\n".join(f"{label:<20}{value}" for label, value in rows))
        )
        self._poll()

    @work
    async def _poll(self) -> None:
        while True:
            if self.display:
                self.refresh_status()
            await asyncio.sleep(POLL_SECONDS)

    def _text(self, selector: str, text: str) -> None:
        self.query_one(selector, Static).update(Content(text))

    def refresh_status(self) -> None:
        manager = self.docscraper.manager
        api = next((t for t in reversed(manager.tasks) if t.kind == "api"), None)
        running = api is not None and api.running
        if api is not None and running:
            self._text("#api-status", f"En marcha en {api.title} (documentación en /docs)")
        elif api is not None and api.state is TaskState.FAILED:
            self._text("#api-status", f"✗ {api.error_text()}")
        else:
            self._text("#api-status", "Detenida")
        self.query_one("#api-start").display = not running
        self.query_one("#api-stop").display = running

        workers = len(manager.running("worker"))
        self._text(
            "#worker-status",
            plural(workers, "worker en marcha", "workers en marcha")
            if workers
            else "Ninguno. Pipeline arranca los que necesita; añade uno si usas la API.",
        )
        self.query_one("#worker-stop").display = workers > 0

        install = next((t for t in reversed(manager.tasks) if t.kind == "browser"), None)
        installed = browser_installed()
        if install is not None and install.running:
            self._text("#browser-status", "Descargando Chromium...")
        elif install is not None and install.state is TaskState.FAILED:
            self._text("#browser-status", f"✗ {install.error_text()}")
        elif installed:
            self._text("#browser-status", "Chromium instalado")
        else:
            self._text("#browser-status", "Falta. Solo hace falta para sitios con JavaScript.")
        self.query_one("#browser-install").display = not (installed or manager.running("browser"))

    @on(Button.Pressed, "#api-start")
    def _start_api(self) -> None:
        try:
            port = parse_count("api-port", "Puerto", self.value("#api-port")) or 0
            if port > 65535:
                raise FormError("api-port", "Puerto: el máximo es 65535.")
        except FormError as error:
            self.show_form_error(error)
            return
        host = self.docscraper.settings.api_host
        args = ["serve", "--port", str(port)]
        self.docscraper.start_task("api", f"http://{host}:{port}", args, service=True)
        self.refresh_status()

    @on(Button.Pressed, "#api-stop")
    def _stop_api(self) -> None:
        self._stop("api")

    @on(Button.Pressed, "#worker-add")
    def _add_worker(self) -> None:
        self.docscraper.start_worker(automatic=False)
        self.refresh_status()

    @on(Button.Pressed, "#worker-stop")
    def _stop_workers(self) -> None:
        self._stop("worker")

    def _stop(self, kind: str) -> None:
        for task in self.docscraper.manager.running(kind):
            self.docscraper.cancel_task(task)

    @on(Button.Pressed, "#browser-install")
    def _install_browser(self) -> None:
        self.docscraper.start_task(
            "browser", "Instalar navegador", ["install", "chromium"], module="playwright"
        )
        self.refresh_status()


__all__ = ["SystemPane", "browser_installed"]
