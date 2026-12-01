-- 007_add_errors.sql
-- Error capture (Fase 40 — Bloque K).
--
-- `errors` is the deduplicated ledger: one row per unique
-- fingerprint. When the same fingerprint recurs, the existing
-- row's `count` is incremented, `last_seen` is updated and a new
-- row is appended to `error_occurrences`.
--
-- `error_occurrences` is the append-only history: every single
-- time a captured exception fires, a row is appended here. The
-- primary key is `(error_id, ts, run_id)` to allow multiple
-- occurrences in the same second across different runs (the
-- triple key is effectively unique in practice).
--
-- Categories are not enforced as a CHECK constraint because we
-- want to be able to add new ones without a migration; the
-- application code maps known exception types to known categories
-- and falls back to "internal".

CREATE TABLE errors (
    id            TEXT PRIMARY KEY,
    fingerprint   TEXT NOT NULL UNIQUE,
    category      TEXT NOT NULL,
    stage         TEXT NOT NULL,
    severity      TEXT NOT NULL,                  -- info|warning|error|critical
    tech          TEXT,
    version       TEXT,
    url           TEXT,
    url_pattern   TEXT,
    adapter       TEXT,
    run_id        TEXT,
    job_id        TEXT,
    exception_type TEXT NOT NULL,
    message       TEXT NOT NULL,
    stack         TEXT,
    context_json  TEXT NOT NULL DEFAULT '{}',
    sample_path   TEXT,                           -- path to .html.gz / .md.gz
    first_seen    TEXT NOT NULL,
    last_seen     TEXT NOT NULL,
    count         INTEGER NOT NULL DEFAULT 1,
    status        TEXT NOT NULL DEFAULT 'open',  -- open|ack|ignored|resolved
    note          TEXT
);

CREATE TABLE error_occurrences (
    error_id      TEXT NOT NULL,
    ts            TEXT NOT NULL,
    run_id        TEXT,
    job_id        TEXT,
    PRIMARY KEY (error_id, ts, run_id, job_id),
    FOREIGN KEY (error_id) REFERENCES errors(id) ON DELETE CASCADE
);

CREATE INDEX idx_errors_run        ON errors (run_id);
CREATE INDEX idx_errors_tech_ver   ON errors (tech, version);
CREATE INDEX idx_errors_status     ON errors (status);
CREATE INDEX idx_errors_cat_stage  ON errors (category, stage);
CREATE INDEX idx_errors_last_seen  ON errors (last_seen);
CREATE INDEX idx_error_occ_run     ON error_occurrences (run_id);
