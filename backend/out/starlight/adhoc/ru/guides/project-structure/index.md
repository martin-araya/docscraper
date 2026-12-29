---
title: Структура проекта | Starlight
source_url: https://starlight.astro.build/ru/guides/project-structure
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:59.266890Z'
content_hash: e0cfbc2d19b91f1b0cec2662ea948bfdd3726f1a67ccb61a48deb809ef4f7658
breadcrumbs: []
parent: null
order: 489
license: null
---

# Структура проекта <a id="_top"></a>

Это руководство покажет вам, как организован проект Starlight и какую роль выполняют различные файлы в вашем проекте.
Проекты Starlight, как правило, следуют той же структуре файлов и каталогов, что и другие проекты Astro. Подробнее смотрите в [документации по структуре проекта Astro](https://docs.astro.build/ru/basics/project-structure/).
## Файлы и папки <a id="файлы-и-папки"></a>

- `astro.config.mjs` — Файл конфигурации Astro; включает интеграцию и конфигурацию Starlight.
- `src/content.config.ts` — Файл конфигурации коллекций контента; добавляет метаданные (frontmatter) от Starlight в ваш проект.
- `src/content/docs/` — Файлы контента. Starlight преобразует каждый файл `.md`, `.mdx` или `.mdoc` в этом каталоге в страницу на вашем сайте.
- `src/content/i18n/` (по необходимости) — Данные перевода для поддержки [интернационализации](/ru/guides/i18n/).
- `src/` — Другой исходный код и файлы (компоненты, стили, изображения и т. д.) для вашего проекта.
- `public/` — Статические активы (шрифты, значки, PDF и т. д.), которые не будут обработаны Astro.

## Пример проекта <a id="пример-проекта"></a>

Директория проекта Starlight может выглядеть так:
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