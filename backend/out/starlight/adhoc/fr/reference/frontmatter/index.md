---
title: Référence du frontmatter | Starlight
source_url: https://starlight.astro.build/fr/reference/frontmatter
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:29.281280Z'
content_hash: 79208078d3af7a41fd28414ef65201a883e4bd763c532c3b7c5d8010267b680f
breadcrumbs: []
parent: null
order: 185
license: null
---

# Référence du frontmatter <a id="_top"></a>

Vous pouvez personnaliser des pages Markdown et MDX individuelles dans Starlight en définissant des valeurs dans leur frontmatter. Par exemple, une page normale peut définir les champs `title` et `description` :
*src/content/docs/exemple.md*

```md
---title: A propos de ce projetdescription: En savoir plus sur le projet sur lequel je travaille.---
Bienvenue sur la page "à propos" !
```

## Champs du frontmatter <a id="champs-du-frontmatter"></a>

### `title` (obligatoire) <a id="title-obligatoire"></a>

**Type :** `string`
Vous devez fournir un titre pour chaque page. Il sera affiché en haut de la page, dans les onglets du navigateur et dans les métadonnées de la page.
### `description` <a id="description"></a>

**Type :** `string`
La description de la page est utilisée pour les métadonnées de la page et sera reprise par les moteurs de recherche et dans les aperçus des médias sociaux.
### `slug` <a id="slug"></a>

