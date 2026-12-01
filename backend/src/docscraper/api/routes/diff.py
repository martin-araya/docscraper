"""Diff endpoint (Phase 24).

Exposes ``GET /v1/diff?a=<run_a>&b=<run_b>`` returning the per-page
diff between two runs. The implementation reuses
:func:`docscraper.store.diff.diff_runs` (Fase 18) and serializes the
result through :class:`docscraper.api.schemas.diff.DiffResponse`.

Note: this module does NOT use ``from __future__ import annotations``
because Robyn's query parameter resolver needs real class objects in
handler signatures, not string annotations.
"""

import json
import logging

from robyn import Response, Robyn

from docscraper.api.deps import open_store
from docscraper.api.router_helper import make_router
from docscraper.api.schemas.diff import (
    DiffResponse,
    ModifiedEntry,
    page_to_summary,
)
from docscraper.core.config import Settings

logger = logging.getLogger("docscraper.api.diff")

DEFAULT_LIMIT = 100
MAX_LIMIT = 500


def _json_response(status: int, payload: object) -> Response:
    return Response(
        status_code=status,
        body=json.dumps(payload, default=str),
        headers={"content-type": "application/json"},
    )


def install(app: Robyn, settings: Settings) -> None:
    """Register ``GET /v1/diff`` on ``app``."""

    v1, include_v1 = make_router(app, prefix="/v1")

    @v1.get("/diff", openapi_tags=["diff"], openapi_name="diff_runs", status_code=200)  # type: ignore[untyped-decorator]
    def _diff(
        a: str = "",
        b: str = "",
        limit: int = DEFAULT_LIMIT,
    ) -> Response:
        if not a or not b:
            return _json_response(
                400,
                {
                    "error": "bad_request",
                    "detail": "both `a` and `b` query parameters are required",
                },
            )
        try:
            cap = max(0, min(MAX_LIMIT, int(limit)))
        except (TypeError, ValueError):
            return _json_response(
                400, {"error": "bad_request", "detail": f"invalid limit: {limit!r}"}
            )
        with open_store(settings) as store:
            diff = store.diff_runs(a, b)
        added = [page_to_summary(p) for p in diff.added]
        removed = [page_to_summary(p) for p in diff.removed]
        modified = [
            ModifiedEntry(before=page_to_summary(before), after=page_to_summary(after))
            for before, after in diff.modified
        ]
        truncated = len(added) > cap or len(removed) > cap or len(modified) > cap
        response = DiffResponse(
            run_a=a,
            run_b=b,
            added=added[:cap],
            removed=removed[:cap],
            modified=modified[:cap],
            unchanged_count=diff.unchanged_count,
            truncated=truncated,
            total_added=len(added),
            total_removed=len(removed),
            total_modified=len(modified),
        )
        return _json_response(200, response.model_dump(mode="json"))

    include_v1()


__all__ = ["install"]
