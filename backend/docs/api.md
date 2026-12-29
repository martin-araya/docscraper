# docscraper API

docscraper control plane: discover, fetch, clean and convert technical documentation to Markdown and export it to Notion. Swagger UI is available at ``/docs``; the spec is regenerated from the live app via ``just docs``.

**Version:** `0.0.1`

## Endpoints

| Method | Path | Auth |
|--------|------|------|
| `GET` | `/health` | no |
| `GET` | `/ready` | no |
| `GET` | `/v1/audit/coverage/{tech}/{version}` | yes |
| `GET` | `/v1/audit/links-external/{run_id}` | yes |
| `GET` | `/v1/audit/links-external/{run_id}/stream` | yes |
| `GET` | `/v1/audit/links/{run_id}` | yes |
| `POST` | `/v1/audit/scan` | yes |
| `GET` | `/v1/audit/selectors/{tech}` | yes |
| `GET` | `/v1/audit/sitemap/{tech}/{version}` | yes |
| `POST` | `/v1/auth/stream-token` | yes |
| `GET` | `/v1/corpus/{tech}/{version}` | yes |
| `POST` | `/v1/crawl/plan` | yes |
| `GET` | `/v1/diff` | yes |
| `GET` | `/v1/errors` | yes |
| `POST` | `/v1/errors/client` | yes |
| `GET` | `/v1/errors/export.ndjson` | yes |
| `GET` | `/v1/errors/stats` | yes |
| `GET` | `/v1/errors/stream` | yes |
| `GET` | `/v1/errors/{error_id}` | yes |
| `PATCH` | `/v1/errors/{error_id}` | yes |
| `POST` | `/v1/errors/{error_id}/promote-fixture` | yes |
| `GET` | `/v1/errors/{error_id}/sample` | yes |
| `GET` | `/v1/export/appflowy-zip/{tech}/{version}` | yes |
| `POST` | `/v1/export/notion` | yes |
| `GET` | `/v1/export/notion-zip/{tech}/{version}` | yes |
| `POST` | `/v1/export/notion/{run_id}/cancel` | yes |
| `GET` | `/v1/export/notion/{run_id}/events` | yes |
| `GET` | `/v1/export/notion/{run_id}/status` | yes |
| `GET` | `/v1/export/obsidian-zip/{tech}/{version}` | yes |
| `GET` | `/v1/meta/config` | yes |
| `GET` | `/v1/meta/routes` | yes |
| `GET` | `/v1/meta/services` | yes |
| `GET` | `/v1/meta/version` | yes |
| `GET` | `/v1/pages` | yes |
| `GET` | `/v1/pages/{page_id}` | yes |
| `GET` | `/v1/quality/{run_id}` | yes |
| `GET` | `/v1/runs` | yes |
| `POST` | `/v1/runs` | yes |
| `POST` | `/v1/runs/crawl` | yes |
| `POST` | `/v1/runs/links` | yes |
| `POST` | `/v1/runs/upload-links` | yes |
| `GET` | `/v1/runs/{run_id}` | yes |
| `POST` | `/v1/runs/{run_id}/cancel` | yes |
| `GET` | `/v1/runs/{run_id}/diagnostics` | yes |
| `GET` | `/v1/runs/{run_id}/events` | yes |
| `GET` | `/v1/runs/{run_id}/log` | yes |
| `GET` | `/v1/runs/{run_id}/log/stream` | yes |
| `GET` | `/v1/runs/{run_id}/log/structured` | yes |
| `GET` | `/v1/runs/{run_id}/plan` | yes |
| `GET` | `/v1/runs/{run_id}/progress` | yes |
| `GET` | `/v1/runs/{run_id}/summary` | yes |
| `GET` | `/v1/service/load` | yes |
| `GET` | `/v1/sites` | yes |
| `GET` | `/v1/sites/{tech}` | yes |

## Detailed reference

### `GET /health`

- **Summary:** health
  - **Tags:** infra
- **Auth required:** no


### `GET /ready`

- **Summary:** ready
  - **Tags:** infra
- **Auth required:** no


### `GET /v1/audit/coverage/{tech}/{version}`

- **Summary:** audit_coverage
  - **Tags:** audit
- **Auth required:** yes


### `GET /v1/audit/links-external/{run_id}`

- **Summary:** audit_links_external
  - **Tags:** audit
- **Auth required:** yes


### `GET /v1/audit/links-external/{run_id}/stream`

- **Summary:** audit_links_external_sse
  - **Tags:** audit
- **Auth required:** yes


### `GET /v1/audit/links/{run_id}`

- **Summary:** audit_run_links
  - **Tags:** audit
- **Auth required:** yes


### `POST /v1/audit/scan`

- **Summary:** audit_scan
  - **Tags:** audit
- **Auth required:** yes


### `GET /v1/audit/selectors/{tech}`

- **Summary:** audit_selectors
  - **Tags:** audit
- **Auth required:** yes


### `GET /v1/audit/sitemap/{tech}/{version}`

- **Summary:** audit_sitemap
  - **Tags:** audit
- **Auth required:** yes


### `POST /v1/auth/stream-token`

- **Summary:** issue_stream_token
  - **Tags:** auth
- **Auth required:** yes


### `GET /v1/corpus/{tech}/{version}`

- **Summary:** download_corpus
  - **Tags:** corpus
- **Auth required:** yes


### `POST /v1/crawl/plan`

- **Summary:** preview_crawl_plan
  - **Tags:** crawl
- **Auth required:** yes


