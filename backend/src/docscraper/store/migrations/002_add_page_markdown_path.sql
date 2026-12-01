-- 002_add_page_markdown_path.sql
-- Track the on-disk location of the converted Markdown for each scraped page.
-- Nullable: pages that have not been converted yet (e.g. scraping in
-- progress) keep ``markdown_path = NULL``. The ``docscraper convert``
-- command (Fase 10) sets this column after a successful conversion.

ALTER TABLE pages ADD COLUMN markdown_path TEXT;
