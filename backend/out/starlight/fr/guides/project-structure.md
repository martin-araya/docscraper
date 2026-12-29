
# Structure du projet <a id="_top"></a>

Ce guide vous montrera comment un projet Starlight est organisé et ce que font les différents fichiers de votre projet.
Les projets Starlight suivent généralement la même structure de fichiers et de répertoires que les autres projets Astro. Voir [la documentation sur la structure des projets Astro](https://docs.astro.build/fr/basics/project-structure/) pour plus de détails.
## Fichiers et répertoires <a id="fichiers-et-répertoires"></a>

- `astro.config.mjs` — Le fichier de configuration d’Astro ; inclut l’intégration et la configuration de Starlight.
- `src/content.config.ts` — Fichier de configuration des collections de contenu ; ajoute les schémas du frontmatter de Starlight à votre projet.
- `src/content/docs/` — Fichiers de contenu. Starlight transforme chaque fichier `.md`, `.mdx` ou `.mdoc` de ce répertoire en une page de votre site.
- `src/content/i18n/` (optionnel) — Données de traduction pour prendre en charge l’[internationalisation](/fr/guides/i18n/).
- `src/` — Autre code source et fichiers (composants, styles, images, etc.) pour votre projet.
- `public/` — Ressources statiques (polices, favicon, PDF, etc.) qui ne seront pas traités par Astro.

## Exemple de contenu de projet <a id="exemple-de-contenu-de-projet"></a>

Un répertoire de projet Starlight peut ressembler à ceci :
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