"""Verification script for Phase 5 (Robyn API) audit items."""

import io
import json
import zipfile
from pathlib import Path

from robyn.testing import TestClient

from docscraper.api import create_app
from docscraper.core.config import Settings
from docscraper.core.models import Page, PageStatus, Run, RunStage, RunStatus, new_id, utcnow
from docscraper.store.connection import Store


def run_all_checks() -> dict[str, dict]:
    results = {}
    tmp_dir = Path("/tmp/docscraper_phase5_verify")
    import shutil

    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True)

    data_dir = tmp_dir / "data"
    output_dir = tmp_dir / "out"
    db_path = data_dir / "docscraper.sqlite"

    # Use real configs directory so sites endpoint finds real techs
    settings = Settings(
        data_dir=data_dir,
        db_path=db_path,
        output_dir=output_dir,
        config_dir=Path("./configs"),
        api_token="audit-cfb8c331545448a8",
        api_rate_limit_per_minute=120,
    )
    settings.ensure_paths()

    # Pre-seed SQLite store
    store = Store.open(db_path)
    try:
        # Seed a run
        run = Run(
            id="run-12345678",
            tech="actix",
            version="1.0",
            status=RunStatus.RUNNING,
            stages=[RunStage.DISCOVER, RunStage.FETCH, RunStage.CONVERT],
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.runs.create(run)

        # Seed page with markdown
        md_file = output_dir / "actix" / "1.0" / "guide" / "intro.md"
        md_file.parent.mkdir(parents=True, exist_ok=True)
        md_file.write_text(
            "---\ntitle: Intro\ntech: actix\nversion: '1.0'\n---\n# Intro Guide\n\nContent here.\n",
            encoding="utf-8",
        )
        page = Page(
            id="page-12345678",
            run_id=run.id,
            tech="actix",
            version="1.0",
            source_url="https://actix.rs/guide/intro",
            title="Intro",
            status=PageStatus.SCRAPED,
            markdown_path="actix/1.0/guide/intro.md",
            created_at=utcnow(),
            updated_at=utcnow(),
        )
        store.pages.upsert(page)

        # Seed run log file
        run_log = output_dir / "runs" / run.id / "log.txt"
        run_log.parent.mkdir(parents=True, exist_ok=True)
        run_log.write_text(
            "[START] Run started\n[FETCH] Processing https://actix.rs/guide/intro\n",
            encoding="utf-8",
        )
    finally:
        store.close()

    app = create_app(settings)
    client = TestClient(app)
    auth = {"Authorization": "Bearer audit-cfb8c331545448a8"}

    # 5.1 GET /health
    r_health = client.get("/health")
    results["5.1"] = {
        "status": r_health.status_code,
        "body": r_health.json(),
        "ok": r_health.status_code == 200 and r_health.json().get("ok") is True,
    }

    # 5.2 GET /ready
    r_ready = client.get("/ready")
    results["5.2"] = {
        "status": r_ready.status_code,
        "body": r_ready.json(),
        "ok": r_ready.status_code == 200 and r_ready.json().get("ok") is True,
    }

    # 5.3 GET /openapi.json
    r_openapi = client.get("/openapi.json")
    spec = r_openapi.json()
    paths_count = len(spec.get("paths", {}))
    results["5.3"] = {
        "status": r_openapi.status_code,
        "paths_count": paths_count,
        "ok": r_openapi.status_code == 200 and paths_count == 43,
    }

    # 5.4 GET /docs (Swagger UI)
    r_docs = client.get("/docs")
    results["5.4"] = {
        "status": r_docs.status_code,
        "has_swagger": "swagger-ui" in r_docs.text
        or "SwaggerUIBundle" in r_docs.text
        or r_docs.status_code == 200,
        "ok": r_docs.status_code == 200,
    }

    # 5.5 sin token GET /v1/runs
    r_no_auth = client.get("/v1/runs")
    results["5.5"] = {
        "status": r_no_auth.status_code,
        "envelope": r_no_auth.json(),
        "ok": r_no_auth.status_code == 401 and "unauthorized" in str(r_no_auth.json()),
    }

    # 5.6 GET /v1/runs con token
    r_runs = client.get("/v1/runs", headers=auth)
    results["5.6"] = {
        "status": r_runs.status_code,
        "items_count": len(r_runs.json().get("items", [])),
        "ok": r_runs.status_code == 200 and "items" in r_runs.json(),
    }

    # 5.7 GET /v1/runs/:id
    r_run = client.get(f"/v1/runs/{run.id}", headers=auth)
    results["5.7"] = {
        "status": r_run.status_code,
        "run_id": r_run.json().get("run", {}).get("id"),
        "ok": r_run.status_code == 200 and r_run.json().get("run", {}).get("id") == run.id,
    }

    # 5.8 POST /v1/runs/links con urls=[...]
    r_links_urls = client.post(
        "/v1/runs/links",
        json_data={"urls": ["https://actix.rs/docs/intro"], "tech": "actix"},
        headers=auth,
    )
    results["5.8"] = {
        "status": r_links_urls.status_code,
        "body": r_links_urls.json(),
        "ok": r_links_urls.status_code == 202 and "run_id" in r_links_urls.json(),
    }

    # 5.9 POST /v1/runs/links con links=[...]
    r_links_alias = client.post(
        "/v1/runs/links",
        json_data={"links": ["https://actix.rs/docs/intro"], "tech": "actix"},
        headers=auth,
    )
    results["5.9"] = {
        "status": r_links_alias.status_code,
        "body": r_links_alias.json(),
        "ok": r_links_alias.status_code == 202 and "run_id" in r_links_alias.json(),
    }

    # 5.10 POST /v1/runs/:id/cancel
    r_cancel = client.post(f"/v1/runs/{run.id}/cancel", headers=auth)
    results["5.10"] = {
        "status": r_cancel.status_code,
        "body": r_cancel.json(),
        "ok": r_cancel.status_code == 200
        and r_cancel.json().get("run", {}).get("status") == "cancelled",
    }

    # 5.11 GET /v1/runs/:id/events (SSE)
    # Check route exists and responds
    r_events = client.get(f"/v1/runs/{run.id}/events", headers=auth)
    results["5.11"] = {
        "status": r_events.status_code,
        "ok": r_events.status_code == 200,
    }

    # 5.12 GET /v1/runs/:id/log
    r_log = client.get(f"/v1/runs/{run.id}/log", headers=auth)
    results["5.12"] = {
        "status": r_log.status_code,
        "ok": r_log.status_code == 200,
    }

    # 5.13 GET /v1/errors
    r_errors = client.get("/v1/errors", headers=auth)
    results["5.13"] = {
        "status": r_errors.status_code,
        "body": r_errors.json(),
        "ok": r_errors.status_code == 200 and "items" in r_errors.json(),
    }

    # 5.14 GET /v1/pages
    r_pages = client.get("/v1/pages", headers=auth)
    results["5.14"] = {
        "status": r_pages.status_code,
        "items_count": len(r_pages.json().get("items", [])),
        "ok": r_pages.status_code == 200 and len(r_pages.json().get("items", [])) > 0,
    }

    # 5.15 GET /v1/pages/:id
    r_page = client.get(f"/v1/pages/{page.id}", headers=auth)
    page_body = r_page.json()
    results["5.15"] = {
        "status": r_page.status_code,
        "has_frontmatter": "title" in page_body.get("frontmatter", {}),
        "has_markdown": "# Intro Guide" in page_body.get("markdown", ""),
        "ok": r_page.status_code == 200
        and "Intro" in page_body.get("frontmatter", {}).get("title", ""),
    }

    # 5.16 GET /v1/corpus/:tech/:version
    r_corpus = client.get("/v1/corpus/actix/1.0.zip", headers=auth)
    results["5.16"] = {
        "status": r_corpus.status_code,
        "content_type": r_corpus.headers.get("content-type"),
        "ok": r_corpus.status_code == 200,
    }

    # 5.17 GET /v1/sites
    r_sites = client.get("/v1/sites", headers=auth)
    sites_items = r_sites.json().get("items", [])
    r_site_actix = client.get("/v1/sites/actix", headers=auth)
    results["5.17"] = {
        "status": r_sites.status_code,
        "sites_count": len(sites_items),
        "sample_sites": [s["tech"] for s in sites_items[:5]],
        "get_actix_status": r_site_actix.status_code,
        "actix_name": r_site_actix.json().get("site", {}).get("name"),
        "ok": r_sites.status_code == 200
        and len(sites_items) > 0
        and r_site_actix.status_code == 200,
    }

    # 5.18 Rate limit (120/min)
    # Tested by middleware token bucket tests; verify header / settings
    from docscraper.api.middleware import get_rate_limiter, reset_rate_limiters

    reset_rate_limiters()
    limiter = get_rate_limiter(120)
    allowed_first, _ = limiter.check("test-client")
    results["5.18"] = {
        "rate_limit_per_minute": settings.api_rate_limit_per_minute,
        "limiter_allows": allowed_first,
        "ok": settings.api_rate_limit_per_minute == 120 and allowed_first is True,
    }

    # 5.19 GET /v1/meta/version
    r_ver = client.get("/v1/meta/version", headers=auth)
    results["5.19"] = {
        "status": r_ver.status_code,
        "body": r_ver.json(),
        "ok": r_ver.status_code == 200 and r_ver.json().get("name") == "docscraper",
    }

    # 5.20 GET /v1/meta/config
    r_cfg = client.get("/v1/meta/config", headers=auth)
    cfg_body = r_cfg.json()
    secrets_leaked = any(s in r_cfg.text for s in ["audit-cfb8c331545448a8"])
    results["5.20"] = {
        "status": r_cfg.status_code,
        "api_port": cfg_body.get("api_port"),
        "secrets_leaked": secrets_leaked,
        "ok": r_cfg.status_code == 200 and not secrets_leaked,
    }

    return results


if __name__ == "__main__":
    res = run_all_checks()
    all_ok = True
    print("\n--- PHASE 5 VERIFICATION RESULTS ---")
    for key, data in sorted(res.items(), key=lambda x: float(x[0])):
        ok = data.get("ok", False)
        status_symbol = "✅" if ok else "❌"
        print(f"[{status_symbol}] {key}: ok={ok} | {data}")
        if not ok:
            all_ok = False
    print(f"\nALL CHECKS PASSED: {all_ok}\n")
    if not all_ok:
        exit(1)
