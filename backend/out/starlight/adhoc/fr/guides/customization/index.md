---
title: Personnaliser Starlight | Starlight
source_url: https://starlight.astro.build/fr/guides/customization
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:18.301832Z'
content_hash: 73ccf3ee548656092ef45fe03763dffd9211d255d35ef46b4da81033d24accb2
breadcrumbs: []
parent: null
order: 175
license: null
---

# Personnaliser Starlight <a id="_top"></a>

Starlight propose par défaut un style et des fonctionnalités pragmatiques, vous pouvez donc démarrer rapidement sans configuration nécessaire.
Lorsque vous souhaitez commencer à personnaliser l’apparence de votre site Starlight, ce guide vous accompagne.
## Ajouter votre logo <a id="ajouter-votre-logo"></a>

L’ajout d’un logo personnalisé à l’en-tête du site est un moyen rapide d’ajouter votre image de marque personnelle à un site Starlight.
1. Ajoutez votre fichier logo au répertoire `src/assets/` :
src/
assets/
**mon-logo.svg**content/…astro.config.mjs
2. Ajoutez le chemin vers votre logo à votre option de configuration Starlight [`logo.src`](/fr/reference/configuration/#logo) dans `astro.config.mjs` :

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs Avec Mon Logo',      logo: {        src: './src/assets/mon-logo.svg',      },    }),  ],});
```

Par défaut, le logo sera affiché à côté du nom de votre site (option `title` dans la configuration).
Si l’image de votre logo inclut déjà le titre du site, vous pouvez masquer visuellement le texte du titre en définissant l’option `replacesTitle` à `true`.
Le texte du titre (`title`) le texte sera toujours inclus pour les lecteurs d’écran afin que l’en-tête reste accessible.
```js
starlight({  title: 'Docs Avec Mon Logo',  logo: {    src: './src/assets/mon-logo.svg',    replacesTitle: true,  },}),
```

### Variantes claires et sombres de votre logo <a id="variantes-claires-et-sombres-de-votre-logo"></a>

Vous pouvez afficher différentes versions de votre logo en modes clair et sombre.
1. Ajouter un fichier image pour chaque variante dans `src/assets/` :
src/
assets/
**logo-clair.svg****logo-sombre.svg**content/…astro.config.mjs
2. Ajouter les chemins vers vos variantes de logo dans les options `light` (clair) et `dark` (sombre) en remplacement de l’option `src` dans `astro.config.mjs` :

```js
starlight({  title: 'Docs Avec Mon Logo',  logo: {    light: './src/assets/logo-clair.svg',    dark: './src/assets/logo-sombre.svg',  },}),
```

## Activer un plan de site <a id="activer-un-plan-de-site"></a>

Starlight possède une prise en charge intégrée pour la génération d’un plan de site. Activez la génération du plan de site en définissant votre URL comme `site` dans `astro.config.mjs` :
*astro.config.mjs*

```js
export default defineConfig({  site: 'https://stargazers.club',  integrations: [starlight({ title: 'Site avec un plan de site' })],});
```

Apprenez comment [ajouter un lien du plan de site au fichier `robots.txt`](https://docs.astro.build/fr/guides/integrations-guide/sitemap/#lien-vers-le-plan-du-site-dans-le-fichier-robotstxt) dans la documentation d’Astro.
## Mise en page <a id="mise-en-page"></a>

Par défaut, les pages Starlight utilisent une mise en page avec une barre latérale de navigation globale et une table des matières qui affiche les en-têtes de la page courante.
Vous pouvez appliquer une mise en page plus large sans barres latérales en définissant [`template: splash`](/fr/reference/frontmatter/#template) dans le frontmatter de votre page.
Cela fonctionne particulièrement bien pour les pages d’atterissage et vous pouvez le voir en action sur la [page d’accueil de ce site](/fr/).
*src/content/docs/index.md*

```md
---title: Ma page d’atterissagetemplate: splash---
```

## Table des matières <a id="table-des-matières"></a>

Starlight affiche une table des matières sur chaque page pour permettre aux lecteurs d’accéder plus facilement à la section qu’ils recherchent.
Vous pouvez personnaliser - ou même désactiver - la table des matières globalement dans l’intégration Starlight ou page par page dans votre frontmatter.
Par défaut, les en-têtes `<h2>` et `<h3>` sont inclus dans la table des matières. Modifiez les niveaux des en-têtes à inclure à l’échelle du site à l’aide des options `minHeadingLevel` et `maxHeadingLevel` dans votre option de configuration [globale `tableOfContents`](/fr/reference/configuration/#tableofcontents). Remplacez ces valeurs par défaut sur une page individuelle en ajoutant les propriétés [frontmatter `tableOfContents`](/fr/reference/frontmatter/#tableofcontents) correspondantes :
<!-- tab: Frontmatter -->

```md
---title: Page avec seulement les H2s dans la table des matièrestableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```
<!-- tab: Configuration globale -->

```js
defineConfig({  integrations: [    starlight({      title: 'Site avec une configuration de table des matières personnalisée',      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },    }),  ],});
```

Désactivez la table des matières complètement en définissant l’option `tableOfContents` à `false` :
<!-- tab: Frontmatter -->

```md
---title: Page sans table des matièrestableOfContents: false---
```
<!-- tab: Configuration globale -->

```js
defineConfig({  integrations: [    starlight({      title: 'Site avec la table des matières désactivée globalement',      tableOfContents: false,    }),  ],});
```

## Liens sociaux <a id="liens-sociaux"></a>

Starlight prend en charge par défaut l’ajout de liens vers vos comptes de médias sociaux dans l’en-tête du site via l’option [`social`](/fr/reference/configuration/#social) dans l’intégration Starlight.
Chaque entrée dans le tableau `social` doit être un objet avec trois propriétés :
- `icon` : une des [icônes intégrées à Starlight](/fr/reference/icons/), par exemple `"github"`.
- `label` : une étiquette utilisée pour l’accessibilité, par exemple `"GitHub"`.
- `href` : l’URL du lien, par exemple `"https://github.com/withastro/starlight"`.

L’exemple suivant ajoute des liens vers le Discord d’Astro et le dépôt GitHub de Starlight :
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Site avec des liens sociaux',      social: [        { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },        {          icon: 'github',          label: 'GitHub',          href: 'https://github.com/withastro/starlight',        },      ],    }),  ],});
```

