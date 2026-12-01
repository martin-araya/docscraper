-- 005_add_notion_pages.sql
-- Per-(tech, version, md_path) record of the Notion page that mirrors
-- the Markdown output. Used by Fase 33 for idempotent exports: same
-- content_hash on re-export -> SKIPPED; different hash -> archive the
-- old page and create a new one.

CREATE TABLE IF NOT EXISTS notion_pages (
    tech              TEXT    NOT NULL,
    version           TEXT    NOT NULL,
    md_path           TEXT    NOT NULL,
    notion_page_id    TEXT    NOT NULL,
    content_hash      TEXT    NOT NULL,
    last_exported_at  TEXT    NOT NULL,
    PRIMARY KEY (tech, version, md_path)
);
CREATE INDEX IF NOT EXISTS idx_notion_pages_tech_ver
    ON notion_pages (tech, version);
