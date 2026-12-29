---
title: Arborescence de fichiers | Starlight
source_url: https://starlight.astro.build/fr/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:13.572610Z'
content_hash: eb44327caa8c54b3443936d9429e71207169a3d6e71352a4304591315b6699bd
breadcrumbs: []
parent: null
order: 164
license: null
---

# Arborescence de fichiers <a id="_top"></a>

Pour afficher la structure d’un répertoire avec des icônes de fichiers et des sous-répertoires repliables, utilisez le composant `<FileTree>`.
*Aperçu*

- astro.config.mjs un fichier **important**
- package.json
- README.md
- 

> **src**

  - 

> **components**

    - **Header.astro**
  - …
- 

> **pages/**

  - …

## Importation <a id="importation"></a>

```tsx
import { FileTree } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Affichez une arborescence de fichiers avec des icônes de fichiers et des sous-répertoires repliables en utilisant le composant `<FileTree>`.
Spécifiez la structure de vos fichiers et répertoires avec une [liste Markdown non ordonnée](https://www.markdownguide.org/basic-syntax/#unordered-lists) à l’intérieur de `<FileTree>`.
Créez un sous-répertoire à l’aide d’une liste imbriquée ou ajoutez un `/` à la fin d’un élément de liste pour l’afficher comme un répertoire sans contenu spécifique.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- astro.config.mjs- package.json- src  - components    - Header.astro    - Title.astro  - pages/
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- astro.config.mjs- package.json- src  - components    - Header.astro    - Title.astro  - pages/{% /filetree %}
```
*Aperçu*

- astro.config.mjs
- package.json
- 

> **src**

  - 

> **components**

    - Header.astro
    - Title.astro
  - 

> **pages/**

    - …

### Mettre en évidence les entrées <a id="mettre-en-évidence-les-entrées"></a>

Faites ressortir un fichier ou un répertoire en mettant son nom en gras, par exemple `**README.md**`.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - **Header.astro**    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - **Header.astro**    - Title.astro{% /filetree %}
```
*Aperçu*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### Ajouter des commentaires <a id="ajouter-des-commentaires"></a>

Ajoutez un commentaire à un fichier ou à un répertoire en ajoutant du texte après le nom.
La syntaxe de mise en forme Markdown, telle que le gras et l’italique, est prise en charge dans les commentaires.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro un fichier **important**    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro un fichier **important**    - Title.astro{% /filetree %}
```
*Aperçu*

- 

> **src**

  - 

> **components**

    - Header.astro un fichier **important**
    - Title.astro

### Ajouter des entrées fictives <a id="ajouter-des-entrées-fictives"></a>

Ajoutez des fichiers et des répertoires fictifs en utilisant soit `...` soit `…` comme nom.
Cela peut être utile pour indiquer à un lecteur qu’un dossier est censé contenir plus d’éléments sans les spécifier tous explicitement.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro    - …
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro    - …{% /filetree %}
```
*Aperçu*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### Échapper les caractères spéciaux <a id="échapper-les-caractères-spéciaux"></a>

Échappez les caractères spéciaux tels que les tirets bas ou les espaces dans les noms de fichiers en entourant le nom de fichier avec des accents graves.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- `__init__.py`- `Hello world.txt`- **`À LIRE EN PREMIER.md`**
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- `__init__.py`- `Hello world.txt`- **`À LIRE EN PREMIER.md`**{% /filetree %}
```
*Aperçu*

- `__init__.py`
- `Hello world.txt`
- **`À LIRE EN PREMIER.md`**

## Props de `<FileTree>` <a id="props-de-filetree"></a>

**Implémentation :** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
Le composant `<FileTree>` n’accepte aucune props.