## Liens d’édition de page <a id="liens-dédition-de-page"></a>

Starlight peut afficher un lien « Modifier cette page » dans le pied de page de chaque page.
Cela permet au lecteur de trouver facilement le fichier à modifier pour améliorer vos documents.
Pour les projets open source en particulier, cela peut aider à encourager les contributions de votre communauté.
Pour activer les liens de modification, définissez l’option de configuration  en lui assignant l’URL utilisée pour modifier votre dépôt dans la configuration de l’intégration Starlight.
La valeur de `editLink.baseUrl` sera automatiquement ajoutée au chemin d’accès vers la page actuelle pour former le lien d’édition complet.
Les formes d’URL les plus courantes incluent :
- GitHub : `https://github.com/NOM_UTILISATEUR/NOM_DU_DEPOT/edit/NOM_DE_LA_BRANCHE/`
- GitLab : `https://gitlab.com/NOM_UTILISATEUR/NOM_DU_DEPOT/-/edit/NOM_DE_LA_BRANCHE/`

Si votre projet Starlight ne se trouve pas à la racine de votre dépôt, incluez le chemin d’accès au projet à la fin de l’URL de base.
Cet exemple montre le lien d’édition configuré pour les documents Starlight, qui se trouvent dans le sous-répertoire `docs/` sur la branche `main` du dépôt `withastro/starlight` sur GitHub :
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Sites avec liens d’édition de page',      editLink: {        baseUrl: 'https://github.com/withastro/starlight/edit/main/docs/',      },    }),  ],});
```

## Page 404 personnalisée <a id="page-404-personnalisée"></a>

Les sites Starlight affichent par défaut une simple page 404.
Vous pouvez personnaliser cela en ajoutant un fichier `404.md` (ou `404.mdx`) à votre répertoire `src/content/docs/` :
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **404.md**
      - index.md
- astro.config.mjs

Vous pouvez utiliser toutes les techniques de mise en page et de personnalisation de Starlight dans votre page 404. Par exemple, la page 404 par défaut utilise la [mise en page `splash`](#mise-en-page) et le composant [`hero`](/fr/reference/frontmatter/#hero) dans son frontmatter :
*src/content/docs/404.md*

```md
---title: '404'template: splasheditUrl: falsehero:  title: '404'  tagline: Page introuvable. Vérifiez l’URL ou essayez la barre de recherche.---
```

### Désactiver la page 404 par défaut <a id="désactiver-la-page-404-par-défaut"></a>

Si votre projet nécessite une mise en page entièrement personnalisée pour votre page 404, vous pouvez créer une route `src/pages/404.astro` et définir l’option de configuration [`disable404Route`](/fr/reference/configuration/#disable404route) pour désactiver la route par défaut de Starlight :
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Documentation avec 404 personnalisée',      disable404Route: true,    }),  ],});
```

## Polices personnalisées <a id="polices-personnalisées"></a>

