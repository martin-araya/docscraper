"""Terminal app for docscraper."""

from __future__ import annotations


def run_tui() -> None:
    """Open the app in the right directory and block until it closes."""
    import logging
    import os
    import tempfile
    from pathlib import Path

    from docscraper.core import load_settings, reset_settings_cache
    from docscraper.crawl.recorder import reconcile_crawls
    from docscraper.tui.app import DocscraperApp
    from docscraper.tui.data import open_store
    from docscraper.tui.workspace import choose_workspace

    origin = Path.cwd()
    workspace = choose_workspace(origin, Path.home())
    workspace.mkdir(parents=True, exist_ok=True)
    os.chdir(workspace)
    reset_settings_cache()
    settings = load_settings()
    settings.ensure_paths()

    # The app owns the terminal: log lines on stderr would corrupt it.
    root = logging.getLogger()
    for handler in list(root.handlers):
        root.removeHandler(handler)
    root.addHandler(logging.FileHandler(settings.data_dir / "tui.log", encoding="utf-8"))

    with open_store(settings.db_path) as store:
        reconcile_crawls(store)

    with tempfile.TemporaryDirectory(prefix="docscraper-tui-") as scratch:
        app = DocscraperApp(settings, scratch=Path(scratch), origin=origin)
        try:
            app.run()
        finally:
            app.manager.shutdown()


__all__ = ["run_tui"]
