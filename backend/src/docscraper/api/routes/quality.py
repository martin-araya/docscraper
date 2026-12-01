"""Quality endpoint (Phase 24).

Exposes ``GET /v1/quality/{run_id}`` returning a per-status summary
plus a paginated list of ``QualityResult`` rows. An empty run
(no rows in ``quality_results``) returns a 200 with all counters
set to 0 and ``results=[]`` — not a 404, because the absence of
results is meaningful (the run may not have been validated yet).

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's path/query parameter resolver needs real class
objects in handler signatures, not string annotations.
"""

import json
import logging
from typing import Any

from robyn import Response, Robyn

from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.core.config import Settings

logger = logging.getLogger("docscraper.api.quality")

_VALID_STATUSES = {"ok", "suspicious", "failed"}


def _json_response(status: int, payload: Any) -> Response:
    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


def install(app: Robyn, settings: Settings) -> None:
    """Register ``GET /v1/quality/{run_id}`` on ``app``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    @v1.get(
        "/quality/:run_id",
        openapi_tags=["quality"],
        openapi_name="quality_results",
        status_code=200,
    )  # type: ignore[untyped-decorator]
    def _quality(
        run_id: str,
        status: str = "",
        limit: int = 50,
        after: str = "",
    ) -> Response:
        try:
            cap = max(1, min(settings.api_pages_max_limit, int(limit)))
        except (TypeError, ValueError):
            return _json_response(
                400, {"error": "bad_request", "detail": f"invalid limit: {limit!r}"}
            )
        if status and status not in _VALID_STATUSES:
            return _json_response(
                400,
                {
                    "error": "bad_request",
                    "detail": f"invalid status {status!r}; expected one of {sorted(_VALID_STATUSES)}",
                },
            )
        with open_store(settings) as store:
            summary = store.quality.summary_for_run(run_id)
            rows = store.quality.list_for_run(
                run_id, status=status or None, limit=cap, after=after or None
            )
        body = {
            "run_id": run_id,
            **summary,
            "results": [r.model_dump(mode="json") for r in rows],
            "next_cursor": rows[-1].id if len(rows) == cap else None,
        }
        return _json_response(200, body)

    include_v1()


__all__ = ["install"]
