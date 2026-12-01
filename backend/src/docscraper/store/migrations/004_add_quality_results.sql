-- 004_add_quality_results.sql
-- Per-page quality validation results (Phase 19).

CREATE TABLE quality_results (
    id            TEXT PRIMARY KEY,
    page_id       TEXT NOT NULL,
    run_id        TEXT,
    status        TEXT NOT NULL,    -- 'ok' | 'suspicious' | 'failed'
    reason        TEXT NOT NULL,
    sample_path   TEXT,
    created_at    TEXT NOT NULL
);
CREATE INDEX idx_qr_page ON quality_results (page_id);
CREATE INDEX idx_qr_run_status ON quality_results (run_id, status);
