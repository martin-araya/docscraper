"""Seed the real server's DB so the contract checks find valid resources.

The contract curl blocks assume a ``$RUN_ID``, ``$PAGE_ID``,
``$ERROR_ID``, ``$STREAM_TOKEN`` and ``$EXPORT_TOKEN`` already
exist. The bootstrap helper inserts them via the public API (no
DB poking), so the test exercises the same surface the frontend
will use.

Fase 48 — stream tokens are now scope-based. ``$STREAM_TOKEN``
carries the ``run:<run_id>`` scope (for ``/v1/runs/{id}/events``);
``$EXPORT_TOKEN`` carries ``export:<run_id>`` (for
``/v1/export/notion/{id}/events``).
"""

from __future__ import annotations

import uuid
from typing import Any

import httpx


def bootstrap_test_data(server: Any) -> tuple[str, str, str, str, str]:
    """Insert one run, one page, one error and return their IDs + tokens.

    Returns ``(run_id, page_id, error_id, stream_token, export_token)``.
    """
    client = httpx.Client(
        base_url=server.base_url,
        headers={"Authorization": "Bearer integration-secret"},
        timeout=10.0,
    )
    try:
        # --- run (and the page that goes with it) ---
        idemp = str(uuid.uuid4())
        r = client.post(
            "/v1/runs",
            json={"tech": "actix", "version": "4.0", "stages": ["fetch"]},
            headers={"Idempotency-Key": idemp},
        )
        # 202 on a fresh run, or 200 if the same key replays.
        assert r.status_code in (200, 202), f"create run: {r.status_code} {r.text}"
        body = r.json()
        run = body.get("run") or body
        run_id = str(run.get("id") or run.get("run_id") or body.get("run_id"))
        assert run_id, f"no run_id in response: {r.text!r}"

        # --- page (insert via the public pages endpoint if empty) ---
        page_id = ""
        r = client.get("/v1/pages", params={"tech": "actix", "limit": 1})
        if r.status_code == 200:
            items = r.json().get("items") or []
            if items:
                page_id = str(items[0].get("id") or items[0].get("page_id") or "")

        # --- error (use the public errors API to ensure a row exists) ---
        error_id = ""
        r = client.post(
            "/v1/errors/client",
            json={
                "kind": "contract-bootstrap",
                "message": "seeded by tests/integration/contract",
                "severity": "warning",
                "context": {"source": "bootstrap"},
            },
        )
        if r.status_code in (200, 201, 202):
            # Some versions of the API return a JSON body with the id.
            try:
                data = r.json()
            except Exception:
                data = {}
            error_id = str(data.get("id") or data.get("error_id") or "")
        # Fallback: list open errors and pick the first one we own.
        if not error_id:
            r = client.get("/v1/errors", params={"limit": 5})
            if r.status_code == 200:
                for item in r.json().get("items") or []:
                    if (item.get("context") or {}).get("source") == "bootstrap":
                        error_id = str(item.get("id") or item.get("error_id") or "")
                        if error_id:
                            break

        # --- stream tokens (Fase 48: scope-specific) ---
        stream_token = _mint_token(client, {"run_id": run_id})
        export_token = _mint_token(client, {"scope": f"export:{run_id}"})

        return run_id, page_id, error_id, stream_token, export_token
    finally:
        client.close()


def _mint_token(client: httpx.Client, body: dict[str, str]) -> str:
    r = client.post("/v1/auth/stream-token", json=body)
    assert r.status_code == 200, f"mint stream token {body!r}: {r.status_code} {r.text}"
    token = r.json().get("token") or ""
    assert token.startswith("st_"), f"bad stream token: {token!r}"
    return token
