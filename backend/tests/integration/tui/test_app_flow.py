"""Drive the app the way a person would, with real child processes."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from textual.widgets import Button, Checkbox, DataTable, Input, OptionList, Select, Static, TextArea

from docscraper.tui import data
from docscraper.tui.app import MODES, DocscraperApp
from docscraper.tui.panes.corpus import ExportScreen
from docscraper.tui.tasks import TaskState
from docscraper.tui.widgets import ConfirmScreen

SHOTS = os.environ.get("DOCSCRAPER_TUI_SHOTS")


def text(app: DocscraperApp, selector: str) -> str:
    return str(app.screen_stack[0].query_one(selector, Static).content)


def shot(app: DocscraperApp, name: str) -> None:
    if SHOTS:
        app.save_screenshot(str(Path(SHOTS) / f"{name}.svg"))


def press(app: DocscraperApp, selector: str) -> None:
    app.screen.query_one(selector, Button).press()


@pytest.mark.parametrize("size", [(80, 24), (140, 40)])
async def test_keys_switch_modes(app: DocscraperApp, size: tuple[int, int]) -> None:
    async with app.run_test(size=size) as pilot:
        for number, (mode, _label) in enumerate(MODES, start=1):
            await pilot.press("escape", str(number))
            assert app.query_one("#modes").current == mode  # type: ignore[attr-defined]
        await pilot.press("1", "enter")
        assert app.focused is app.query_one("#url")
        # Digits typed in a field are text, not shortcuts.
        await pilot.press("4")
        assert app.query_one("#url", Input).value == "4"
        assert app.query_one("#modes").current == "crawl"  # type: ignore[attr-defined]


async def test_invalid_url_starts_nothing(app: DocscraperApp) -> None:
    async with app.run_test(size=(120, 40)) as pilot:
        for bad in ("", "react"):
            app.query_one("#url", Input).value = bad
            press(app, "#start")
            await pilot.pause()
            assert app.focused is app.query_one("#url")
        assert app.manager.tasks == []


@pytest.mark.parametrize("site", [0.15], indirect=True)
async def test_discover_crawl_read_validate_export(
    app: DocscraperApp, site: str, until, tmp_path: Path
) -> None:
    async with app.run_test(size=(120, 40)) as pilot:
        app.query_one("#url", Input).value = site
        app.query_one("#folder", Input).value = "demo"
        press(app, "#discover")
        await until(pilot, lambda: "encontradas" in text(app, "#preview"))
        assert "✓ 31 páginas encontradas" in text(app, "#preview")
        assert not (tmp_path / "out" / "demo").exists()
        shot(app, "crawl-preview")

        press(app, "#start")
        info = "#crawl .tracker-info"
        await until(pilot, lambda: "pág/s" in text(app, info))
        shot(app, "crawl-running")
        crawl = app.manager.tasks[-1]
        assert "--discovered-list" in crawl.process.args  # type: ignore[operator]
        await until(pilot, lambda: "Con fallos" in text(app, info))
        assert "31/31 páginas · 1 fallo" in text(app, info)
        shot(app, "crawl-done")

        app.query_one("#crawl .tracker-open", Button).press()
        await until(pilot, lambda: "31 de 31" in text(app, "#run-progress"))
        assert app.query_one("#run-errors", DataTable).row_count == 1
        shot(app, "runs")

        await pilot.press("escape", "6")
        pages = app.query_one("#pages", OptionList)
        await until(pilot, lambda: pages.option_count == 30)
        pages.focus()
        await pilot.press("down", "down")
        await until(pilot, lambda: app.query("#markdown MarkdownH1"))
        assert "[...slug]" in str(pages.get_option_at_index(0).prompt)
        shot(app, "corpus")

        press(app, "#validate")
        await until(pilot, lambda: "Validación:" in text(app, "#corpus-status"))

        press(app, "#export")
        await until(pilot, lambda: isinstance(app.screen, ExportScreen))
        app.screen.query_one("#target", Select).value = "obsidian"
        vault = tmp_path / "vault"
        (vault / ".obsidian").mkdir(parents=True)
        await pilot.pause()
        app.screen.query_one("#vault", Input).value = str(vault)
        shot(app, "export")
        press(app, "#do-export")
        await until(pilot, lambda: "Exportadas" in text(app, "#corpus-status"))
        assert len(list(vault.rglob("*.md"))) >= 30


async def test_web_scan_leaves_one_file_and_opens_it(
    app: DocscraperApp, site: str, until, tmp_path: Path
) -> None:
    async with app.run_test(size=(80, 24)) as pilot:
        await pilot.press("escape", "2")
        press(app, "#web-start")
        await pilot.pause()
        assert app.focused is app.query_one("#web-url")
        assert app.manager.tasks == []
        assert not app.query_one("#web-actions").display
        shot(app, "web-form")

        app.query_one("#web-url", Input).value = site
        app.query_one("#web-name", Input).value = "demo.md"
        press(app, "#web-start")
        await until(pilot, lambda: "un solo archivo" in text(app, "#web-result"))
        target = tmp_path / "out" / "web" / "demo.md"
        assert str(target) in text(app, "#web-result")
        assert "30 páginas en un solo archivo" in text(app, "#web-result")
        assert "1 página no se pudo leer" in text(app, "#web-result")
        await until(
            pilot,
            lambda: (
                "30/31" in text(app, "#web .tracker-info")
                or "31/31" in text(app, "#web .tracker-info")
            ),
        )
        await pilot.pause(0.3)
        shot(app, "web-done")
        assert [p for p in (tmp_path / "out").rglob("*") if p.is_file()] == [target]

        press(app, "#web-read")
        await until(pilot, lambda: app.query("#markdown MarkdownH1"))
        assert app.query_one("#modes").current == "corpus"  # type: ignore[attr-defined]
        assert "Cada archivo es un sitio completo" in text(app, "#corpus-status")
        await pilot.pause(0.5)
        shot(app, "web-read")

        # Scan one page into another file and open it from the same reader.
        await pilot.press("escape", "2")
        app.query_one("#web-scope", Select).value = "page"
        app.query_one("#web-name", Input).value = "una"
        await pilot.pause()
        assert app.query_one("#web-limit").disabled
        press(app, "#web-start")
        await until(pilot, lambda: "✓ 1 página en" in text(app, "#web-result"))
        press(app, "#web-read")
        pages = app.query_one("#pages", OptionList)
        await until(pilot, lambda: pages.option_count == 2 and pages.highlighted == 1)


@pytest.mark.parametrize("site", [0.5], indirect=True)
async def test_web_scan_can_be_cancelled(
    app: DocscraperApp, site: str, until, tmp_path: Path
) -> None:
    async with app.run_test(size=(80, 24)) as pilot:
        await pilot.press("escape", "2")
        app.query_one("#web-url", Input).value = site
        press(app, "#web-start")
        await until(pilot, lambda: "Descubriendo" in text(app, "#web .tracker-info"))
        app.query_one("#web .tracker-cancel", Button).press()
        await until(pilot, lambda: "cancelado" in text(app, "#web-result"))
        assert not list((tmp_path / "out").rglob("*.md"))
        app.query_one("#web-url", Input).value = f"{site}p3"
        press(app, "#web-start")
        await until(pilot, lambda: "No se pudo abrir" in text(app, "#web .tracker-info"))
        assert text(app, "#web-result") == ""


@pytest.mark.parametrize("site", [0.5], indirect=True)
async def test_cancel_and_quit(app: DocscraperApp, site: str, until) -> None:
    async with app.run_test(size=(120, 40)) as pilot:
        listing = "\n".join(f"{site}p{i}" for i in range(30))
        await pilot.press("escape", "3")
        app.query_one("#urls", TextArea).text = listing
        app.query_one("#links-concurrency", Input).value = "1"
        press(app, "#links-start")
        await until(pilot, lambda: app.manager.tasks and app.manager.tasks[0].run_ids)

        await pilot.press("escape", "5")
        await until(pilot, lambda: app.query_one("#run-list", DataTable).row_count == 1)
        await until(pilot, lambda: app.query_one("#cancel-run").display)
        app.query_one("#run-list").focus()
        await pilot.press("c")
        await until(pilot, lambda: isinstance(app.screen, ConfirmScreen))
        press(app, "#yes")
        await until(pilot, lambda: not app.manager.running())
        assert app.manager.tasks[0].state is TaskState.CANCELLED
        assert data.list_runs(app.db_path)[0].status == "cancelada"

        await pilot.press("escape", "3")
        press(app, "#links-start")
        await until(pilot, lambda: len(app.manager.running()) == 1)
        await pilot.press("escape", "q")
        await until(pilot, lambda: isinstance(app.screen, ConfirmScreen))
        shot(app, "quit")
        press(app, "#no")
        await pilot.pause()
        assert app.manager.running()
        await pilot.press("q")
        await until(pilot, lambda: isinstance(app.screen, ConfirmScreen))
        press(app, "#yes")
    app.manager.shutdown()
    assert not app.manager.running()


async def test_cancel_while_discovering(app: DocscraperApp, site: str, until) -> None:
    async with app.run_test(size=(120, 40)) as pilot:
        app.query_one("#url", Input).value = site
        press(app, "#start")
        await pilot.pause(1.0)
        assert app.manager.tasks[0].run_ids == []
        press(app, "#crawl .tracker-cancel")
        await until(pilot, lambda: "Cancelada" in text(app, "#crawl .tracker-info"))


async def test_pipeline_runs_and_retires_workers(
    app: DocscraperApp, site: str, until, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    sites = tmp_path / "configs" / "sites"
    sites.mkdir(parents=True)
    (sites / "demo.yaml").write_text(
        f"tech: demo\nname: Demo\nbase_url: {site}\nstart_urls: ['{site}']\n"
        "discoverers: [seeds]\nmax_pages: 3\n"
    )
    monkeypatch.chdir(tmp_path)
    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.press("escape", "4")
        press(app, "#pipe-start")
        await pilot.pause()
        assert app.manager.tasks == []
        app.query_one("#pipe-tech", Select).value = "demo"
        app.query_one("#pipe-version", Input).value = "1.0"
        app.query_one("#force", Checkbox).value = True
        press(app, "#pipe-start")
        info = "#pipeline .tracker-info"
        await until(pilot, lambda: "Completada" in text(app, info), 40)
        await until(pilot, lambda: not app.manager.running(), 20)
        assert {t.kind for t in app.manager.tasks} == {"pipeline", "worker"}


async def test_api_and_workers(app: DocscraperApp, until) -> None:
    import socket

    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]

    def listening() -> bool:
        with socket.socket() as client:
            return client.connect_ex(("127.0.0.1", port)) == 0

    async with app.run_test(size=(120, 40)) as pilot:
        await pilot.press("escape", "7")
        app.query_one("#api-port", Input).value = str(port)
        press(app, "#api-start")
        await until(pilot, listening)
        press(app, "#worker-add")
        await until(pilot, lambda: "1 worker en marcha" in text(app, "#worker-status"))
        shot(app, "system")
        press(app, "#api-stop")
        press(app, "#worker-stop")
        await until(pilot, lambda: not app.manager.running(), 20)
        assert not listening()
        await until(pilot, lambda: text(app, "#api-status") == "Detenida")


async def test_closing_during_a_refresh_is_clean(
    app: DocscraperApp, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Without pauses there is always a refresh under way when it closes.
    monkeypatch.setattr("docscraper.tui.app.POLL_SECONDS", 0)
    async with app.run_test() as pilot:
        await pilot.press("5")
