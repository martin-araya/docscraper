---
title: Icônes | Starlight
source_url: https://starlight.astro.build/fr/components/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:33.031926Z'
content_hash: 49e10b5e07b89a5c3c4c782a36f1d6bc54a2c72c22f506c3085aeeb24798cac9
breadcrumbs: []
parent: null
order: 165
license: null
---

# Icônes <a id="_top"></a>

Pour afficher des icônes depuis un [ensemble d’icônes disponibles](/fr/reference/icons/#toutes-les-ic%C3%B4nes) avec Starlight, utilisez le composant `<Icon>`.
*Aperçu*

## Importation <a id="importation"></a>

```tsx
import { Icon } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Affichez une icône en utilisant le composant `<Icon>`.
Une icône requiert un attribut [`name`](#name) défini avec [une des icônes disponibles avec Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes) et peut éventuellement inclure un [`label`](#label) pour fournir un contexte aux lecteurs d’écran.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" /><Icon name="starlight" label="Le logo de Starlight" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" /%}{% icon name="starlight" label="Le logo de Starlight" /%}
```
*Aperçu*

### Personnaliser les icônes <a id="personnaliser-les-icônes"></a>

Les attributs [`size`](#size) et [`color`](#color) peuvent être utilisés pour ajuster l’apparence de l’icône en utilisant des unités et valeurs de couleur CSS.
L’attribut [`class`](#class) peut être utilisé pour ajouter des classes CSS personnalisées à l’icône.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" color="goldenrod" size="2rem" /><Icon name="rocket" color="var(--sl-color-text-accent)" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" color="goldenrod" size="2rem" /%}{% icon name="rocket" color="var(--sl-color-text-accent)" /%}
```
*Aperçu*

## Props de `<Icon>` <a id="props-de-icon"></a>

**Implémentation :** [`Icon.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Icon.astro)
Le composant `<Icon>` accepte les props suivants :
### `name` <a id="name"></a>

**Obligatoire**  

**Type :** [`StarlightIcon`](/fr/reference/icons/#type-starlighticon)
Le nom de l’icône à afficher correspondant à [une des icônes disponibles avec Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).
### `label` <a id="label"></a>

**Type :** `string`
Une étiquette optionnelle pour fournir un contexte aux technologies d’assistance, comme les lecteurs d’écran.
Quand l’attribut `label` n’est pas défini, l’icône sera complètement masquée des technologies d’assistance.
Dans ce cas, assurez-vous que le contexte reste compréhensible sans l’icône.
Par exemple, un lien contenant uniquement l’icône **doit** inclure l’attribut `label` pour être accessible, mais si un lien contient du texte et que l’icône est purement décorative, omettre l’attribut `label` peut avoir du sens.
### `size` <a id="size"></a>

**Type :** `string`
La taille de l’icône utilisant des unités CSS.
### `color` <a id="color"></a>

**Type :** `string`
La couleur de l’icône utilisant une valeur de couleur CSS.
### `class` <a id="class"></a>

**Type :** `string`
Classes CSS personnalisées à ajouter à l’icône.