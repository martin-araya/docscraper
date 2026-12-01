-- 008_add_link_checks.sql
-- External link audit (Fase 42 — Bloque K).
--
-- One row per external link checked during a `POST /v1/audit/scan`
-- run. The job (worker/handlers.py::run_audit_links) walks the
-- corpus, extracts unique external links from the Markdown
-- bodies, and HEAD-tests each (GET only when the caller asks
-- explicitly). The results are paginated by the API for the
-- audit dashboard.
--
-- Retention: the cleanup job (Fase 43) trims rows older than
-- `Settings.audit_link_checks_retention_days` (default 30).

CREATE TABLE link_checks (
    id            TEXT PRIMARY KEY,
    run_id        TEXT NOT NULL,
    source_url    TEXT NOT NULL,                 -- page where the link was found
    target_url    TEXT NOT NULL,                 -- external URL being checked
    status_code   INTEGER,                       -- HTTP status (NULL on transport error)
    ok            INTEGER NOT NULL,              -- 0/1: 2xx/3xx (or "reachable")?
    method        TEXT NOT NULL,                 -- HEAD | GET
    error         TEXT,                          -- human-readable error if !ok
    duration_ms   INTEGER,
    checked_at    TEXT NOT NULL
);

CREATE INDEX idx_link_checks_run        ON link_checks (run_id);
CREATE INDEX idx_link_checks_target     ON link_checks (target_url);
CREATE INDEX idx_link_checks_checked_at ON link_checks (checked_at);