**type**: `string`
Remplace le slug de la page. Consultez [« Définition d’identifiants personnalisés »](https://docs.astro.build/fr/guides/content-collections/#d%C3%A9finition-didentifiants-personnalis%C3%A9s) dans la documentation d’Astro pour plus de détails.
### `editUrl` <a id="editurl"></a>

**Type :** `string | boolean`
Remplace la . Mettez `false` pour désactiver le lien « Modifier cette page » pour une page spécifique ou pour fournir une URL alternative où le contenu de cette page est éditable.
### `head` <a id="head"></a>

**Type :** [`HeadConfig[]`](/fr/reference/configuration/#headconfig)
Vous pouvez ajouter des balises supplémentaires au champ `<head>` de votre page en utilisant le champ `head` frontmatter. Cela signifie que vous pouvez ajouter des styles personnalisés, des métadonnées ou d’autres balises à une seule page. Similaire à [l’option globale `head`](/fr/reference/configuration/#head).
*src/content/docs/exemple.md*

```md
---title: A propos de noushead:  # Utiliser une balise <title> personnalisée  - tag: title    content: Titre personnalisé à propos de nous---
```

### `tableOfContents` <a id="tableofcontents"></a>

**Type :** `false | { minHeadingLevel?: number; maxHeadingLevel?: number; }`
Remplace la [configuration globale `tableOfContents`](/fr/reference/configuration/#tableofcontents).
Personnalisez les niveaux d’en-tête à inclure ou mettez `false` pour cacher la table des matières sur cette page.
*src/content/docs/exemple.md*

```md
---title: Page avec seulement des H2 dans la table des matièrestableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```

*src/content/docs/exemple.md*

```md
---title: Page sans table des matièrestableOfContents: false---
```

### `template` <a id="template"></a>

**Type :** `'doc' | 'splash'`  

**Par défaut :** `'doc'`
Définit le modèle de mise en page pour cette page.
Les pages utilisent la mise en page `'doc'`’ par défaut.
La valeur `'splash'` permet d’utiliser une mise en page plus large, sans barres latérales, conçue pour les pages d’atterrissage.
### `hero` <a id="hero"></a>

**Type :** [`HeroConfig`](#heroconfig)
Ajoute un composant héros en haut de la page. Fonctionne bien avec `template : splash`.
Par exemple, cette configuration montre quelques options communes, y compris le chargement d’une image depuis votre dépôt.
*src/content/docs/exemple.md*

```md
---title: Ma page d'accueiltemplate: splashhero:  title: 'Mon projet : Stellar Stuffer Sooner'  tagline: Emmenez vos affaires sur la lune et revenez-y en un clin d'œil.  image:    alt: Un logo aux couleurs vives et scintillantes    file: ../../assets/logo.png  actions:    - text: En savoir plus      link: /getting-started/      icon: right-arrow    - text: Voir sur GitHub      link: https://github.com/astronaut/my-project      icon: external      variant: minimal      attrs:        rel: me---
```

Vous pouvez afficher différentes versions de l’image de premier plan en mode clair et sombre.
*src/content/docs/exemple.md*

```md
---hero:  image:    alt: Un logo scintillant aux couleurs vives    dark: ../../assets/logo-dark.png    light: ../../assets/logo-light.png---
```

#### `HeroConfig` <a id="heroconfig"></a>

```ts
interface HeroConfig {  title?: string;  tagline?: string;  image?:    | {        // Chemin relatif vers une image dans votre dépôt.        file: string;        // Alternative textuelle pour rendre l'image accessible aux technologies d'assistance.        alt?: string;      }    | {        // Chemin relatif vers une image dans votre dépôt à utiliser pour le mode sombre.        dark: string;        // Chemin relatif vers une image dans votre dépôt à utiliser pour le mode clair.        light: string;        // Alternative textuelle pour rendre l'image accessible aux technologies d'assistance.        alt?: string;      }    | {        // HTML brut à utiliser dans le slot de l'image.        // Peut être une balise `<img>` personnalisée ou une balise `<svg>` en ligne.        html: string;      };  actions?: Array<{    text: string;    link: string;    variant?: 'primary' | 'secondary' | 'minimal';    icon?: string;    attrs?: Record<string, string | number | boolean>;  }>;}
```

### `banner` <a id="banner"></a>

**Type :** `{ content: string }`
Montrera une bannière d’annonce en haut de cette page.
La valeur `content` peut inclure du HTML pour les liens ou d’autres contenus.
Par exemple, cette page affiche une bannière comprenant un lien vers `example.com`.
*src/content/docs/exemple.md*

```md
---title: Page avec une bannièrebanner:  content: |    On a lancé quelque chose de cool !    <a href="https://example.com">Allez-y</a>---
```

### `lastUpdated` <a id="lastupdated"></a>

**Type :** `Date | boolean`
Remplace la [configuration globale `lastUpdated`](/fr/reference/configuration/#lastupdated). Si une date est spécifiée, elle doit être un [horodatage YAML](https://yaml.org/type/timestamp.html) valide et remplacera la date stockée dans l’historique Git pour cette page.
*src/content/docs/exemple.md*

```md
---title: Page avec une date de dernière mise à jour personnaliséelastUpdated: 2022-08-09---
```

### `prev` <a id="prev"></a>

**Type :** `boolean | string | { link?: string; label?: string }`
Remplace la [configuration globale `pagination`](/fr/reference/configuration/#pagination). Si une chaîne de caractères est spécifiée, le texte du lien généré sera remplacé et si un objet est spécifié, le lien et le texte seront remplacés.
*src/content/docs/exemple.md*

```md
---# Masquer le lien de la page précédenteprev: false---
```

*src/content/docs/exemple.md*

```md
---# Remplacer le texte du lien de la pageprev: Poursuivre le tutoriel---
```

*src/content/docs/exemple.md*

```md
---# Remplacer le lien et le texte de la pageprev:  link: /unrelated-page/  label: Consultez cette autre page---
```

### `next` <a id="next"></a>

**Type :** `boolean | string | { link?: string; label?: string }`
La même chose que [`prev`](#prev) mais pour le lien de la page suivante.
*src/content/docs/exemple.md*

```md
---# Masquer le lien de la page suivantenext: false---
```

### `pagefind` <a id="pagefind"></a>

**Type :** `boolean`  

**Par défaut :** `true`
Définit si cette page doit être incluse dans l’index de recherche de [Pagefind](https://pagefind.app/). Définissez la valeur à `false` pour exclure une page des résultats de recherche :
*src/content/docs/exemple.md*

```md
---# Exclut cette page de l'index de recherchepagefind: false---
```

### `draft` <a id="draft"></a>

**Type :** `boolean`  

**Par défaut :** `false`
Définit si cette page doit être considérée comme une ébauche et ne pas être incluse dans les [déploiements en production](https://docs.astro.build/fr/reference/cli-reference/#astro-build). Définissez la valeur à `true` pour marquer une page comme une ébauche et la rendre visible uniquement pendant le développement.
*src/content/docs/exemple.md*

```md
---# Exclure cette page des déploiements en productiondraft: true---
```

Puisque les ébauches ne sont pas incluses lors d’un déploiement, vous ne pouvez pas ajouter des ébauches directement à la configuration de la barre latérale de navigation de votre site en utilisant des [slugs](/fr/guides/sidebar/#liens-internes).
Les ébauches situées dans des répertoires utilisés pour les [liens de barre latérale générés automatiquement](/fr/guides/sidebar/#liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement) sont automatiquement exclues des déploiements en production.
### `sidebar` <a id="sidebar"></a>

**Type :** [`SidebarConfig`](#sidebarconfig)
Contrôler l’affichage de cette page dans la [barre latérale](/fr/reference/configuration/#sidebar), lors de l’utilisation d’un groupe de liens généré automatiquement.
#### `SidebarConfig` <a id="sidebarconfig"></a>

```ts
interface SidebarConfig {  label?: string;  order?: number;  hidden?: boolean;  badge?: string | BadgeConfig;  attrs?: Record<string, string | number | boolean | undefined>;}
```

#### `label` <a id="label"></a>

**Type :** `string`  

**Par défaut :** [`title`](#title-obligatoire) de la page
Définir l’étiquette de cette page dans la barre latérale lorsqu’elle est affichée dans un groupe de liens généré automatiquement.
*src/content/docs/exemple.md*

```md
---title: À propos de ce projetsidebar:  label: À propos---
```

#### `order` <a id="order"></a>

**Type :** `number`
Contrôler l’ordre de cette page lors du tri d’un groupe de liens généré automatiquement.
Les numéros inférieurs sont affichés plus haut dans le groupe de liens.
*src/content/docs/exemple.md*

```md
---title: Page à afficher en premiersidebar:  order: 1---
```

#### `hidden` <a id="hidden"></a>

**Type :** `boolean`  

**Par défaut :** `false`
Empêche cette page d’être incluse dans un groupe de liens généré automatiquement.
*src/content/docs/exemple.md*

```md
---title: Page à masquer de la barre latérale générée automatiquementsidebar:  hidden: true---
```

#### `badge` <a id="badge"></a>

**Type :** `string | BadgeConfig`
Ajoute un badge à la page dans la barre latérale lorsqu’elle est affichée dans un groupe de liens généré automatiquement.
Lors de l’utilisation d’une chaîne de caractères, le badge sera affiché avec une couleur d’accentuation par défaut.
Passez éventuellement un [objet `BadgeConfig`](/fr/reference/configuration/#badgeconfig) avec les propriétés `text`, `variant`, et `class` pour personnaliser le badge.
*src/content/docs/exemple.md*

```md
---title: Page avec un badgesidebar:  # Utilise la variante par défaut correspondant à la couleur d'accentuation de votre site  badge: Nouveau---
```

*src/content/docs/exemple.md*

```md
---title: Page avec un badgesidebar:  badge:    text: Expérimental    variant: caution---
```

#### `attrs` <a id="attrs"></a>

**Type :** `Record<string, string | number | boolean | undefined>`
Attributs HTML à ajouter au lien de la page dans la barre latérale lorsqu’il est affiché dans un groupe de liens généré automatiquement.
Si [`autogenerate.attrs`](/fr/guides/sidebar/#attributs-html-personnalis%C3%A9s-pour-les-liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement) est défini pour le groupe généré automatiquement auquel cette page appartient, les attributs du frontmatter seront fusionnés avec les attributs du groupe.
*src/content/docs/exemple.md*

```md
---title: Page s'ouvrant dans un nouvel ongletsidebar:  # Ouvre la page dans un nouvel onglet  attrs:    target: _blank---
```

## Personnaliser le schéma du frontmatter <a id="personnaliser-le-schéma-du-frontmatter"></a>

Le schéma du frontmatter de la collection de contenus `docs` de Starlight est configuré dans `src/content.config.ts` en utilisant l’utilitaire `docsSchema()` :
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Consultez [« Définir un schéma de collection de contenus »](https://docs.astro.build/fr/guides/content-collections/#d%C3%A9finition-dun-sch%C3%A9ma-de-collection) dans la documentation d’Astro pour en savoir plus sur les schémas de collection de contenus.
`docsSchema()` accepte les options suivantes :
### `extend` <a id="extend"></a>

**Type :** Schéma Zod ou fonction qui retourne un schéma Zod  

**Par défaut :** `z.object({})`
Étendez le schéma de Starlight avec des champs supplémentaires en définissant `extend` dans les options de `docsSchema()`.
La valeur doit être un [schéma Zod](https://docs.astro.build/fr/guides/content-collections/#d%C3%A9finition-des-types-de-donn%C3%A9es-avec-zod).
Dans l’exemple suivant, nous définissons un type plus strict pour `description` pour le rendre obligatoire et ajouter un nouveau champ `category` facultatif :
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: z.object({        // Rend un champ de base obligatoire au lieu de facultatif.        description: z.string(),        // Ajoute un nouveau champ au schéma.        category: z.enum(['tutoriel', 'guide', 'référence']).optional(),      }),    }),  }),};
```

Pour tirer parti de l’[utilitaire `image()` d’Astro](https://docs.astro.build/fr/guides/images/#images-dans-les-collections-de-contenu), utilisez une fonction qui retourne votre extension de schéma :
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: ({ image }) => {        return z.object({          // Ajoute un champ qui doit être résolu par une image locale.          cover: image(),        });      },    }),  }),};
```