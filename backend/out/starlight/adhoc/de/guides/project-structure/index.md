---
title: Projektstruktur | Starlight
source_url: https://starlight.astro.build/de/guides/project-structure
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:34.903599Z'
content_hash: e1715c2197d51d4ebc18c8316d772227373f4e8b74044e4d6e2a7fd301cdf70c
breadcrumbs: []
parent: null
order: 70
license: null
---

# Projektstruktur <a id="_top"></a>

Diese Anleitung zeigt dir, wie ein Starlight-Projekt organisiert ist und was die verschiedenen Dateien in deinem Projekt tun.
Starlight-Projekte folgen im Allgemeinen der gleichen Datei- und Verzeichnisstruktur wie andere Astro-Projekte. Siehe [Astros Dokumentation zur Projektstruktur](https://docs.astro.build/de/basics/project-structure/) für weitere Details.
## Dateien und Verzeichnisse <a id="dateien-und-verzeichnisse"></a>

- `astro.config.mjs` - Die Astro-Konfigurationsdatei; enthält die Starlight-Integration und -Konfiguration.
- `src/content.config.ts` - Konfigurationsdatei für Content-Collections; fügt Starlights Frontmatter-Schema zu deinem Projekt hinzu.
- `src/content/docs/` - Inhaltsdateien. Starlight verwandelt jede `.md`-, `.mdx`- oder `.mdoc`-Datei in diesem Verzeichnis in eine Seite auf deiner Website.
- `src/content/i18n/` (optional) - Übersetzungsdaten zur Unterstützung der [Internationalisierung](/de/guides/i18n/).
- `src/` - Anderer Quellcode und Dateien (Komponenten, Styles, Bilder, etc.) für dein Projekt.
- `public/` - Statische Assets (Schriftarten, Favicon, PDFs, etc.), die nicht von Astro verarbeitet werden.

## Beispielhafte Projektinhalte <a id="beispielhafte-projektinhalte"></a>

Ein Starlight-Projektverzeichnis könnte wie folgt aussehen:
- 

> **public/**

  - favicon.svg
- 

> **src/**

  - 

> **assets/**

    - logo.svg
    - screenshot.jpg
  - 

> **components/**

    - CustomButton.astro
    - InteractiveWidget.jsx
  - 

> **content/**

    - 

> **docs/**

      - 

> **guides/**

        - 01-getting-started.md
        - 02-advanced.md
      - index.mdx
  - content.config.ts
- astro.config.mjs
- package.json
- tsconfig.json