### `GET /v1/diff`

- **Summary:** diff_runs
  - **Tags:** diff
- **Auth required:** yes


### `GET /v1/errors`

- **Summary:** list_errors
  - **Tags:** errors
- **Auth required:** yes


### `POST /v1/errors/client`

- **Summary:** post_client_error
  - **Tags:** errors
- **Auth required:** yes


### `GET /v1/errors/export.ndjson`

- **Summary:** error_export_ndjson
  - **Tags:** errors
- **Auth required:** yes


### `GET /v1/errors/stats`

- **Summary:** error_stats
  - **Tags:** errors
- **Auth required:** yes


### `GET /v1/errors/stream`

- **Summary:** error_stream_sse
  - **Tags:** errors
- **Auth required:** yes


### `GET /v1/errors/{error_id}`

- **Summary:** get_error
  - **Tags:** errors
- **Auth required:** yes


### `PATCH /v1/errors/{error_id}`

- **Summary:** patch_error
  - **Tags:** errors
- **Auth required:** yes


### `POST /v1/errors/{error_id}/promote-fixture`

- **Summary:** promote_error_fixture
  - **Tags:** errors
- **Auth required:** yes


### `GET /v1/errors/{error_id}/sample`

- **Summary:** get_error_sample
  - **Tags:** errors
- **Auth required:** yes


### `GET /v1/export/appflowy-zip/{tech}/{version}`

- **Summary:** download_appflowy_zip
  - **Tags:** export
- **Auth required:** yes


### `POST /v1/export/notion`

- **Summary:** create_notion_export
  - **Tags:** export
- **Auth required:** yes


### `GET /v1/export/notion-zip/{tech}/{version}`

- **Summary:** download_notion_zip
  - **Tags:** export
- **Auth required:** yes


### `POST /v1/export/notion/{run_id}/cancel`

- **Summary:** cancel_notion_export
  - **Tags:** export
- **Auth required:** yes


### `GET /v1/export/notion/{run_id}/events`

- **Summary:** notion_export_events_sse
  - **Tags:** export
- **Auth required:** yes


### `GET /v1/export/notion/{run_id}/status`

- **Summary:** notion_export_status
  - **Tags:** export
- **Auth required:** yes


### `GET /v1/export/obsidian-zip/{tech}/{version}`

- **Summary:** download_obsidian_zip
  - **Tags:** export
- **Auth required:** yes


### `GET /v1/meta/config`

- **Summary:** meta_config
  - **Tags:** meta
- **Auth required:** yes


### `GET /v1/meta/routes`

- **Summary:** meta_routes
  - **Tags:** meta
- **Auth required:** yes


### `GET /v1/meta/services`

- **Summary:** meta_services
  - **Tags:** meta
- **Auth required:** yes


### `GET /v1/meta/version`

- **Summary:** meta_version
  - **Tags:** meta
- **Auth required:** yes


### `GET /v1/pages`

- **Summary:** list_pages
  - **Tags:** pages
- **Auth required:** yes


### `GET /v1/pages/{page_id}`

- **Summary:** get_page
  - **Tags:** pages
- **Auth required:** yes


### `GET /v1/quality/{run_id}`

- **Summary:** quality_results
  - **Tags:** quality
- **Auth required:** yes


### `GET /v1/runs`

- **Summary:** list_runs
  - **Tags:** runs
- **Auth required:** yes


### `POST /v1/runs`

- **Summary:** create_run
  - **Tags:** runs
- **Auth required:** yes


### `POST /v1/runs/crawl`

- **Summary:** create_crawl_run
  - **Tags:** runs
- **Auth required:** yes


### `POST /v1/runs/links`

- **Summary:** create_adhoc_links_run
  - **Tags:** runs
- **Auth required:** yes


### `POST /v1/runs/upload-links`

- **Summary:** upload_links_run
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}`

- **Summary:** get_run
  - **Tags:** runs
- **Auth required:** yes


### `POST /v1/runs/{run_id}/cancel`

- **Summary:** cancel_run
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/diagnostics`

- **Summary:** get_run_diagnostics
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/events`

- **Summary:** run_events_sse
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/log`

- **Summary:** get_run_log
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/log/stream`

- **Summary:** stream_run_log
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/log/structured`

- **Summary:** get_structured_run_log
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/plan`

- **Summary:** get_run_plan
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/progress`

- **Summary:** get_run_progress
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/runs/{run_id}/summary`

- **Summary:** get_run_summary
  - **Tags:** runs
- **Auth required:** yes


### `GET /v1/service/load`

- **Summary:** service_load
  - **Tags:** infra
- **Auth required:** yes


### `GET /v1/sites`

- **Summary:** list_sites
  - **Tags:** sites
- **Auth required:** yes


### `GET /v1/sites/{tech}`

- **Summary:** get_site
  - **Tags:** sites
- **Auth required:** yes


## Quickstart

```bash
# Create a run (idempotent via Idempotency-Key).
curl -X POST http://127.0.0.1:8080/v1/runs \
  -H "Authorization: Bearer $DOCSCRAPER_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"tech": "actix", "version": "4.0"}'

# Watch the events (SSE).
curl -N http://127.0.0.1:8080/v1/runs/<run_id>/events \
  -H "Authorization: Bearer $DOCSCRAPER_API_TOKEN"

# Download the corpus as a ZIP.
curl -OJ http://127.0.0.1:8080/v1/corpus/actix/4.0 \
  -H "Authorization: Bearer $DOCSCRAPER_API_TOKEN"
```
