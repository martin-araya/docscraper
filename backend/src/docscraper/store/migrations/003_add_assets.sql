-- 003_add_assets.sql
-- Track downloaded assets (images, etc.) for the corpus (Phase 12).
-- ``(tech, version, source_url)`` is unique for idempotent re-runs;
-- ``(tech, version, sha256)`` is unique to guarantee one copy on disk
-- per (tech, version, content hash).

CREATE TABLE assets (
    id            TEXT PRIMARY KEY,
    tech          TEXT NOT NULL,
    version       TEXT NOT NULL,
    source_url    TEXT NOT NULL,
    local_path    TEXT NOT NULL,
    sha256        TEXT NOT NULL,
    bytes         INTEGER NOT NULL,
    content_type  TEXT,
    downloaded_at TEXT NOT NULL,
    UNIQUE (tech, version, source_url),
    UNIQUE (tech, version, sha256)
);
CREATE INDEX idx_assets_tech_ver     ON assets (tech, version);
CREATE INDEX idx_assets_tech_ver_sha ON assets (tech, version, sha256);
