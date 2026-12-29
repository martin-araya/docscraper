---
title: Encarts | Starlight
source_url: https://starlight.astro.build/fr/components/asides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:10.669212Z'
content_hash: 56d8c8fb726e8287614232d53985e26aba3e543eb842fc5f1957c386cabbb1ac
breadcrumbs: []
parent: null
order: 159
license: null
---

# Encarts <a id="_top"></a>

Pour afficher des informations secondaires à côté du contenu principal d’une page, utilisez le composant `<Aside>`.
*Aperçu*

## Importation <a id="importation"></a>

```tsx
import { Aside } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Affichez un encart (également connus sous le nom de « admonition » ou « aside » en anglais) en utilisant le composant `<Aside>`.
Le composant `<Aside>` peut avoir un attribut facultatif [`type`](#type), qui contrôle la couleur, l’icône et le titre par défaut de l’encart.
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside>Un peu de contenu dans un encart.</Aside>
<Aside type="caution">Quelques mises en garde.</Aside>
<Aside type="tip">
D'autres contenus sont également pris en charge dans les encarts.
``` js// Un extrait de code, par exemple.```
</Aside>
<Aside type="danger">Ne communiquez votre mot de passe à personne.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside %}Un peu de contenu dans un encart.{% /aside %}
{% aside type="caution" %}Quelques mises en garde.{% /aside %}
{% aside type="tip" %}D'autres contenus sont également pris en charge dans les encarts.
``` js// Un extrait de code, par exemple.```{% /aside %}
{% aside type="danger" %}Ne communiquez votre mot de passe à personne.{% /aside %}
```
*Aperçu*

Starlight fournit également une syntaxe personnalisée pour afficher des encarts dans du contenu Markdown et MDX comme alternative au composant `<Aside>`.
Voir le guide [« Création de contenu en Markdown »](/fr/guides/authoring-content/#encarts) pour plus de détails sur la syntaxe personnalisée.
### Utiliser des titres personnalisés <a id="utiliser-des-titres-personnalisés"></a>

Remplacez les titres par défaut des encarts en utilisant l’attribut [`title`](#title).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="caution" title="Attention !">  Un encart d'avertissement *avec* un titre personnalisé.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="caution" title="Attention !" %}Un encart d'avertissement *avec* un titre personnalisé.{% /aside %}
```
*Aperçu*

### Utiliser des icônes personnalisées <a id="utiliser-des-icônes-personnalisées"></a>

Remplacez les icônes par défaut des encarts en utilisant l’attribut [`icon`](#icon) défini avec le nom de [l’une des icônes intégrées à Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="tip" icon="starlight">  Un encart d'astuce *avec* une icône personnalisée.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="tip" icon="starlight" %}Un encart d'astuce *avec* une icône personnalisée.{% /aside %}
```
*Aperçu*

## Props de `<Aside>` <a id="props-de-aside"></a>

**Implémentation :** [`Aside.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Aside.astro)
Le composant `<Aside>` accepte les props suivantes :
### `type` <a id="type"></a>

**Type :** `'note' | 'tip' | 'caution' | 'danger'`  

**Par défaut :** `'note'`
Le type d’encart à afficher :
- L’encart `note` (par défaut) est bleu et affiche une icône d’information.
- L’encart `tip` est violet et affiche une icône de fusée.
- L’encart `caution` est jaune et affiche une icône d’avertissement triangulaire.
- L’encart `danger` est rouge et affiche une icône d’avertissement octogonale.

### `title` <a id="title"></a>

**Type :** `string`
Le titre de l’encart à afficher.
Si `title` n’est pas défini, le titre par défaut du `type` de l’encart en cours sera utilisé.
### `icon` <a id="icon"></a>

**Type :** [`StarlightIcon`](/fr/reference/icons/#type-starlighticon)
Un encart peut inclure un attribut `icon` défini avec le nom de [l’une des icônes intégrées à Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).