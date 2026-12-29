---
title: Badges | Starlight
source_url: https://starlight.astro.build/fr/components/badges
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:14.012584Z'
content_hash: 151d9ca282db2ab57493cda09a448ef14d7e780c8423250bded9cd160f204fc9
breadcrumbs: []
parent: null
order: 160
license: null
---

# Badges <a id="_top"></a>

Pour afficher de petits éléments d’information, tels qu’un statut ou une étiquette, utilisez le composant `<Badge>`.
*Aperçu*
Nouveau

## Importation <a id="importation"></a>

```tsx
import { Badge } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Affichez un badge en utilisant le composant `<Badge>` et passez le contenu que vous souhaitez afficher à l’attribut [`text`](#text) du composant `<Badge>`.
Par défaut, le badge utilisera la couleur d’accentuation du thème de votre site.
Pour utiliser une des couleurs de badge disponibles, définissez l’attribut [`variant`](#variant) à l’une des valeurs prises en charge.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Note" variant="note" />- <Badge text="Succès" variant="success" />- <Badge text="Astuce" variant="tip" />- <Badge text="Attention" variant="caution" />- <Badge text="Danger" variant="danger" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Note" variant="note" /%}- {% badge text="Succès" variant="success" /%}- {% badge text="Astuce" variant="tip" /%}- {% badge text="Attention" variant="caution" /%}- {% badge text="Danger" variant="danger" /%}
```
*Aperçu*

- 
Note

- 
Succès

- 
Astuce

- 
Attention

- 
Danger


### Utiliser différentes tailles <a id="utiliser-différentes-tailles"></a>

Utilisez l’attribut [`size`](#size) pour contrôler la taille du texte du badge.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Nouveau" size="small" />- <Badge text="Nouveau et amélioré" size="medium" />- <Badge text="Nouveau, amélioré et plus grand" size="large" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Nouveau" size="small" /%}- {% badge text="Nouveau et amélioré" size="medium" /%}- {% badge text="Nouveau, amélioré et plus grand" size="large" /%}
```
*Aperçu*

- 
Nouveau

- 
Nouveau et amélioré

- 
Nouveau, amélioré et plus grand


### Personnaliser les badges <a id="personnaliser-les-badges"></a>

Personnalisez les badges en utilisant n’importe quel autre attribut de l’élément `<span>` tel que `class` ou `style` avec du CSS personnalisé.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
<Badge text="Personnalisé" variant="success" style={{ fontStyle: 'italic' }} />
```
<!-- tab: Markdoc -->

```javascript
{% badge text="Personnalisé" variant="success" style="font-style: italic;" /%}
```
*Aperçu*
Personnalisé

## Props de `<Badge>` <a id="props-de-badge"></a>

**Implémentation :** [`Badge.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Badge.astro)
Le composant `<Badge>` accepte les props suivantes ainsi que [tous les autres attributs de l’élément `<span>`](https://developer.mozilla.org/fr/docs/Web/HTML/Global_attributes) :
### `text` <a id="text"></a>

**Obligatoire**  

**Type :** `string`
Le texte à afficher dans le badge.
### `variant` <a id="variant"></a>

**Type :** `'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'`  

**Par défaut :** `'default'`
La variante de couleur du badge à utiliser : `note` (bleu), `tip` (violet), `danger` (rouge), `caution` (orange), `success` (vert), ou `default` (couleur d’accentuation du thème).
### `size` <a id="size"></a>

**Type :** `'small' | 'medium' | 'large'`
Définit la taille du badge à afficher.