"""Health endpoints for the docscraper API (Phase 20, Fase 43).

* ``GET /health`` is a static liveness probe: returns the docscraper
  version and a fixed ``"ok": true``. Wired with ``const=True`` so
  Robyn pre-renders the response.
* ``GET /ready`` is a dynamic readiness probe: it pings the SQLite
  store and returns the current page + running-job counts. A failure
  (DB missing, table missing) yields 503.

Both routes are public (exempt from auth) and registered on the
``infra`` SubRouter.
"""

from __future__ import annotations

import logging
import platform
import sys

import robyn
from robyn import Response, Robyn

from docscraper import __version__
from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.core.config import Settings

logger = logging.getLogger("docscraper.api.health")


def install(app: Robyn, settings: Settings) -> None:
    """Install ``/health`` and ``/ready`` on ``app``."""

    infra, include_infra = make_router(app, prefix="/")

    @infra.get(
        "/health", const=True, openapi_tags=["infra"], openapi_name="health", status_code=200
    )  # type: ignore[untyped-decorator]
    def _health() -> dict[str, object]:
        return {
            "ok": True,
            "service": "docscraper",
            "version": __version__,
            "python": sys.version.split(" ")[0],
            "platform": platform.platform(),
            "robyn": getattr(robyn, "__version__", "unknown"),
        }

    @infra.get("/ready", openapi_tags=["infra"], openapi_name="ready", status_code=200)  # type: ignore[untyped-decorator]
    def _ready() -> dict[str, object] | Response:
        try:
            with open_store(settings) as store:
                pages = store.fetchone("SELECT COUNT(*) c FROM pages")
                running = store.fetchone("SELECT COUNT(*) c FROM jobs WHERE status = 'running'")
                queued = store.fetchone("SELECT COUNT(*) c FROM jobs WHERE status = 'queued'")
        except Exception as exc:
            logger.warning("readiness probe failed: %s", exc)
            return Response(
                status_code=503,
                body='{"ok": false, "status": 503, "detail": "database not ready"}',
                headers={"content-type": "application/json"},
            )
        return {
            "ok": True,
            "status": 200,
            "pages": int(pages["c"] if pages else 0),
            "running_jobs": int(running["c"] if running else 0),
            "queued_jobs": int(queued["c"] if queued else 0),
        }

    @infra.get(
        "/v1/service/load",
        openapi_tags=["infra"],
        openapi_name="service_load",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _service_load() -> dict[str, object] | Response:
        try:
            with open_store(settings) as store:
                pages_total = store.fetchone("SELECT COUNT(*) c FROM pages")
                pages_scraped = store.fetchone(
                    "SELECT COUNT(*) c FROM pages WHERE status = 'scraped'"
                )
                pages_converted = store.fetchone(
                    "SELECT COUNT(*) c FROM pages WHERE markdown_path IS NOT NULL"
                )
                pages_failed = store.fetchone(
                    "SELECT COUNT(*) c FROM pages WHERE status = 'failed'"
                )

                jobs_running = store.fetchone(
                    "SELECT COUNT(*) c FROM jobs WHERE status = 'running'"
                )
                jobs_queued = store.fetchone("SELECT COUNT(*) c FROM jobs WHERE status = 'queued'")
                jobs_failed = store.fetchone("SELECT COUNT(*) c FROM jobs WHERE status = 'failed'")
                jobs_succeeded = store.fetchone(
                    "SELECT COUNT(*) c FROM jobs WHERE status = 'succeeded'"
                )

                runs_running = store.fetchone(
                    "SELECT COUNT(*) c FROM runs WHERE status = 'running'"
                )
                runs_total = store.fetchone("SELECT COUNT(*) c FROM runs")
        except Exception as exc:
            logger.warning("service load probe failed: %s", exc)
            return Response(
                status_code=503,
                body='{"ok": false, "status": 503, "detail": "database not ready"}',
                headers={"content-type": "application/json"},
            )
        return {
            "ok": True,
            "status": 200,
            "service": "docscraper",
            "version": __version__,
            "runs": {
                "total": int(runs_total["c"] if runs_total else 0),
                "running": int(runs_running["c"] if runs_running else 0),
            },
            "jobs": {
                "queued": int(jobs_queued["c"] if jobs_queued else 0),
                "running": int(jobs_running["c"] if jobs_running else 0),
                "succeeded": int(jobs_succeeded["c"] if jobs_succeeded else 0),
                "failed": int(jobs_failed["c"] if jobs_failed else 0),
            },
            "pages": {
                "total": int(pages_total["c"] if pages_total else 0),
                "scraped": int(pages_scraped["c"] if pages_scraped else 0),
                "converted": int(pages_converted["c"] if pages_converted else 0),
                "failed": int(pages_failed["c"] if pages_failed else 0),
            },
        }

    include_infra()


__all__ = ["install"]
