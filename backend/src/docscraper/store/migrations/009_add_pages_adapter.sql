-- 009_add_pages_adapter.sql
-- Pages adapter tracking (Fase 43 — Bloque K).
--
-- Records which SiteConfig adapter produced each converted page so
-- /v1/audit/selectors/:tech can return a real per-adapter breakdown
-- instead of the "scraped but not converted" proxy that Fase 42 used.
--
-- The column is nullable: pages that pre-date this migration have
-- NULL, and pages whose SiteConfig was deleted also stay NULL.
-- The selectors endpoint counts them under "unknown_adapter".
--
-- Note: ``SiteConfig`` is a YAML-only Pydantic model (not persisted
-- in the DB), so we cannot backfill at the SQL level. The store's
-- ``run_convert`` handler writes ``adapter`` from the in-memory
-- SiteConfig loaded for the page's tech (see worker/handlers.py).
-- Pre-existing rows keep NULL until they are re-converted.

ALTER TABLE pages ADD COLUMN adapter TEXT NULL;

CREATE INDEX idx_pages_adapter ON pages (tech, adapter);
