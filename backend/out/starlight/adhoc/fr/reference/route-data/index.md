---
title: Référence des données de route | Starlight
source_url: https://starlight.astro.build/fr/reference/route-data
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:55.081921Z'
content_hash: 5ad821e86107e6dd770d3a93e54a5b6988598c33aea04381572dac67d5c7f2f7
breadcrumbs: []
parent: null
order: 189
license: null
---

# Référence des données de route <a id="_top"></a>

L’objet de données de route de Starlight contient des informations sur la page courante.
Apprenez-en plus sur le fonctionnement du modèle de données de Starlight dans le [guide « Données de route »](/fr/guides/route-data/).
Dans les composants Astro, accédez aux données de route à partir de `Astro.locals.starlightRoute` :
*src/components/Custom.astro*

```text
---const { hasSidebar } = Astro.locals.starlightRoute;---
```

Dans un [middleware de route](/fr/guides/route-data/#personnalisation-des-donn%C3%A9es-de-route), accédez aux données de route à partir de l’objet de contexte passé à votre fonction middleware :
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  const { hasSidebar } = context.locals.starlightRoute;});
```

## `starlightRoute` <a id="starlightroute"></a>

L’objet `starlightRoute` contient les propriétés suivantes :
### `dir` <a id="dir"></a>

**Type :** `'ltr' | 'rtl'`
Le sens d’écriture de la page.
### `lang` <a id="lang"></a>

**Type :** `string`
L’étiquette d’identification BCP-47 pour la langue de la page, par exemple `en`, `zh-CN` ou `pt-BR`.
### `locale` <a id="locale"></a>

**Type :** `string | undefined`
Le chemin de base utilisé pour servir une langue. `undefined` pour les slugs de la locale racine.
### `siteTitle` <a id="sitetitle"></a>

**Type :** `string`
Le titre du site pour la langue de cette page.
### `siteTitleHref` <a id="sitetitlehref"></a>

**Type :** `string`
La valeur de l’attribut `href` du titre du site, renvoyant à la page d’accueil, par exemple `/`.
Pour les sites multilingues, cette valeur inclura la locale actuelle, par exemple `/fr/` ou `/zh-cn/`.
### `id` <a id="id"></a>

**Type :** `string`
Le slug de cette page.
### `isFallback` <a id="isfallback"></a>

**Type :** `boolean | undefined`
`true` si cette page n’est pas traduite dans la langue actuelle et utilise le contenu de la langue par défaut en tant que repli.
Utilisé uniquement dans les sites multilingues.
### `entryMeta` <a id="entrymeta"></a>

**Type :** `{ dir: 'ltr' | 'rtl'; lang: string }`
Métadonnées de la locale pour le contenu de la page. Peut être différent des valeurs de locale de premier niveau lorsque la page utilise un contenu de repli.
### `entry` <a id="entry"></a>

L’entrée de la collection de contenu Astro pour la page courante.
Inclut les valeurs du frontmatter pour la page courante dans `entry.data`.
```ts
entry: {  data: {    title: string;    description: string | undefined;    // etc.  }}
```

Pour en savoir plus sur le format de cet objet, consultez la [référence du type d’entrée de collection](https://docs.astro.build/fr/reference/modules/astro-content/#collectionentry).
### `sidebar` <a id="sidebar"></a>

**Type :** `Array<SidebarLink | SidebarGroup>`
Les entrées de la barre latérale de navigation du site pour cette page.
Chaque entrée est soit un lien de barre latérale, soit un groupe de barre latérale.
#### Type `SidebarLink` <a id="type-sidebarlink"></a>

Les entrées de lien de la barre latérale représentent un lien affiché dans la barre latérale et possèdent les propriétés suivantes :
##### `type` <a id="type"></a>

**Type :** `'link'`
Le type identifiant cette entrée comme un lien de barre latérale.
##### `label` <a id="label"></a>

**Type :** `string`
Le texte du lien.
##### `href` <a id="href"></a>

**Type :** `string`
L’URL vers laquelle le lien pointe.
##### `isCurrent` <a id="iscurrent"></a>

**Type :** `boolean`
`true` si le lien pointe vers la page actuelle.
##### `attrs` <a id="attrs"></a>

**Type :** `Record<string, string | number | boolean | undefined>`
Attributs HTML ajoutés à l’élément `<a>` rendu.
##### `badge` <a id="badge"></a>

**Type :** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Configuration du badge à afficher à côté du texte du lien, le cas échéant.
Consultez la [référence des props du composant `<Badge>`](/fr/components/badges/#props-de-badge) pour plus de détails.
##### `autogenerate` <a id="autogenerate"></a>

**Type :** `{ directory: string } | undefined`
Pour les liens créés à partir d’une [entrée de barre latérale générée automatiquement](/fr/guides/sidebar/#liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement), `directory` correspond à la valeur configurée pour [`autogenerate.directory`](/fr/reference/configuration/#sidebar).
Lorsque la [barre latérale (`sidebar`)](/fr/reference/configuration/#sidebar) n’est pas configurée, Starlight génère des entrées pour toutes les pages de documentation et utilise une chaîne de caractères vide (`''`) comme valeur pour `directory`.
#### Type `SidebarGroup` <a id="type-sidebargroup"></a>

Les entrées de groupe de la barre latérale représentent un groupe de liens affichés dans la barre latérale et possèdent les propriétés suivantes :
##### `type` <a id="type-1"></a>

**Type :** `'group'`
Le type identifiant cette entrée comme un groupe de barre latérale.
##### `label` <a id="label-1"></a>

**Type :** `string`
Le texte du groupe.
##### `entries` <a id="entries"></a>

**Type :** `Array<SidebarLink | SidebarGroup>`
Les entrées de barre latérale imbriquées dans ce groupe, qui peuvent être des liens ou des groupes.
##### `collapsed` <a id="collapsed"></a>

**Type :** `boolean`
Indique si le groupe est rétracté par défaut.
##### `badge` <a id="badge-1"></a>

**Type :** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Configuration du badge à afficher à côté du texte du groupe, le cas échéant.
Consultez la [référence des props du composant `<Badge>`](/fr/components/badges/#props-de-badge) pour plus de détails.
##### `autogenerate` <a id="autogenerate-1"></a>

**Type :** `{ directory: string } | undefined`
Pour les groupes créés à partir d’une [entrée de barre latérale générée automatiquement](/fr/guides/sidebar/#liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement), `directory` correspond à la valeur configurée pour [`autogenerate.directory`](/fr/reference/configuration/#sidebar).
Lorsque la [barre latérale (`sidebar`)](/fr/reference/configuration/#sidebar) n’est pas configurée, Starlight génère des entrées pour toutes les pages de documentation et utilise une chaîne de caractères vide (`''`) comme valeur pour `directory`.
### `hasSidebar` <a id="hassidebar"></a>

**Type :** `boolean`
Indique si la barre latérale est affichée sur cette page.
### `pagination` <a id="pagination"></a>

**Type :** `{ prev: SidebarLink | undefined; next: SidebarLink | undefined }`
Liens vers la page précédente et suivante dans la barre latérale si celle-ci est activée.
### `toc` <a id="toc"></a>

**Type :** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
Table des matières de la page courante si celle-ci est activée.
### `headings` <a id="headings"></a>

**Type :** `{ depth: number; slug: string; text: string }[]`
Un tableau de toutes les en-têtes Markdown extraites de la page courante.
Utilisez [`toc`](#toc) à la place si vous souhaitez construire un composant de table des matières qui respecte les options de configuration de Starlight.
### `lastUpdated` <a id="lastupdated"></a>

**Type :** `Date | undefined`
Un objet JavaScript de type `Date` représentant la date de dernière mise à jour de cette page si cette fonctionnalité est activée.
### `editUrl` <a id="editurl"></a>

**Type :** `URL | undefined`
Un objet `URL` de l’adresse où cette page peut être modifiée si cette fonctionnalité est activée.
### `head` <a id="head"></a>

**Type :** [`HeadConfig[]`](/fr/reference/configuration/#headconfig)
Tableau de toutes les balises à inclure à l’intérieur de l’élément `<head>` de la page courante.
Inclut des balises importantes comme `<title>` et `<meta charset="utf-8">`.
## Utilitaires <a id="utilitaires"></a>

### `defineRouteMiddleware()` <a id="defineroutemiddleware"></a>

Utilisez l’utilitaire `defineRouteMiddleware()` pour vous aider à typer votre module de middleware de route :
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  // ...});
```

### Type `StarlightRouteData` <a id="type-starlightroutedata"></a>

Si vous écrivez du code qui utilise les données de route de Starlight, vous pouvez importer le type `StarlightRouteData` qui correspond au format de `Astro.locals.starlightRoute`.
Dans l’exemple suivant, une fonction `usePageTitleInTOC()` met à jour les données de route pour utiliser le titre de la page courante comme libellé du premier élément de la table des matières, remplaçant le libellé par défaut « Sur cette page ».
Le type `StarlightRouteData` vous permet de vérifier si les modifications des données de route sont valides.
*src/route-utils.ts*

```ts
import type { StarlightRouteData } from '@astrojs/starlight/route-data';
export function usePageTitleInTOC(starlightRoute: StarlightRouteData) {  const overviewLink = starlightRoute.toc?.items[0];  if (overviewLink) {    overviewLink.text = starlightRoute.entry.data.title;  }}
```

Cette fonction peut ensuite être appelée à partir d’un middleware de route :
*src/route-middleware.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';import { usePageTitleInTOC } from './route-utils';
export const onRequest = defineRouteMiddleware((context) => {  usePageTitleInTOC(context.locals.starlightRoute);});
```