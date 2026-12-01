"""``/v1/meta/services`` vs ``docker-compose.yml`` (Fase 46).

Cross-checks the topology the API reports against what the
``docker-compose.yml`` file actually declares. The discrepancies
are reported as **major** findings in the block-k report
(operationally, the frontend handoff would be wrong if the ports
or CORS origins differ).

Findings
--------
* **major**: a port mismatch between the running API and the
  compose file;
* **major**: a CORS origin listed in the compose file's env
  doesn't appear in the live API's ``cors_origins``.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent.parent.parent
COMPOSE = REPO / "docker-compose.yml"


def _load_compose() -> dict:
    if not COMPOSE.exists():
        pytest.skip(f"{COMPOSE} missing")
    with COMPOSE.open() as f:
        return yaml.safe_load(f) or {}


def _api_port_from_compose() -> int | None:
    compose = _load_compose()
    api = compose.get("services", {}).get("api", {})
    ports = api.get("ports") or []
    for port in ports:
        # "127.0.0.1:8080:8080" -> host 8080
        parts = str(port).split(":")
        if len(parts) >= 2:
            try:
                return int(parts[1])
            except ValueError:
                continue
    return None


def _cors_origins_from_compose() -> list[str]:
    compose = _load_compose()
    api = compose.get("services", {}).get("api", {})
    env = api.get("environment") or {}
    raw = env.get("DOCSCRAPER_CORS_ORIGINS")
    if not raw:
        return []
    # The compose file stores it as a JSON string (e.g. '["http://..."]').
    import json

    try:
        parsed = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return []
    return [str(x) for x in parsed] if isinstance(parsed, list) else []


@pytest.mark.block_k_major
def test_compose_api_port_matches_settings_default() -> None:
    """The compose file's port must match ``Settings.api_port`` (8080)."""
    port = _api_port_from_compose()
    if port is None:
        pytest.skip("compose file doesn't pin a port for the api service")
    assert port == 8080, f"compose api port is {port}, expected 8080"


@pytest.mark.block_k_major
def test_compose_cors_origins_are_reachable(real) -> None:
    """Every CORS origin in the compose file must be present in the live API."""
    origins = _cors_origins_from_compose()
    if not origins:
        pytest.skip("compose file doesn't declare DOCSCRAPER_CORS_ORIGINS")
    r = real.settings
    import httpx

    r = httpx.get(
        f"{real.base_url}/v1/meta/services",
        headers={"Authorization": "Bearer integration-secret"},
    )
    assert r.status_code == 200, r.text
    body = r.json()
    live = body.get("api", {}).get("cors_origins") or []
    missing = [o for o in origins if o not in live]
    assert not missing, f"compose declares CORS origins not in /v1/meta/services: {missing!r}"
