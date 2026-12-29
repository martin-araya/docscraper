---
title: Code | Starlight
source_url: https://starlight.astro.build/fr/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:27.088665Z'
content_hash: 3130785cd01d11600cd12378ad210a3d2fb3776bcac291a47513b44dd19741fd
breadcrumbs: []
parent: null
order: 163
license: null
---

# Code <a id="_top"></a>

Le composant `<Code>` affiche du code avec coloration syntaxique.
Il est utile lorsque l’utilisation d’un [bloc de code Markdown](/fr/guides/authoring-content/#blocs-de-code) n’est pas possible, par exemple pour afficher des données provenant de sources externes comme des fichiers, des bases de données ou des API.
*Aperçu*

*exemple.md*

```md
## Bienvenue
Bonjour depuis **l'espace** !
```

## Importation <a id="importation"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## Utilisation <a id="utilisation"></a>

Utilisez le composant `<Code>` pour afficher du code avec coloration syntaxique, par exemple lorsque vous affichez du code provenant de sources externes.
Consultez la [documentation sur le « Composant Code » d’Expressive Code](https://expressive-code.com/key-features/code-component/) pour plus de détails sur l’utilisation du composant `<Code>` et la liste des props disponibles.
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log("Cela peut provenir d'un fichier ou d'un CMS !");`;export const fileName = 'exemple.js';export const highlights = ['fichier', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log(\"Cela peut provenir d'un fichier ou d'un CMS !\");"   lang="js"   title="exemple.js"   meta="'fichier' 'CMS'" /%}
```
*Aperçu*

*exemple.js*

```js
console.log("Cela peut provenir d'un fichier ou d'un CMS !");
```

### Afficher du code importé <a id="afficher-du-code-importé"></a>

Dans les fichiers MDX et les composants Astro, utilisez le [suffixe d’importation `?raw` de Vite](https://vite.dev/guide/assets#importing-asset-as-string) pour importer n’importe quel fichier de code sous forme de chaîne de caractères.
Vous pouvez ensuite passer cette chaîne importée au composant `<Code>` pour l’inclure dans votre page.
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*Aperçu*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## Props de `<Code>` <a id="props-de-code"></a>

**Implémentation :** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
Le composant `<Code>` accepte toutes les props documentées dans la [documentation sur le « Composant Code » d’Expressive Code](https://expressive-code.com/key-features/code-component/#available-props).