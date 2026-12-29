---
title: Référence de configuration | Starlight
source_url: https://starlight.astro.build/fr/reference/configuration
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:08.423868Z'
content_hash: 22be60251c8c7db7d1f527fdf6af0467b581a2abb10a1fbe918cdbe10c3cc159
breadcrumbs: []
parent: null
order: 184
license: null
---

# Référence de configuration <a id="_top"></a>

## Configuration de l’intégration `starlight` <a id="configuration-de-lintégration-starlight"></a>

Starlight est une intégration basée sur le framework web [Astro](https://astro.build). Vous pouvez configurer votre projet dans le fichier de configuration `astro.config.mjs` :
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Mon ravissant site de docs',    }),  ],});
```

Vous pouvez passer les options suivantes à l’intégration `starlight`.
### `title` (obligatoire) <a id="title-obligatoire"></a>

**Type :** `string | Record<string, string>`
Définissez le titre de votre site web. Il sera utilisé dans les métadonnées et dans le titre de l’onglet du navigateur.
La valeur peut être une chaîne de caractères, ou pour les sites multilingues, un objet avec des valeurs pour chacune des différentes locales.
Lorsque vous utilisez la forme objet, les clés doivent être des étiquettes d’identification BCP-47 (par exemple `fr`, `ar`, ou `zh-CN`) :
```ts
starlight({  title: {    fr: 'Mon ravissant site de docs',    de: 'Meine bezaubernde Dokumentationsseite',  },});
```

### `description` <a id="description"></a>

**Type :** `string`
Définissez la description de votre site web. Utilisée dans les métadonnées partagées avec les moteurs de recherche dans la balise `<meta name="description">` si `description` n’est pas définie dans le frontmatter d’une page.
### `logo` <a id="logo"></a>

**Type :** [`LogoConfig`](#logoconfig)
Définit une image de logo à afficher dans la barre de navigation à côté ou à la place du titre du site. Vous pouvez soit définir une seule propriété `src`, soit définir des sources d’images séparées pour `light` et `dark`.
```js
starlight({  logo: {    src: './src/assets/my-logo.svg',  },});
```

#### `LogoConfig` <a id="logoconfig"></a>

```ts
type LogoConfig = { alt?: string; replacesTitle?: boolean } & (  | { src: string }  | { light: string; dark: string });
```

### `tableOfContents` <a id="tableofcontents"></a>

**Type :** `false | { minHeadingLevel?: number; maxHeadingLevel?: number }`  

**Par défaut :** `{ minHeadingLevel: 2, maxHeadingLevel: 3 }`
Configurez la table des matières affichée à droite de chaque page. Par défaut, les en-têtes `<h2>` et `<h3>` seront inclus dans cette table des matières.
### `editLink` <a id="editlink"></a>

**Type :** `{ baseUrl: string }`
Active les liens « Modifier cette page » en définissant l’URL de base qu’ils doivent utiliser. Le lien final sera `editLink.baseUrl` + le chemin de la page actuelle. Par exemple, pour permettre l’édition de pages dans le dépôt `withastro/starlight` sur GitHub :
```js
starlight({  editLink: {    baseUrl: 'https://github.com/withastro/starlight/edit/main/',  },});
```

Avec cette configuration, une page `/introduction` aurait un lien d’édition pointant vers `https://github.com/withastro/starlight/edit/main/src/content/docs/introduction.md`.
### `sidebar` <a id="sidebar"></a>

**Type :** [`SidebarItem[]`](#sidebaritem)
Configure les éléments de navigation de la barre latérale de votre site.
Une barre latérale est un tableau de liens, de groupes de liens et d’entrées générées automatiquement.
Les éléments de la barre latérale sont définis en utilisant l’une des propriétés suivantes :
- `link` — un lien vers une URL spécifique, par exemple `'/home'` ou `'https://example.com'`. Un lien doit également avoir une étiquette (`label`).
- `slug` — une référence à une page interne, par exemple `'guides/getting-started'`. Le titre de la page liée sera utilisé comme étiquette par défaut.
- `items` — un tableau contenant d’autres liens, sous-groupes et entrées générées automatiquement pour la barre latérale. Un groupe doit également avoir une étiquette (`label`).
- `autogenerate` — un objet spécifiant un répertoire de votre documentation à partir duquel générer automatiquement des liens et des sous-groupes. Les entrées générées automatiquement peuvent être placées dans le tableau `items` d’un groupe.

Les liens internes peuvent également être spécifiés sous forme de chaîne de caractères au lieu d’un objet avec une propriété `slug`.
```js
starlight({  sidebar: [    // Un lien unique étiqueté « Accueil ».    { label: 'Accueil', link: '/' },    // Un groupe étiqueté « Débuter ici » contenant quatre liens.    {      label: 'Débuter ici',      items: [        // Utilisation de `slug` pour les liens internes.        { slug: 'intro' },        { slug: 'installation' },        // Ou la forme simplifiée pour les liens internes.        'tutorial',        'next-steps',      ],    },    // Un groupe liant toutes les pages présentes dans le répertoire reference.    {      label: 'Référence',      items: [{ autogenerate: { directory: 'reference' } }],    },  ],});
```

#### Tri <a id="tri"></a>

Les groupes de barres latérales générées automatiquement sont triés par nom de fichier et par ordre alphabétique.
Par exemple, une page générée à partir de `astro.md` apparaîtrait au-dessus de la page de `starlight.md`.
#### Groupes rétractables <a id="groupes-rétractables"></a>

Les groupes de liens sont développés par défaut. Vous pouvez modifier ce comportement en définissant la propriété `collapsed` d’un groupe sur `true`.
Les sous-groupes générés automatiquement sont également développés par défaut. Définissez la propriété `autogenerate.collapsed` pour les rétracter.
```js
sidebar: [  // Un groupe rétractable de liens.  {    label: 'Liens rétractés',    collapsed: true,    items: ['intro', 'next-steps'],  },  // Un groupe développé contenant des sous-groupes générés automatiquement rétractés.  {    label: 'Référence',    items: [      {        autogenerate: {          directory: 'reference',          collapsed: true,        },      },    ],  },],
```

#### Traduire les étiquettes <a id="traduire-les-étiquettes"></a>

Si votre site est multilingue, le `label` de chaque élément est considéré comme étant dans la locale par défaut. Vous pouvez définir une propriété `translations` pour fournir des étiquettes pour les autres langues prises en charge :
```js
sidebar: [  // Un exemple de barre latérale avec des étiquettes traduites en portugais brésilien.  {    label: 'Commencer ici',    translations: { 'pt-BR': 'Comece Aqui' },    items: [      {        label: 'Bien démarrer',        translations: { 'pt-BR': 'Introdução' },        link: '/getting-started',      },      {        label: 'Structure du projet',        translations: { 'pt-BR': 'Estrutura de Projetos' },        link: '/structure',      },    ],  },];
```

#### `SidebarItem` <a id="sidebaritem"></a>

```ts
type SidebarItem =  | string  | ({      translations?: Record<string, string>;      badge?: string | BadgeConfig;    } & (      | {          // Lien          link: string;          label: string;          attrs?: Record<string, string | number | boolean | undefined>;        }      | {          // Lien interne          slug: string;          label?: string;          attrs?: Record<string, string | number | boolean | undefined>;        }      | {          // Groupe de liens          label: string;          items: SidebarItem[];          collapsed?: boolean;        }    ))  | {      // Liens et sous-groupes générés automatiquement      autogenerate: {        directory: string;        collapsed?: boolean;        attrs?: Record<string, string | number | boolean | undefined>;      };    };
```

#### `BadgeConfig` <a id="badgeconfig"></a>

```ts
interface BadgeConfig {  text: string;  variant?: 'note' | 'tip' | 'caution' | 'danger' | 'success' | 'default';  class?: string;}
```

### `locales` <a id="locales"></a>

**Type :** `{ [dir: string]: LocaleConfig }`
[Configurez l’internationalisation (i18n)](/fr/guides/i18n/) de votre site en définissant les `locales` prises en charge.
Chaque entrée doit utiliser comme clé le répertoire dans lequel les fichiers de cette langue sont sauvegardés.
```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Site',      // Définit l'anglais comme langue par défaut pour ce site.      defaultLocale: 'en',      locales: {        // Documentation en anglais située dans `src/content/docs/en/`        en: {          label: 'English',        },        // Documentation en Chinois simplifié située dans `src/content/docs/zh-cn/`        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },        // Documentation en Arabe située dans `src/content/docs/ar/`        ar: {          label: 'العربية',          dir: 'rtl',        },      },    }),  ],});
```

#### `LocaleConfig` <a id="localeconfig"></a>

```ts
interface LocaleConfig {  label: string;  lang?: string;  dir?: 'ltr' | 'rtl';}
```

Vous pouvez définir les options suivantes pour chaque locale :
##### `label` (obligatoire) <a id="label-obligatoire"></a>

**Type :** `string`
L’étiquette de cette langue à afficher aux utilisateurs, par exemple dans le sélecteur de langue. Le plus souvent, il s’agit du nom de la langue tel qu’un utilisateur de cette langue s’attendrait à le lire, par exemple `"English"`, `"العربية"`, ou `"简体中文"`.
##### `lang` <a id="lang"></a>

**Type :** `string`
L’étiquette d’identification BCP-47 pour cette langue, par exemple `"en"`, `"ar"`, ou `"zh-CN"`. Si elle n’est pas définie, le nom du répertoire de la langue sera utilisé par défaut. Les étiquettes de langue avec des sous-étiquettes régionales (par exemple `"pt-BR"` ou `"en-US"`) utiliseront les traductions de l’interface utilisateur intégrées pour leur langue de base si aucune traduction spécifique à la région n’est trouvée.
##### `dir` <a id="dir"></a>

**Type :** `'ltr' | 'rtl'`
Le sens d’écriture de cette langue ; `"ltr"` pour gauche à droite (par défaut) ou `"rtl"` pour droite à gauche.
#### Locale racine <a id="locale-racine"></a>

Vous pouvez servir la langue par défaut sans répertoire `/lang/` en définissant une locale avec la clé `root` :
```js
starlight({  locales: {    root: {      label: 'English',      lang: 'en',    },    fr: {      label: 'Français',    },  },});
```

Par exemple, cela vous permet de servir `/getting-started/` comme une route anglaise et d’utiliser `/fr/getting-started/` comme la page française équivalente.
### `defaultLocale` <a id="defaultlocale"></a>

**Type :** `string`
Définit la langue par défaut pour ce site.
La valeur doit correspondre à l’une des clés de votre objet [`locales`](#locales).
(Si votre langue par défaut est votre [locale racine](#locale-racine), vous pouvez sauter cette étape).
La locale par défaut sera utilisée pour fournir un contenu de remplacement lorsque les traductions sont manquantes.
### `social` <a id="social"></a>

**Type :** `Array<{ label: string; icon: StarlightIcon; href: string }>`
Détails optionnels sur les comptes de médias sociaux pour ce site.
Chaque entrée sera affichée sous forme de lien iconisé dans l’en-tête du site.
```js
starlight({  social: [    { icon: 'codeberg', label: 'Codeberg', href: 'https://codeberg.org/knut' },    { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },    { icon: 'github', label: 'GitHub', href: 'https://github.com/withastro' },    { icon: 'gitlab', label: 'GitLab', href: 'https://gitlab.com/delucis' },    { icon: 'mastodon', label: 'Mastodon', href: 'https://m.webtoo.ls/@astro' },  ],}),
```

### `customCss` <a id="customcss"></a>

**Type :** `string[]`
Fournit des fichiers CSS pour personnaliser l’aspect et la convivialité de votre site Starlight.
Prend en charge les fichiers CSS locaux relatifs à la racine de votre projet, par exemple `'./src/custom.css'`, et les CSS que vous avez installés en tant que module npm, par exemple `'@fontsource/roboto'`.
```js
starlight({  customCss: ['./src/custom-styles.css', '@fontsource/roboto'],});
```

### `markdown` <a id="markdown"></a>

**Type :** `{ headingLinks?: boolean; processedDirs?: string[] }`  

**Par défaut :** `{ headingLinks: true, processedDirs: [] }`
Configure le traitement de contenu Markdown par Starlight.
#### `headingLinks` <a id="headinglinks"></a>

**Type :** `boolean`  

**Par défaut :** `true`
Définit si les en-têtes sont affichés avec des liens d’ancrage cliquables ou non.
```js
starlight({  markdown: {    // Désactive les liens d'ancrage cliquables pour les en-têtes.    headingLinks: false,  },}),
```

#### `processedDirs` <a id="processeddirs"></a>

**Type :** `string[]`  

**Par défaut :** `[]`
Définit les répertoires supplémentaires contenant les fichiers qui doivent être ajoutés à la chaîne de traitement Markdown de Starlight.
Par défaut, seuls les contenus Markdown et MDX chargés à l’aide de [`docsLoader()`](/fr/reference/configuration/#docsloader) de Starlight sont traités.
Prend en charge les répertoires locaux relatifs à la racine de votre projet, par exemple `'./src/data/comments/'`.
Le traitement de Starlight inclut la prise en charge des [liens d’ancrage cliquables des en-têtes](#headinglinks), de la [syntaxe de directive Markdown pour les encarts](/fr/guides/authoring-content/#encarts) et du sens d’écriture RTL dans les blocs de code.
Cette option peut être utile si vous affichez du contenu provenant d’une collection de contenu personnalisée dans une [page personnalisée](/fr/guides/pages/#pages-personnalis%C3%A9es) à l’aide du composant `<StarlightPage>` et que vous vous attendez à ce que le traitement Markdown de Starlight soit également appliqué à ce contenu.
```js
starlight({  markdown: {    // Traiter les fichiers Markdown de la collection de contenu `reviews` située dans le    // répertoire `src/data/reviews/`.    processedDirs: ['./src/data/reviews/'],  },}),
```

### `expressiveCode` <a id="expressivecode"></a>

**Type :** `StarlightExpressiveCodeOptions | boolean`  

**Par défaut :** `true`
Starlight utilise [Expressive Code](https://expressive-code.com) pour afficher les blocs de code et ajouter la prise en charge de la mise en évidence des portions d’exemples de code, de l’ajout de noms de fichiers aux blocs de code, et plus encore.
Consultez le [guide « Blocs de code »](/fr/guides/authoring-content/#blocs-de-code) pour apprendre à utiliser la syntaxe d’Expressive Code dans votre contenu Markdown et MDX.
Vous pouvez utiliser n’importe laquelle des [options de configuration standard d’Expressive Code](https://expressive-code.com/reference/configuration/) ainsi que certaines propriétés spécifiques à Starlight, en les définissant dans l’option `expressiveCode` de Starlight.
Par exemple, définissez l’option `styleOverrides` d’Expressive Code pour remplacer le CSS par défaut. Cela permet des personnalisations comme donner à vos blocs de code des coins arrondis :
```js
starlight({  expressiveCode: {    styleOverrides: { borderRadius: '0.5rem' },  },});
```

Si vous souhaitez désactiver Expressive Code, définissez `expressiveCode: false` dans votre configuration de Starlight :
```js
starlight({  expressiveCode: false,});
```

En plus des options standard d’Expressive Code, vous pouvez également définir les propriétés suivantes spécifiques à Starlight dans votre configuration `expressiveCode` pour personnaliser davantage le comportement du thème pour vos blocs de code :
#### `themes` <a id="themes"></a>

**Type :** `Array<string | ThemeObject | ExpressiveCodeTheme>`  

**Par défaut :** `['starlight-dark', 'starlight-light']`
Définit les thèmes utilisés pour mettre en forme les blocs de code.
Consultez la [documentation des `themes` d’Expressive Code](https://expressive-code.com/guides/themes/) pour plus de détails sur les formats de thème pris en charge.
Starlight utilise les variantes claires et sombres du [thème Night Owl](https://github.com/sdras/night-owl-vscode-theme) de Sarah Drasner par défaut.
Si vous définissez au moins un thème clair et un thème sombre, Starlight gardera automatiquement le thème de bloc de code actif en phase avec le thème actuel du site.
Configurez ce comportement avec l’option [`useStarlightDarkModeSwitch`](#usestarlightdarkmodeswitch).
#### `useStarlightDarkModeSwitch` <a id="usestarlightdarkmodeswitch"></a>

**Type :** `boolean`  

**Par défaut :** `true`
Lorsque la valeur est `true`, les blocs de code basculent automatiquement entre les thèmes clairs et sombres lorsque le thème du site change.
Lorsque la valeur est `false`, vous devez ajouter manuellement du CSS pour gérer le basculement entre plusieurs thèmes.
#### `useStarlightUiThemeColors` <a id="usestarlightuithemecolors"></a>

**Type :** `boolean`  

**Par défaut :** `true` si `themes` n’est pas défini, sinon `false`
Lorsque la valeur est `true`, les variables CSS de Starlight sont utilisées pour les couleurs des éléments d’interface utilisateur des blocs de code (arrière-plans, boutons, ombres, etc.), uniformément avec le [thème de couleur du site](/fr/guides/css-and-tailwind/#personnalisation-du-th%C3%A8me).
Lorsque la valeur est `false`, les couleurs fournies par le thème de coloration syntaxique actif sont utilisées pour ces éléments.
### `pagefind` <a id="pagefind"></a>

**Type :** `boolean | PagefindOptions`  

**Par défaut :** `false`
Configure le système de recherche du site par défaut de Starlight, [Pagefind](https://pagefind.app/).
Utilisez la valeur `false` pour désactiver l’indexation de votre site avec Pagefind.
Cela désactivera également l’interface de recherche par défaut de Starlight si utilisée.
Pagefind ne peut pas être activé lorsque l’option [`prerender`](#prerender) est définie à `false`.
Définissez `pagefind` avec un objet pour configurer le client de recherche Pagefind :
- Consultez [« Personnaliser le classement des résultats de Pagefind »](https://pagefind.app/docs/ranking/) dans la documentation de Pagefind pour plus de détails sur l’utilisation de l’option `pagefind.ranking` pour contrôler comment le classement des résultats de recherche est calculé
- Consultez [« Recherche sur plusieurs sites »](https://pagefind.app/docs/multisite/) dans la documentation de Pagefind pour plus de détails sur l’utilisation de l’option `pagefind.mergeIndex` pour contrôler comment rechercher sur plusieurs sites

#### `PagefindOptions` <a id="pagefindoptions"></a>

```ts
interface PagefindOptions {  ranking?: PagefindRankingOptions;  indexWeight?: number;  mergeIndex?: Array<{    bundlePath: string;    indexWeight?: number;    basePath?: string;    baseUrl?: string;    mergeFilter?: Record<string, string | string[]>;    language?: string;    ranking?: PagefindRankingOptions;  }>;}
interface PagefindRankingOptions {  pageLength?: number;  termFrequency?: number;  termSaturation?: number;  termSimilarity?: number;  diacriticSimilarity?: number;  metaWeights?: Record<string, number>;}
```

### `prerender` <a id="prerender"></a>

**Type :** `boolean`  

**Par défaut :** `true`
Définit si les pages générées par Starlight doivent être pré-rendues en HTML statique ou rendues à la demande par un [adaptateur SSR](https://docs.astro.build/fr/guides/on-demand-rendering/).
Les pages Starlight sont pré-rendues par défaut.
Si vous utilisez un adaptateur SSR et que vous souhaitez générer les pages Starlight à la demande, définissez `prerender: false`.
### `head` <a id="head"></a>

**Type :** [`HeadConfig[]`](#headconfig)
Ajoute des balises personnalisées au `<head>` de votre site Starlight.
Cela peut être utile pour ajouter une solution de mesure d’audience ou d’autres ressources et scripts tiers.
```js
starlight({  head: [    // Exemple : ajouter une balise pour le script de suivi de Fathom    {      tag: 'script',      attrs: {        src: 'https://cdn.usefathom.com/script.js',        'data-site': 'MON-ID-FATHOM',        defer: true,      },    },  ],});
```

Les entrées dans `head` sont converties directement en éléments HTML et ne passent pas par le traitement de [script](https://docs.astro.build/fr/guides/client-side-scripts/#traitement-des-scripts) ou de [style](https://docs.astro.build/fr/guides/styling/#mettre-en-forme-avec-astro) d’Astro.
Si vous avez besoin d’importer des ressources locales comme des scripts, des styles ou des images, [redéfinissez le composant Head](/fr/guides/overriding-components/#r%C3%A9utiliser-un-composant-int%C3%A9gr%C3%A9).
#### `HeadConfig` <a id="headconfig"></a>

```ts
interface HeadConfig {  tag: string;  attrs?: Record<string, string | boolean | undefined>;  content?: string;}
```

### `lastUpdated` <a id="lastupdated"></a>

**Type :** `boolean`  

**Par défaut :** `false`
Contrôlez si le pied de page affiche la date de la dernière mise à jour de la page.
Par défaut, cette fonctionnalité s’appuie sur l’historique Git de votre dépôt et peut ne pas être précise sur certaines plateformes de déploiement effectuant des [clonages superficiels](https://git-scm.com/docs/git-clone#Documentation/git-clone.txt---depthltdepthgt). Une page peut remplacer ce paramètre ou la date basée sur Git en utilisant [le champ `lastUpdated` du frontmatter](/fr/reference/frontmatter/#lastupdated).
### `pagination` <a id="pagination"></a>

**Type :** `boolean`  

**Par défaut :** `true`
Définissez si le pied de page doit inclure des liens vers les pages précédentes et suivantes.
Une page peut remplacer ce paramètre ou le texte du lien et/ou l’URL en utilisant les champs de frontmatter [`prev`](/fr/reference/frontmatter/#prev) et [`next`](/fr/reference/frontmatter/#next).
### `favicon` <a id="favicon"></a>

**Type :** `string`  

**Par défaut :** `'/favicon.svg'`
Définissez le chemin de l’icône par défaut pour votre site Web qui doit être situé dans le répertoire `public/` et être un fichier d’icône valide (`.ico`, `.gif`, `.jpg`, `.png` ou `.svg`).
```js
starlight({  favicon: '/images/favicon.svg',}),
```

Si vous avez besoin de définir des variantes supplémentaires ou des icônes de secours, vous pouvez ajouter des balises en utilisant l’option [`head`](#head) :
```js
starlight({  favicon: '/images/favicon.svg',  head: [    // Ajouter une icône ICO de secours pour Safari.    {      tag: 'link',      attrs: {        rel: 'icon',        href: '/images/favicon.ico',        sizes: '32x32',      },    },  ],});
```

### `titleDelimiter` <a id="titledelimiter"></a>

**Type :** `string`  

**Par défaut :** `'|'`
Définit le délimiteur entre le titre de la page et le titre du site dans la balise `<title>` de la page, qui s’affiche dans les onglets du navigateur.
Par défaut, chaque page a une balise `<title>` contenant `Titre de la page | Titre du site`.
Par example, cette page a pour titre « Référence de configuration » et ce site a pour titre « Starlight », donc la balise `<title>` de cette page contient « Référence de configuration | Starlight ».
### `disable404Route` <a id="disable404route"></a>

**Type :** `boolean`  

**Par défaut :** `false`
Désactive l’injection de la [page 404](https://docs.astro.build/fr/basics/astro-pages/#page-derreur-404-personnalis%C3%A9e) par défaut de Starlight. Pour utiliser une route personnalisée `src/pages/404.astro` dans votre projet, définissez cette option à `true`.
### `routeMiddleware` <a id="routemiddleware"></a>

**Type :** `string | string[]`
Fournit les chemins vers les middlewares de route qui peuvent modifier la manière dont Starlight transforme vos données.
Ces chemins de fichiers ne doivent pas entrer en conflit avec les [middlewares d’Astro](https://docs.astro.build/fr/guides/middleware/).
Consultez le [guide des données de route](/fr/guides/route-data/#personnalisation-des-donn%C3%A9es-de-route) pour plus de détails sur la création de middlewares de route.
### `components` <a id="components"></a>

**Type :** `Record<string, string>`
Fournit les chemins vers les composants pour redéfinir les implémentations par défaut de Starlight.
```js
starlight({  components: {    SocialIcons: './src/components/MySocialIcons.astro',  },});
```

Consultez la [référence des redéfinitions](/fr/reference/overrides/) pour plus de détails sur tous les composants que vous pouvez redéfinir.
### `plugins` <a id="plugins"></a>

**Type :** [`StarlightPlugin[]`](/fr/reference/plugins/#r%C3%A9f%C3%A9rence-rapide-de-lapi)
Étendez Starlight avec des modules d’extension personnalisés.
Les modules d’extension appliquent des changements à votre projet pour modifier ou ajouter des fonctionnalités à Starlight.
Visitez la [vitrine des modules d’extension](/fr/resources/plugins/#modules-dextension) pour voir une liste des modules d’extension disponibles.
```js
starlight({  plugins: [starlightPlugin()],});
```

Consultez la [référence des modules d’extension](/fr/reference/plugins/) pour plus de détails pour créer vos propres modules d’extension.
### `credits` <a id="credits"></a>

**Type :** `boolean`  

**Par défaut :** `false`
Permet l’affichage d’un lien « Créé avec Starlight » dans le pied de page de votre site.
```js
starlight({  credits: true,});
```

## Configuration des collections de contenu <a id="configuration-des-collections-de-contenu"></a>

Starlight utilise les [collections de contenu d’Astro](https://docs.astro.build/fr/guides/content-collections/) pour charger votre contenu.
Les chargeurs (également connus sous le nom de « loaders » en anglais) et schémas de collection de Starlight aident à configurer les collections comme nécessaire.
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  // Optionnel : la collection i18n est utilisée pour traduire l'interface  // utilisateur dans les sites multilingues  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),};
```

### Chargeurs <a id="chargeurs"></a>

Starlight exporte les [chargeurs Astro](https://docs.astro.build/fr/reference/content-loader-reference/) suivants depuis le module `@astrojs/starlight/loaders` pour simplifier la configuration des collections de contenu.
#### `docsLoader()` <a id="docsloader"></a>

Le chargeur `docsLoader()` charge les fichiers Markdown, MDX et Markdoc locaux du répertoire `src/content/docs/`.
Les fichiers commençant par un tiret bas (`_`) sont ignorés.
##### Importation <a id="importation"></a>

```js
import { docsLoader } from '@astrojs/starlight/loaders';
```

##### Options <a id="options"></a>

###### `generateId()` <a id="generateid"></a>

**Type :** `({ entry: string; base: URL; data: Record<string, unknown> }) => string`
Par défaut, les pages générées en utilisant `docsLoader()` transforment les noms de fichiers en utilisant un générateur de slug qui supprime les caractères spéciaux et met le nom de fichier en minuscules.
Si vous souhaitez remplacer ce comportement par défaut, spécifiez votre propre fonction `generateId()`.
Par exemple, cela peut être utile pour préserver des caractères spéciaux qui seraient supprimés.
Par défaut, `Exemple.Fichier.md` serait diponible à l’URL `/exemplefichier`.
Si vous souhaitez le rendre disponible à l’URL `/Exemple.Fichier`, vous pouvez le faire en définissant une fonction `generateId()` personnalisée :
```js
docsLoader({  // Supprime les extension `.md` ou `.mdx` sans modifier les noms de fichiers.  generateId: ({ entry }) => entry.split('.').slice(0, -1).join('.'),}),
```

Consultez [`generateId()` dans la documentation d’Astro](https://docs.astro.build/fr/reference/content-loader-reference/#generateid) pour plus de détails.
#### `i18nLoader()` <a id="i18nloader"></a>

Le chargeur `i18nLoader()` charge les fichiers JSON et YAML locaux du répertoire `src/content/i18n/`.
Les fichiers commençant par un tiret bas (`_`) sont ignorés.
##### Importation <a id="importation-1"></a>

```js
import { i18nLoader } from '@astrojs/starlight/loaders';
```

##### Options <a id="options-1"></a>

Il n’y a pour le moment aucune option pour configurer `i18nLoader()`.
### Schémas <a id="schémas"></a>

Starlight fournit les [schémas de collection de contenu](https://docs.astro.build/fr/guides/content-collections/#d%C3%A9finition-dun-sch%C3%A9ma-de-collection) suivants depuis le module `@astrojs/starlight/schema`.
Ces schémas doivent être utilisés pour les collections `docs` et `i18n` dont Starlight dépend.
#### `docsSchema()` <a id="docsschema"></a>

Le chargeur `docsSchema()` analyse (opération également appelée « parse » en anglais) le frontmatter de tout le contenu de la collection `docs`.
##### Importation <a id="importation-2"></a>

```js
import { docsSchema } from '@astrojs/starlight/schema';
```

##### Options <a id="options-2"></a>

###### `extend` <a id="extend"></a>

**Type :** Schéma Zod ou fonction qui retourne un schéma Zod  

**Par défaut :** `z.object({})`
Étendez le schéma du frontmatter de Starlight avec des champs supplémentaires.
Consultez [« Personnaliser le schéma du frontmatter »](/fr/reference/frontmatter/#personnaliser-le-sch%C3%A9ma-du-frontmatter) pour plus de détails sur l’utilisation de l’option `extend`.
#### `i18nSchema()` <a id="i18nschema"></a>

Le chargeur `i18nSchema()` analyse tous les fichiers de données dans la collection `i18n`.
##### Importation <a id="importation-3"></a>

```js
import { i18nSchema } from '@astrojs/starlight/schema';
```

##### Options <a id="options-3"></a>

###### `extend` <a id="extend-1"></a>

**Type :** Objet Zod  

**Par défaut :** `z.object({})`
Étendez le schéma de traduction de Starlight avec des champs supplémentaires.
Consultez [« Étendre le schéma de traduction »](/fr/guides/i18n/#%C3%A9tendre-le-sch%C3%A9ma-de-traduction) pour plus de détails sur l’utilisation de l’option `extend`.