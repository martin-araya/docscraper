---
title: Cartes | Starlight
source_url: https://starlight.astro.build/fr/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:23.841474Z'
content_hash: f0a3b64cd74fb32a935fb966e30f73f70e1b41580755a7b11e28e4f587ecb479
breadcrumbs: []
parent: null
order: 162
license: null
---

# Cartes <a id="_top"></a>

Pour afficher du contenu dans un cadre correspondant aux styles de Starlight, utilisez le composant `<Card>`.
*Aperçu*

Lunes
Io, Europe, Ganymède
## Importation <a id="importation"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Affichez une carte en utilisant le composant `<Card>` et fournissez un titre à la carte en utilisant la propriété [`title`](#title).
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Regardez-ça">  Contenu intéressant que vous souhaitez mettre en évidence.</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Regardez-ça" %}Contenu intéressant que vous souhaitez mettre en évidence.{% /card %}
```
*Aperçu*

Regardez-ça
Contenu intéressant que vous souhaitez mettre en évidence.
### Ajouter des icônes aux cartes <a id="ajouter-des-icônes-aux-cartes"></a>

Incluez une icône dans une carte en utilisant l’attribut [`icon`](#icon) défini avec le nom de [l’une des icônes intégrées à Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Étoiles" icon="star">  Sirius, Véga, Bételgeuse</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Étoiles" icon="star" %}Sirius, Véga, Bételgeuse{% /card %}
```
*Aperçu*

Étoiles
Sirius, Véga, Bételgeuse
### Grouper des cartes <a id="grouper-des-cartes"></a>

Affichez plusieurs cartes côte à côte lorsqu’il y a suffisamment d’espace en les regroupant à l’aide du composant [`<CardGrid>`](/fr/components/card-grids/).
Consultez le guide [« Grouper des cartes »](/fr/components/card-grids/#grouper-des-cartes) pour un exemple.
## Props de `<Card>` <a id="props-de-card"></a>

**Implémentation :** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
Le composant `<Card>` accepte les props suivantes :
### `title` <a id="title"></a>

**Obligatoire**  

**Type :** `string`
Le titre de la carte à afficher.
### `icon` <a id="icon"></a>

**Type :** `string`
Une carte peut inclure un attribut `icon` défini avec le nom de [l’une des icônes intégrées à Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).