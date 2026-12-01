"""Generate the openapi.json snapshot for Fase 43.

Pings the live ``/openapi.json`` endpoint of a fresh :func:`create_app`
and prints the result as JSON.

Run via:
    python -m tests.scripts.generate_openapi_snapshot > tests/snapshots/openapi.json

Or directly:
    python tests/scripts/generate_openapi_snapshot.py
"""

import json
import os
import sys
import tempfile
from pathlib import Path


def main() -> None:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
    from robyn.testing import TestClient

    from docscraper.api import create_app
    from docscraper.core.config import Settings

    tmp = tempfile.mkdtemp()
    s = Settings(
        data_dir=os.path.join(tmp, "data"),
        db_path=os.path.join(tmp, "data", "db.sqlite"),
        output_dir=os.path.join(tmp, "out"),
        config_dir=os.path.join(tmp, "configs", "sites"),
        api_token="x",
    )
    os.makedirs(s.config_dir, exist_ok=True)
    with open(os.path.join(s.config_dir, "actix.yaml"), "w") as f:
        f.write("tech: actix\nname: Actix\nbase_url: https://actix.rs/\n")
    app = create_app(s)
    client = TestClient(app)
    r = client.get("/openapi.json")
    if r.status_code != 200:
        raise SystemExit(f"/openapi.json returned {r.status_code}: {r.text[:200]}")
    spec = r.json()
    print(json.dumps(spec, indent=2))


if __name__ == "__main__":
    main()
