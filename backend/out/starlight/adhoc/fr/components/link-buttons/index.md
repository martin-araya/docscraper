---
title: Boutons de liaison | Starlight
source_url: https://starlight.astro.build/fr/components/link-buttons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:03.632600Z'
content_hash: 501af37a0054575a06ff5a45200ed98dee9c3fe7d2e81277fafce6fe2f4791c9
breadcrumbs: []
parent: null
order: 166
license: null
---

# Boutons de liaison <a id="_top"></a>

Pour afficher des liens visuellement distincts qui appellent à l’action (également connus sous le nom de « call-to-action » ou « CTA » en anglais), utilisez le composant `<LinkButton>`.
*Aperçu*
[Lire la documentation](/fr/getting-started/)

## Importation <a id="importation"></a>

```tsx
import { LinkButton } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Utilisez le composant `<LinkButton>` pour afficher un lien visuellement distinct qui appelle à l’action.
Un bouton de liaison est utile pour diriger les utilisateurs vers le contenu le plus pertinent ou actionnable et est souvent utilisé sur les pages d’accueil.
Le composant `<LinkButton>` nécessite un attribut [`href`](#href).
Facultativement, personnalisez l’apparence du bouton de liaison en utilisant l’attribut [`variant`](#variant), qui peut être défini sur `primary` (la valeur par défaut), `secondary` ou `minimal`.
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton href="/fr/getting-started/">Mise en route</LinkButton><LinkButton href="/fr/reference/configuration/" variant="secondary">  Référence de configuration</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton href="/fr/getting-started/" %}Mise en route{% /linkbutton %}
{% linkbutton href="/fr/reference/configuration/" variant="secondary" %}Référence de configuration{% /linkbutton %}
```
*Aperçu*
[Mise en route](/fr/getting-started/)
[Référence de configuration](/fr/reference/configuration/)

### Ajouter des icônes aux boutons de liaison <a id="ajouter-des-icônes-aux-boutons-de-liaison"></a>

Incluez une icône dans un bouton de liaison en utilisant l’attribut [`icon`](#icon) défini avec [une des icônes disponibles avec Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).
L’attribut [`iconPlacement`](#iconplacement) peut être utilisé pour positionner l’icône avant le texte en le définissant sur `start` (par défaut à `end`).
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton  href="https://docs.astro.build/fr/"  variant="secondary"  icon="external"  iconPlacement="start">  Référence : Astro</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton   href="https://docs.astro.build/fr/"   variant="secondary"   icon="external"   iconPlacement="start" %}Référence : Astro{% /linkbutton %}
```
*Aperçu*
[Référence : Astro](https://docs.astro.build/fr/)

## Props de `<LinkButton>` <a id="props-de-linkbutton"></a>

**Implémentation :** [`LinkButton.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkButton.astro)
Le composant `<LinkButton>` accepte les props suivantes et également tout [autre attribut de l’élément `<a>`](https://developer.mozilla.org/fr/docs/Web/HTML/Element/a) :
### `href` <a id="href"></a>

**Obligatoire**  

**Type :** `string`
L’URL vers laquelle le bouton de liaison pointe.
### `variant` <a id="variant"></a>

**Type :** `'primary' | 'secondary' | 'minimal'`  

**Par défaut :** `'primary'`
L’apparence du bouton de liaison.
Définissez `primary` pour un lien qui appelle à l’action proéminent utilisant la couleur d’accentuation du thème, `secondary` pour un lien moins proéminent, ou `minimal` pour un lien avec un style minimal.
### `icon` <a id="icon"></a>

**Type :** `string`
Un bouton de liaison peut inclure un attribut `icon` défini avec [une des icônes disponibles avec Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).
### `iconPlacement` <a id="iconplacement"></a>

**Type :** `'start' | 'end'`  

**Par défaut :** `'end'`
Détermine la position de l’icône par rapport au texte du bouton de liaison.