---
title: Grilles de cartes | Starlight
source_url: https://starlight.astro.build/fr/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:36.002979Z'
content_hash: d61a551f563cf7f5f28689de15ac6dc76e344b68fe33b2f03e615018fab56e08
breadcrumbs: []
parent: null
order: 161
license: null
---

# Grilles de cartes <a id="_top"></a>

Pour regrouper plusieurs composants [`<Card>`](/fr/components/cards/) ou [`<LinkCard>`](/fr/components/link-cards/) dans une grille, utilisez le composant `<CardGrid>`.
*Aperçu*

Étoiles
Sirius, Véga, Bételgeuse
Lunes
Io, Europe, Ganymède
## Importation <a id="importation"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

### Grouper des cartes <a id="grouper-des-cartes"></a>

Affichez plusieurs composants [`<Card>`](/fr/components/cards/) côte à côte lorsqu’il y a suffisamment d’espace en les regroupant à l’aide du composant `<CardGrid>`.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="Regardez-ça" icon="open-book">    Contenu intéressant que vous souhaitez mettre en évidence.  </Card>  <Card title="Et autre chose" icon="information">    Plus d'informations que vous souhaitez partager.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="Regardez-ça" icon="open-book" %}Contenu intéressant que vous souhaitez mettre en évidence.{% /card %}
{% card title="Et autre chose" icon="information" %}Plus d'informations que vous souhaitez partager.{% /card %}{% /cardgrid %}
```
*Aperçu*

Regardez-ça
Contenu intéressant que vous souhaitez mettre en évidence.
Et autre chose
Plus d’informations que vous souhaitez partager.
### Grouper des cartes de liaison <a id="grouper-des-cartes-de-liaison"></a>

Affichez plusieurs composants [`<LinkCard>`](/fr/components/link-cards/) côte à côte lorsqu’il y a suffisamment d’espace en les regroupant à l’aide du composant `<CardGrid>`.
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard    title="Création de contenu en Markdown"    href="/fr/guides/authoring-content/"  />  <LinkCard title="Composants" href="/fr/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard   title="Création de contenu en Markdown"   href="/fr/guides/authoring-content/" /%}
{% linkcard title="Composants" href="/fr/components/using-components/" /%}{% /cardgrid %}
```
*Aperçu*
[Création de contenu en Markdown](/fr/guides/authoring-content/)
[Composants](/fr/components/using-components/)

### Décaler des cartes <a id="décaler-des-cartes"></a>

Décalez la deuxième colonne de la grille verticalement pour ajouter un intérêt visuel en ajoutant l’attribut [`stagger`](#stagger) au composant `<CardGrid>`.
Cet attribut est utile sur votre page d’accueil pour afficher les principales fonctionnalités de votre projet.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="Regardez-ça" icon="open-book">    Contenu intéressant que vous souhaitez mettre en évidence.  </Card>  <Card title="Et autre chose" icon="information">    Plus d'informations que vous souhaitez partager.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="Regardez-ça" icon="open-book" %}Contenu intéressant que vous souhaitez mettre en évidence.{% /card %}
{% card title="Et autre chose" icon="information" %}Plus d'informations que vous souhaitez partager.{% /card %}{% /cardgrid %}
```
*Aperçu*

Regardez-ça
Contenu intéressant que vous souhaitez mettre en évidence.
Et autre chose
Plus d’informations que vous souhaitez partager.
## Props de `<CardGrid>` <a id="props-de-cardgrid"></a>

**Implémentation :** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
Le composant `<CardGrid>` accepte les props suivantes :
### `stagger` <a id="stagger"></a>

**Type :** `boolean`
Définit si les cartes de la grille doivent être décalées ou non.