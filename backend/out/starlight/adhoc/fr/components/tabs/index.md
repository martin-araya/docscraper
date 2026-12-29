---
title: Onglets | Starlight
source_url: https://starlight.astro.build/fr/components/tabs
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:44.890201Z'
content_hash: 3aaccf9f9618538381da23f64b65af9414c577379c5a9adac3e52f46d44c9995
breadcrumbs: []
parent: null
order: 169
license: null
---

# Onglets <a id="_top"></a>

Pour créer une interface à onglets, utilisez les composants `<Tabs>` et `<TabItem>`.
Des onglets sont utiles pour regrouper des informations équivalentes où un utilisateur n’a besoin de voir qu’une des options.
*Aperçu*

<!-- tab: Étoiles -->
Sirius, Véga, Bételgeuse
<!-- tab: Lunes -->
Io, Europe, Ganymède

## Importation <a id="importation"></a>

```tsx
import { Tabs, TabItem } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Affichez une interface à onglets en utilisant les composants `<Tabs>` et `<TabItem>`.
Chaque composant `<TabItem>` doit avoir un [`label`](#label) à afficher aux utilisateurs.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Étoiles">Sirius, Véga, Bételgeuse</TabItem>  <TabItem label="Lunes">Io, Europe, Ganymède</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Étoiles" %}Sirius, Véga, Bételgeuse{% /tabitem %}
{% tabitem label="Lunes" %}Io, Europe, Ganymède{% /tabitem %}{% /tabs %}
```
*Aperçu*

<!-- tab: Étoiles -->
Sirius, Véga, Bételgeuse
<!-- tab: Lunes -->
Io, Europe, Ganymède

### Synchroniser des onglets <a id="synchroniser-des-onglets"></a>

Conservez plusieurs groupes d’onglets synchronisés en ajoutant l’attribut [`syncKey`](#synckey).
Tous les composants `<Tabs>` avec la même valeur `syncKey` afficheront le même label actif.
Cela permet à votre lecteur de choisir une fois (par exemple, son système d’exploitation ou son gestionnaire de paquets) et de voir son choix persister en naviguant entre différentes pages.
Pour synchroniser des onglets liés, ajoutez une propriété `syncKey` identique à chaque composant `<Tabs>` et assurez-vous qu’ils utilisent tous les mêmes libellés avec le composant `<TabItem>` :
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
_Quelques étoiles :_
<Tabs syncKey="constellations">  <TabItem label="Orion">Bellatrix, Rigel, Bételgeuse</TabItem>  <TabItem label="Gémeaux">Pollux, Castor A, Castor B</TabItem></Tabs>
_Quelques exoplanètes :_
<Tabs syncKey="constellations">  <TabItem label="Orion">HD 34445 b, Gliese 179 b, Wasp-82 b</TabItem>  <TabItem label="Gémeaux">Pollux b, HAT-P-24b, HD 50554 b</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```text
_Quelques étoiles :_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}Bellatrix, Rigel, Bételgeuse{% /tabitem %}
{% tabitem label="Gémeaux" %}Pollux, Castor A, Castor B{% /tabitem %}{% /tabs %}
_Quelques exoplanètes :_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}HD 34445 b, Gliese 179 b, Wasp-82 b{% /tabitem %}
{% tabitem label="Gémeaux" %}Pollux b, HAT-P-24b, HD 50554 b{% /tabitem %}{% /tabs %}
```
*Aperçu*

*Quelques étoiles :*
<!-- tab: Orion -->
Bellatrix, Rigel, Bételgeuse
<!-- tab: Gémeaux -->
Pollux, Castor A, Castor B

*Quelques exoplanètes :*
<!-- tab: Orion -->
HD 34445 b, Gliese 179 b, Wasp-82 b
<!-- tab: Gémeaux -->
Pollux b, HAT-P-24b, HD 50554 b

### Ajouter des icônes aux onglets <a id="ajouter-des-icônes-aux-onglets"></a>

Incluez une icône dans un onglet en utilisant l’attribut [`icon`](#icon) défini avec [une des icônes disponibles avec Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes) pour afficher une icône à côté du libellé.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Étoiles" icon="star">    Sirius, Véga, Bételgeuse  </TabItem>  <TabItem label="Lunes" icon="moon">    Io, Europe, Ganymède  </TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Étoiles" icon="star" %}Sirius, Véga, Bételgeuse{% /tabitem %}
{% tabitem label="Lunes" icon="moon" %}Io, Europe, Ganymède{% /tabitem %}{% /tabs %}
```
*Aperçu*

<!-- tab: Étoiles -->

Sirius, Véga, Bételgeuse
<!-- tab: Lunes -->

Io, Europe, Ganymède
## Props de `<Tabs>` <a id="props-de-tabs"></a>

**Implémentation :** [`Tabs.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Tabs.astro)
Le composant `<Tabs>` regroupe plusieurs composants `<TabItem>` et accepte les props suivantes :
### `syncKey` <a id="synckey"></a>

**Type :** `string`
Une clé utilisée pour conserver plusieurs groupes d’onglets synchronisés sur plusieurs pages.
## Props de `<TabItem>` <a id="props-de-tabitem"></a>

**Implémentation :** [`TabItem.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/TabItem.astro)
Un ensemble d’onglets est composé d’onglets, chacun avec les props suivantes :
### `label` <a id="label"></a>

**Obligatoire**  

**Type :** `string`
Un onglet doit inclure un attribut `label` défini avec le texte qui sera affiché dans l’onglet.
### `icon` <a id="icon"></a>

**Type :** `string`
Chaque onglet peut inclure un attribut `icon` défini avec [une des icônes disponibles avec Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes) pour afficher une icône à côté du libellé.