Par défaut, Starlight utilise des polices sans empattement disponibles en local sur la machine du visiteur pour tout les textes.
Cela garantit que la documentation se charge rapidement dans une police familière à chaque utilisateur, sans nécessiter de bande passante supplémentaire pour télécharger des fichiers de police volumineux.
Si vous souhaitez ajouter une police personnalisée à votre site Starlight, vous pouvez configurer les polices à utiliser dans des fichiers CSS personnalisés ou avec toute autre [technique de style Astro](https://docs.astro.build/fr/guides/styling/).
### Configurer les polices <a id="configurer-les-polices"></a>

Si vous avez déjà des fichiers de polices, suivez le [guide de configuration locale](#configurer-les-polices-localement).
Pour utiliser Google Fonts, suivez le [Guide de configuration de Fontsource](#configurer-les-polices-avec-fontsource).
#### Configurer les polices localement <a id="configurer-les-polices-localement"></a>

1. Ajoutez vos fichiers de polices dans un répertoire `src/fonts/` et créez un fichier `font-face.css` vide :
src/
content/…fonts/
**PolicePersonnalisee.woff2****font-face.css**astro.config.mjs
2. Ajoutez une [déclaration `@font-face`](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face) pour chacune de vos polices dans `src/fonts/font-face.css`.
Utilisez le chemin relatif vers le fichier de police dans la fonction `url()`.

*src/fonts/font-face.css*

```css
@font-face {  font-family: 'Police Personnalisee';  /* Utilisez le chemin relatif vers le fichier de police dans la fonction `url()`. */  src: url('./PolicePersonnalisee.woff2') format('woff2');  font-weight: normal;  font-style: normal;  font-display: swap;}
```
3. Ajoutez le chemin de votre fichier `font-face.css` au tableau `customCss` de Starlight dans `astro.config.mjs` :

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Site avec polices personnalisées',      customCss: [        // Chemin relatif vers votre fichier CSS @font-face.        '/src/fonts/font-face.css',      ],    }),  ],});
```

#### Configurer les polices avec Fontsource <a id="configurer-les-polices-avec-fontsource"></a>

Le projet [Fontsource](https://fontsource.org/) simplifie l’utilisation des polices Google et d’autres polices open source.
Il fournit des modules npm que vous pouvez installer pour les polices que vous souhaitez utiliser et inclut des fichiers CSS prêts à l’emploi à ajouter à votre projet.
1. Trouvez la police que vous souhaitez utiliser dans le [catalogue de Fontsource](https://fontsource.org/).
Cet exemple utilisera [IBM Plex Serif](https://fontsource.org/fonts/ibm-plex-serif).
2. Installez le paquet pour la police choisie.
Vous pouvez trouver le nom du paquet en cliquant sur « Installer » sur la page de police Fontsource.
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @fontsource/ibm-plex-serif``pnpm add @fontsource/ibm-plex-serif``yarn add @fontsource/ibm-plex-serif`
3. Ajoutez les fichiers CSS Fontsource au tableau `customCss` de Starlight dans `astro.config.mjs` :

Fontsource fournit plusieurs fichiers CSS pour chaque police. Consultez la [documentation Fontsource](https://fontsource.org/docs/getting-started/install#4-weights-and-styles) sur l’inclusion de différentes graisses et styles pour comprendre lesquels utiliser.

*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import starlight from "@astrojs/starlight";
export default defineConfig({  integrations: [    starlight({      title: "Site avec polices personnalisées Fontsource",      customCss: [        // Fichiers Fontsource pour les graisses regular et semi-bold.        "@fontsource/ibm-plex-serif/400.css",        "@fontsource/ibm-plex-serif/600.css",      ],    }),  ],});
```

### Utiliser vos polices personnalisées <a id="utiliser-vos-polices-personnalisées"></a>

Une fois configurée, pour appliquer votre police personnalisée à votre site, utilisez le nom de la police que vous avez choisie dans un [fichier CSS personnalisé](/fr/guides/css-and-tailwind/#styles-css-personnalis%C3%A9s).
Par exemple, pour remplacer la police par défaut de Starlight partout, définissez la propriété personnalisée `--sl-font` :
*src/styles/custom.css*

```css
:root {  --sl-font: 'IBM Plex Serif', serif;}
```

Vous pouvez également écrire du CSS plus ciblé si vous souhaitez appliquer votre police de manière plus sélective.
Par exemple, pour définir uniquement une police sur le contenu principal, mais pas sur les barres latérales :
*src/styles/custom.css*

```css
main {  font-family: 'IBM Plex Serif', serif;}
```

Suivez les [instructions de CSS personnalisé](/fr/guides/css-and-tailwind/#styles-css-personnalis%C3%A9s) pour ajouter vos styles à votre site.