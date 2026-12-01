-- 001_initial.sql
-- Initial schema for docscraper. Adds the five business tables plus the
-- internal schema_migrations tracking table. ``IF NOT EXISTS`` makes
-- the script idempotent against the runner that pre-creates
-- ``schema_migrations`` to record applied versions.

CREATE TABLE IF NOT EXISTS schema_migrations (
    version    INTEGER PRIMARY KEY,
    applied_at TEXT    NOT NULL
);

-- pages ----------------------------------------------------------------------
CREATE TABLE pages (
    id            TEXT PRIMARY KEY,
    tech          TEXT NOT NULL,
    version       TEXT NOT NULL,
    source_url    TEXT NOT NULL,
    final_url     TEXT,
    title         TEXT,
    breadcrumbs   TEXT NOT NULL DEFAULT '[]',  -- JSON list[str]
    parent_id     TEXT,
    order_idx     INTEGER NOT NULL DEFAULT 0,
    content_hash  TEXT,
    status        TEXT NOT NULL,                 -- PageStatus.value
    http_status   INTEGER,
    etag          TEXT,
    last_modified TEXT,
    scraped_at    TEXT,
    file_path     TEXT,
    run_id        TEXT,
    error         TEXT,
    created_at    TEXT NOT NULL,
    updated_at    TEXT NOT NULL,
    UNIQUE (tech, version, source_url, run_id)
);
CREATE INDEX idx_pages_run_id      ON pages (run_id);
CREATE INDEX idx_pages_status      ON pages (status);
CREATE INDEX idx_pages_tech_ver_st ON pages (tech, version, status);
CREATE INDEX idx_pages_natural_key ON pages (tech, version, source_url);

-- runs ------------------------------------------------------------------------
CREATE TABLE runs (
    id              TEXT PRIMARY KEY,
    tech            TEXT NOT NULL,
    version         TEXT NOT NULL,
    stages          TEXT NOT NULL,            -- JSON list[RunStage]
    force           INTEGER NOT NULL DEFAULT 0,
    limit_n         INTEGER,
    status          TEXT NOT NULL,            -- RunStatus.value
    started_at      TEXT,
    finished_at     TEXT,
    counters        TEXT NOT NULL DEFAULT '{}', -- JSON dict[str, int]
    idempotency_key TEXT,
    config_ref      TEXT,
    requested_by    TEXT,
    created_at      TEXT NOT NULL,
    updated_at      TEXT NOT NULL
);
CREATE UNIQUE INDEX idx_runs_idempotency ON runs (idempotency_key) WHERE idempotency_key IS NOT NULL;
CREATE INDEX idx_runs_status         ON runs (status);
CREATE INDEX idx_runs_tech_ver_stat  ON runs (tech, version, status);

-- jobs ------------------------------------------------------------------------
CREATE TABLE jobs (
    id               TEXT PRIMARY KEY,
    run_id           TEXT NOT NULL,
    kind             TEXT NOT NULL,           -- JobKind.value
    payload          TEXT NOT NULL DEFAULT '{}', -- JSON dict
    status           TEXT NOT NULL,           -- JobStatus.value
    attempts         INTEGER NOT NULL DEFAULT 0,
    max_attempts     INTEGER NOT NULL DEFAULT 3,
    claimed_by       TEXT,
    lease_expires_at TEXT,
    created_at       TEXT NOT NULL,
    started_at       TEXT,
    finished_at      TEXT,
    error_id         TEXT,                    -- FK to errors.id (Fase 40)
    last_error       TEXT
);
CREATE INDEX idx_jobs_status_lease ON jobs (status, lease_expires_at);
CREATE INDEX idx_jobs_run_status   ON jobs (run_id, status);

-- events ----------------------------------------------------------------------
CREATE TABLE events (
    id      TEXT PRIMARY KEY,
    run_id  TEXT,
    job_id  TEXT,
    ts      TEXT NOT NULL,                    -- ISO 8601 UTC
    level   TEXT NOT NULL,                    -- EventLevel.value
    type    TEXT NOT NULL,                    -- EventType.value
    message TEXT NOT NULL,
    context TEXT NOT NULL DEFAULT '{}'        -- JSON dict
);
CREATE INDEX idx_events_run_ts ON events (run_id, ts);
CREATE INDEX idx_events_ts     ON events (ts);

-- exports ---------------------------------------------------------------------
CREATE TABLE exports (
    id          TEXT PRIMARY KEY,
    run_id      TEXT NOT NULL,
    page_id     TEXT,
    target      TEXT NOT NULL,                -- 'notion' | 'zip'
    external_id TEXT,
    status      TEXT NOT NULL,                -- pending/in_progress/succeeded/failed/skipped
    attempts    INTEGER NOT NULL DEFAULT 0,
    started_at  TEXT,
    finished_at TEXT,
    error       TEXT,
    context     TEXT NOT NULL DEFAULT '{}',
    created_at  TEXT NOT NULL,
    updated_at  TEXT NOT NULL,
    UNIQUE (run_id, page_id, target)
);
CREATE INDEX idx_exports_run_status ON exports (run_id, status);
