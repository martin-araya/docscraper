# Notion export setup (Bloque I)

This document walks through the **one-time steps** a workspace owner
must complete before the docscraper Notion export (Bloque I, Fases
32-34) can push pages to a real Notion workspace.

## 1. Create a Notion integration

1. Visit <https://www.notion.so/profile/integrations>.
2. Click **New integration** and pick **Internal Integration**.
3. Set the capabilities to **Insert content** and **Update content**.
4. Copy the **Internal Integration Token** (starts with `secret_`).

## 2. Share a parent page with the integration

The exporter creates child pages under a per-`(tech, version)` parent
page. The parent must be a regular Notion page that the integration
has access to.

1. In Notion, create (or pick) the page that will hold the
   `docscraper` content (e.g. `Documentation`).
2. Open the page's **...** menu → **Connections** → add the
   integration you just created.

## 3. Configure the docscraper environment

```bash
# Required: the integration token
export DOCSCRAPER_NOTION_TOKEN="secret_..."

# Required: the parent page id (the 32-char hex from the Notion URL)
export DOCSCRAPER_NOTION_PARENT_PAGE_ID="00000000-0000-0000-0000-..."

# Optional: per-tech parent overrides (JSON-encoded)
export DOCSCRAPER_NOTION_PER_TECH_PARENT='{"react":"abc...", "actix":"def..."}'

# Optional: API version (default: 2026-03-11)
export DOCSCRAPER_NOTION_API_VERSION="2026-03-11"

# Optional: rate-limit cap (default: 3, ≈ Notion's documented limit)
export DOCSCRAPER_NOTION_CONCURRENT_REQUESTS=3

# Optional: retry policy
export DOCSCRAPER_NOTION_RETRY_MAX=5
export DOCSCRAPER_NOTION_RETRY_INITIAL_DELAY_MS=1000
export DOCSCRAPER_NOTION_RETRY_MAX_DELAY_MS=60000
```

The parent page id is the 32-character hex segment at the end of the
Notion URL. For example, the URL
`https://www.notion.so/Documentation-0000000000000000000000000000dead`
corresponds to the id `0000000000000000000000000000dead` (dashes are
optional; Notion accepts both forms).

## 4. Verify the setup

```bash
# Smoke test: enqueue an export via the API.
curl -X POST http://127.0.0.1:8080/v1/export/notion \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"tech": "react", "version": "1.0"}'
# -> 202 with {"run_id": "...", "job_id": "..."}

# Then run a worker that picks up the EXPORT_NOTION job.
uv run docscraper worker --max-jobs 1
```

The Notion parent page should now have one child per scraped page,
with the `Tech`/`Version`/`Source URL`/`Scraped At` properties filled
in.

## 5. Notion-flavored Markdown (`v2`) limitations

The exporter uses Notion's `markdown` body parameter with
`markdown_version: "v2"`. Known limitations vs. raw CommonMark:

* **Anchor links** are dropped on import (Notion rewrites the page's
  own heading anchors on render).
* **`<details>` / `<summary>`** collapse; the body is preserved as a
  paragraph (Notion's v2 parser does not emit `toggle` blocks).
* **Footnote-style references** are passed through as inline text.

If a page is rejected by the API the exporter logs the failure with
the API's `code` and `message`; the page's `exports` row records
`status = failed` and the error string. A future fase can plug in a
hand-crafted block fallback for sites that need these constructs.

## 6. ZIP import (offline path)

For an air-gapped environment, the same parent page can be created
by Notion's *Convert ZIP to pages* importer (Fase 32):

```bash
# Download a Notion-native ZIP.
curl -O http://127.0.0.1:8080/v1/export/notion-zip/react/1.0 \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}"

# In Notion: /zip → "Convert Zip to pages" → upload the file.
```

The ZIP layout is `{tech}/{version}/<relpath>/index.md` with sibling
`images/` directories. There is intentionally no `manifest.json` (the
importer would treat it as an unknown file).
