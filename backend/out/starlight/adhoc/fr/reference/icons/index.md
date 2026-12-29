---
title: Référence des icônes | Starlight
source_url: https://starlight.astro.build/fr/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:07.882290Z'
content_hash: 72a635de12dc1b02b0737a19bff74ed8566208bb10c942db0d604d99b193dcd5
breadcrumbs: []
parent: null
order: 186
license: null
---

# Référence des icônes <a id="_top"></a>

Starlight fournit un ensemble d’icônes intégrées que vous pouvez afficher dans votre contenu en utilisant le composant `<Icon>`.
## Utiliser les icônes <a id="utiliser-les-icônes"></a>

Les icônes peuvent être affichées en utilisant le composant [`<Icon>`](/fr/components/icons/).
Elles sont également souvent utilisées dans d’autres composants, comme les [cartes](/fr/components/cards/) ou des paramètres comme les [actions de la section d’en-tête](/fr/reference/frontmatter/#hero).
## Type `StarlightIcon` <a id="type-starlighticon"></a>

Utilisez le type TypeScript `StarlightIcon` pour référencer les noms des [icônes disponibles avec Starlight](#toutes-les-ic%C3%B4nes).
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## Toutes les icônes <a id="toutes-les-icônes"></a>

Une liste de toutes les icônes disponibles est affichée ci-dessous avec leurs noms associés. Cliquez sur une icône pour copier son nom dans votre presse-papiers.