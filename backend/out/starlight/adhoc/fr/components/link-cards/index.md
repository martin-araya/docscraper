---
title: Cartes de liaison | Starlight
source_url: https://starlight.astro.build/fr/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:48.384196Z'
content_hash: 3a74611093cb9cb843092d5c4fe5f72f3a802b49d9f71765f4f4c12fa80dfbdf
breadcrumbs: []
parent: null
order: 167
license: null
---

# Cartes de liaison <a id="_top"></a>

Pour afficher des liens vers différentes pages de manière proéminente, utilisez le composant `<LinkCard>`.
*Aperçu*
[Personnaliser Starlight](/fr/guides/customization/)Apprenez à vous approprier votre site Starlight avec des styles personnalisés, des polices de caractères, et plus encore.

## Importation <a id="importation"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Affichez un lien en évidence en utilisant le composant `<LinkCard>`.
Chaque `<LinkCard>` nécessite un attribut [`title`](#title) ainsi qu’un attribut [`href`](#href).
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Création de contenu en Markdown"  href="/fr/guides/authoring-content/"/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="Création de contenu en Markdown"   href="/fr/guides/authoring-content/" /%}
```
*Aperçu*
[Création de contenu en Markdown](/fr/guides/authoring-content/)

### Ajouter une description à un lien <a id="ajouter-une-description-à-un-lien"></a>

Ajoutez une courte description à une carte de liaison en utilisant l’attribut [`description`](#description).
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Internationalisation"  href="/fr/guides/i18n/"  description="Configurer Starlight pour prendre en charge plusieurs langues."/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="Internationalisation"   href="/fr/guides/i18n/"   description="Configurer Starlight pour prendre en charge plusieurs langues." /%}
```
*Aperçu*
[Internationalisation](/fr/guides/i18n/)Configurer Starlight pour prendre en charge plusieurs langues.

### Grouper des cartes de liaison <a id="grouper-des-cartes-de-liaison"></a>

Affichez plusieurs cartes de liaison côte à côte lorsqu’il y a suffisamment d’espace en les regroupant à l’aide du composant [`<CardGrid>`](/fr/components/card-grids/).
Consultez le guide [« Grouper des cartes de liaison »](/fr/components/card-grids/#grouper-des-cartes-de-liaison) pour un exemple.
## Props de `<LinkCard>` <a id="props-de-linkcard"></a>

**Implémentation :** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
Le composant `<LinkCard>` accepte les props suivantes, ainsi que tous les autres [attributs de l’élément `<a>`](https://developer.mozilla.org/fr/docs/Web/HTML/Element/a) :
### `title` <a id="title"></a>

**Obligatoire**  

**Type :** `string`
Le titre de la carte de liaison à afficher.
### `href` <a id="href"></a>

**Obligatoire**  

**Type :** `string`
L’URL vers laquelle pointer lors d’une interaction avec la carte.
### `description` <a id="description"></a>

**Type :** `string`
Une description facultative à afficher sous le titre.