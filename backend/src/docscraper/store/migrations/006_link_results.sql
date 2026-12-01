-- 006_link_results.sql
-- Per-page link-checker results (Fase 35). One row per (page, run)
-- aggregates broken internal links + missing anchors for that page.
-- The full per-link detail is kept as JSON in ``broken`` so the
-- /v1/audit/links endpoint (Fase 42) can introspect without scanning
-- the corpus again.

CREATE TABLE link_results (
    id            TEXT PRIMARY KEY,
    page_id       TEXT,
    run_id        TEXT,
    tech          TEXT NOT NULL,
    version       TEXT NOT NULL,
    total_links   INTEGER NOT NULL DEFAULT 0,
    internal_total INTEGER NOT NULL DEFAULT 0,
    external_total INTEGER NOT NULL DEFAULT 0,
    broken_count  INTEGER NOT NULL DEFAULT 0,
    anchor_count  INTEGER NOT NULL DEFAULT 0,
    broken        TEXT NOT NULL DEFAULT '[]',  -- JSON list of broken links
    anchors       TEXT NOT NULL DEFAULT '[]',  -- JSON list of broken anchors
    created_at    TEXT NOT NULL
);
CREATE INDEX idx_link_results_run ON link_results (run_id);
CREATE INDEX idx_link_results_page ON link_results (page_id);
CREATE INDEX idx_link_results_tech_ver ON link_results (tech, version);
