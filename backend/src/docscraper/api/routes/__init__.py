"""Route registration for the docscraper API (Phase 20-24, 38, 43).

Each resource has its own ``install(app, settings)`` function.
``app.py`` calls them in a deterministic order.
"""

from __future__ import annotations

from robyn import Robyn

from docscraper.core.config import Settings


def install(app: Robyn, settings: Settings) -> None:
    """Install all route modules on ``app``.

    Order matters for OpenAPI: routes are registered in the order
    they appear here.
    """
    from docscraper.api.routes import (
        _dev_seed,
        adhoc,
        audit,
        auth,
        corpus,
        crawl,
        diff,
        errors,
        events,
        export,
        export_targets,
        health,
        meta,
        notion_zip,
        pages,
        quality,
        runs,
    )

    health.install(app, settings)
    auth.install(app, settings)
    runs.install(app, settings)
    adhoc.install(app, settings)
    crawl.install(app, settings)

    events.install(app, settings)
    corpus.install(app, settings)
    notion_zip.install(app, settings)
    export_targets.install(app, settings)
    export.install(app, settings)
    pages.install(app, settings)
    diff.install(app, settings)
    quality.install(app, settings)
    errors.install(app, settings)
    audit.install(app, settings)
    meta.install(app, settings)
    # Dev seed endpoints (Fase 46): triple guard, no-op in production.
    _dev_seed.install(app, settings)


__all__ = ["install"]
