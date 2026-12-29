---
title: Création de contenu en Markdown | Starlight
source_url: https://starlight.astro.build/fr/guides/authoring-content
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:57.037108Z'
content_hash: f65a624ba9334b3a08f34ecd1cab855eca255634838c419a972cdc86ee7c63dc
breadcrumbs: []
parent: null
order: 173
license: null
---

# Création de contenu en Markdown <a id="_top"></a>

Starlight prend en charge l’ensemble de la syntaxe [Markdown](https://daringfireball.net/projects/markdown/) dans les fichiers `.md` ainsi que le frontmatter en [YAML](https://dev.to/paulasantamaria/introduction-to-yaml-125f) pour définir des métadonnées telles qu’un titre et une description.
Veillez à consulter la [documentation de MDX](https://mdxjs.com/docs/what-is-mdx/#markdown) ou la [documentation de Markdoc](https://markdoc.dev/docs/syntax) si vous utilisez ces formats de fichiers, car la prise en charge et l’utilisation de Markdown peuvent varier.
## Frontmatter <a id="frontmatter"></a>

Vous pouvez personnaliser chaque page individuellement en définissant des valeurs dans leur frontmatter.
Le frontmatter se situe en haut de vos fichiers entre les séparateurs `---` :
*src/content/docs/exemple.md*

```md
---title: Le titre de ma page---
Le contenu de la page suit le second `---`.
```

Chaque page doit inclure au moins un titre (`title`).
Consultez la [référence du frontmatter](/fr/reference/frontmatter/) pour connaître tous les champs disponibles et comment ajouter des champs personnalisés.
## Styles incorporés au texte <a id="styles-incorporés-au-texte"></a>

Le texte peut être en **gras**, en *italique*, ou ~~barré~~.
```md
Le texte peut être en **gras**, en _italique_, ou ~~barré~~.
```

Vous pouvez [faire un lien vers une autre page](/fr/getting-started/).
```md
Vous pouvez [faire un lien vers une autre page](/fr/getting-started/).
```

Vous pouvez mettre en évidence le `code incorporé au texte` en utilisant des accents graves.
```md
Vous pouvez mettre en évidence le `code incorporé au texte` en utilisant des accents graves.
```

## Images <a id="images"></a>

Les images dans Starlight utilisent [la prise en charge intégrée des ressources optimisées d’Astro](https://docs.astro.build/fr/guides/images/).
Markdown et MDX prennent en charge la syntaxe Markdown pour l’affichage d’images qui incluent du texte alternatif pour les lecteurs d’écran et les technologies d’assistance.
![Une illustration de planètes et d’étoiles avec le mot « astro »](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```md
![Une illustration de planètes et d'étoiles avec le mot « astro »](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```

Les chemins d’accès relatifs aux images sont également pris en charge pour les images stockées localement dans votre projet.
*src/content/docs/page-1.md*

```md
![Une fusée dans l'espace](../../assets/images/rocket.svg)
```

## En-têtes <a id="en-têtes"></a>

Vous pouvez structurer le contenu à l’aide d’en-têtes. En Markdown, les en-têtes sont indiqués par un certain nombre de `#` en début de ligne.
### Comment structurer le contenu d’une page dans Starlight <a id="comment-structurer-le-contenu-dune-page-dans-starlight"></a>

Starlight est configuré pour utiliser automatiquement le titre de votre page comme en-tête de premier niveau et inclura un en-tête « Aperçu » en haut de la table des matières de chaque page. Nous vous recommandons de commencer chaque page par un paragraphe de texte normal et d’utiliser des en-têtes de page à partir de `<h2>` :
```md
---title: Guide Markdowndescription: Comment utiliser Markdown dans Starlight---
Cette page décrit comment utiliser Markdown dans Starlight.
## Styles incorporés au texte
## En-têtes
```

### Liens d’ancrage automatiques pour les en-têtes <a id="liens-dancrage-automatiques-pour-les-en-têtes"></a>

L’utilisation d’en-têtes en Markdown vous donnera automatiquement des liens d’ancrage afin que vous puissiez accéder directement à certaines sections de votre page :
```md
---title: Ma page de contenudescription: Comment utiliser les liens d'ancrage intégrés de Starlight---
## Introduction
Je peux faire un lien vers [ma conclusion](#conclusion) plus bas sur la même page.
## Conclusion
`https://my-site.com/page1/#introduction` renvoie directement à mon Introduction.
```

Les en-têtes de niveau 2 (`<h2>`) et de niveau 3 (`<h3>`) apparaissent automatiquement dans la table des matières de la page.
Pour en apprendre davantage sur la façon dont Astro traite les attributs `id` des en-têtes de section, consultez la [documentation d’Astro](https://docs.astro.build/fr/guides/markdown-content/#id-des-titres).
## Encarts <a id="encarts"></a>

Les encarts (également connus sous le nom de « admonitions » ou « asides » en anglais) sont utiles pour afficher des informations secondaires à côté du contenu principal d’une page.
Starlight fournit une syntaxe Markdown personnalisée pour le rendu des encarts. Les blocs d’encarts sont indiqués en utilisant une paire de triples points `:::` pour envelopper votre contenu, et peuvent être de type `note`, `tip`, `caution` ou `danger`.
Vous pouvez imbriquer n’importe quel autre type de contenu Markdown à l’intérieur d’un encart, mais les encarts sont mieux adaptés à des morceaux de contenu courts et concis.
### Encart de type note <a id="encart-de-type-note"></a>

```md
:::noteStarlight est une boîte à outils pour sites web de documentation construite avec [Astro](https://astro.build/). Vous pouvez démarrer avec cette commande :
``` shnpm run create astro@latest --template starlight```
:::
```

### Titres d’encarts personnalisés <a id="titres-dencarts-personnalisés"></a>

Vous pouvez spécifier un titre personnalisé pour un encart entre crochets après le type d’encart, par exemple `:::tip[Le saviez-vous ?]`.
```md
:::tip[Le saviez-vous ?]Astro vous aide à construire des sites Web plus rapides grâce à [« l'Architecture en îlots »](https://docs.astro.build/fr/concepts/islands/).:::
```

### Icônes d’encarts personnalisées <a id="icônes-dencarts-personnalisées"></a>

Vous pouvez spécifier une icône personnalisée pour un encart en utilisant des accolades après le type d’encart ou le [titre personnalisé](#titres-dencarts-personnalis%C3%A9s), par exemple `:::tip{icon="heart"}` ou `:::tip[Le saviez-vous ?]{icon="heart"}` respectivement.
Le nom de l’icône doit être défini avec le nom de [l’une des icônes intégrées à Starlight](/fr/reference/icons/#toutes-les-ic%C3%B4nes).
```md
:::tip{icon="heart"}Astro vous aide à construire des sites Web plus rapides grâce à [« l'Architecture en îlots »](https://docs.astro.build/fr/concepts/islands/).:::
```

### Plus de types d’encarts <a id="plus-de-types-dencarts"></a>

Les encarts de type Attention et Danger sont utiles pour attirer l’attention de l’utilisateur sur des détails qui pourraient le perturber. Si vous vous retrouvez à utiliser ces derniers fréquemment, cela pourrait aussi être un signe que ce que vous documentez pourrait bénéficier d’une refonte.
```md
:::cautionSi vous n'êtes pas sûr de vouloir un site de documentation génial, réfléchissez à deux fois avant d'utiliser [Starlight](/fr/).:::
:::dangerVos utilisateurs peuvent être plus productifs et trouver votre produit plus facile à utiliser grâce aux fonctionnalités utiles de Starlight.
- Navigation claire- Thème de couleurs configurable par l'utilisateur- [Prise en charge i18n](/fr/guides/i18n/)
:::
```

## Blocs de citation <a id="blocs-de-citation"></a>

>
> Il s’agit d’un bloc de citation, couramment utilisé pour citer une autre personne ou un document.
> Les blocs de citation sont indiqués par un `>` au début de chaque ligne.

```md
> Il s'agit d'un bloc de citation, couramment utilisé pour citer une autre personne ou un document.>> Les blocs de citation sont indiqués par un `>` au début de chaque ligne.
```

## Blocs de code <a id="blocs-de-code"></a>

Un bloc de code est indiqué par un bloc avec trois accents graves `` ``` `` au début et à la fin. Vous pouvez indiquer le langage de programmation utilisé après les premiers accents graves.
```js
// Code Javascript avec coloration syntaxique.var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};
```

```md
``` js// Code Javascript avec coloration syntaxique.var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};```
```

### Fonctionnalités d’Expressive Code <a id="fonctionnalités-dexpressive-code"></a>

Starlight utilise [Expressive Code](https://expressive-code.com/) pour étendre les possibilités de formatage des blocs de code.
Les modules d’extension Expressive Code de marqueurs de texte et de cadres de fenêtre sont activés par défaut.
L’affichage des blocs de code peut être configuré à l’aide de [l’option de configuration `expressiveCode`](/fr/reference/configuration/#expressivecode) de Starlight.
#### Marqueurs de texte <a id="marqueurs-de-texte"></a>

Vous pouvez mettre en évidence des lignes ou des portions spécifiques de vos blocs de code à l’aide des [marqueurs de texte d’Expressive Code](https://expressive-code.com/key-features/text-markers/) sur la première ligne de votre bloc de code.
Utilisez des accolades (`{ }`) pour mettre en évidence des lignes entières, et des guillemets pour mettre en évidence des chaînes de texte.
Il existe trois styles de mise en évidence : neutre pour attirer l’attention sur le code, vert pour indiquer du code inséré, et rouge pour indiquer du code supprimé.
Du texte et des lignes entières peuvent être marqués à l’aide du marqueur par défaut, ou en combinaison avec `ins=` et `del=` pour produire la mise en évidence souhaitée.
Expressive Code fournit plusieurs options pour personnaliser l’apparence visuelle de vos exemples de code.
Beaucoup d’entre elles peuvent être combinées pour obtenir des exemples de code très illustratifs.
Veuillez explorer la [documentation d’Expressive Code](https://expressive-code.com/key-features/text-markers/#configuration) pour obtenir une liste complète des options disponibles.
Certaines des options les plus courantes sont présentées ci-dessous :
- [Marquer des lignes entières et des plages de lignes à l’aide du marqueur `{ }`](https://expressive-code.com/key-features/text-markers/#marking-full-lines--line-ranges) :

[Markdown/MDX](#tab-panel-0-0)[Markdoc](#tab-panel-0-1)`` ```js {2-3}function demo() {  // Cette ligne (#2) et la suivante sont mises en évidence  return 'Ceci est la ligne #3 de cet exemple';}``` ```` ```js {% meta="{2-3}" %}function demo() {  // Cette ligne (#2) et la suivante sont mises en évidence  return 'Ceci est la ligne #3 de cet exemple';}``` ``

```js
function demo() {  // Cette ligne (#2) et la suivante sont mises en évidence  return 'Ceci est la ligne #3 de cet exemple';}
```
- [Marquer des sélections de texte à l’aide du marqueur `" "` ou d’expressions régulières](https://expressive-code.com/key-features/text-markers/#marking-individual-text-inside-lines) :

[Markdown/MDX](#tab-panel-1-0)[Markdoc](#tab-panel-1-1)`` ```js "termes individuels" /Même.*charge/// Des termes individuels peuvent également être mis en évidencefunction demo() {  return 'Même les expressions régulières sont prises en charge';}``` ```` ```js {% meta="'termes individuels' /Même.*charge/" %}// Des termes individuels peuvent également être mis en évidencefunction demo() {  return 'Même les expressions régulières sont prises en charge';}``` ``

```js
// Des termes individuels peuvent également être mis en évidencefunction demo() {  return 'Même les expressions régulières sont prises en charge';}
```
- [Marquer du texte ou des lignes comme insérés ou supprimés avec `ins` ou `del`](https://expressive-code.com/key-features/text-markers/#selecting-inline-marker-types-mark-ins-del) :

[Markdown/MDX](#tab-panel-2-0)[Markdoc](#tab-panel-2-1)`` ```js "return true;" ins="insertion" del="suppression"function demo() {  console.log("Voici des marqueurs d'insertion et de suppression");  // La déclaration return utilise le type de marqueur par défaut  return true;}``` ```` ```js {% meta="'return true;' ins='insertion' del='suppression'" %}function demo() {  console.log("Voici des marqueurs d'insertion et de suppression");  // La déclaration return utilise le type de marqueur par défaut  return true;}``` ``

```js
function demo() {  console.log("Voici des marqueurs d'insertion et de suppression");  // La déclaration return utilise le type de marqueur par défaut  return true;}
```
- [Combiner coloration syntaxique et syntaxe de type `diff`](https://expressive-code.com/key-features/text-markers/#combining-syntax-highlighting-with-diff-like-syntax) :

[Markdown/MDX](#tab-panel-3-0)[Markdoc](#tab-panel-3-1)`` ```diff lang="js"  function ceciEstDuJavaScript() {    // Ce bloc entier utilise la coloration syntaxique JavaScript,    // et nous pouvons toujours y ajouter des marqueurs de différence !-   console.log('Ancien code à supprimer')+   console.log('Nouveau code brillant !')  }``` ```` ```diff {% meta="lang='js'" %}  function ceciEstDuJavaScript() {    // Ce bloc entier utilise la coloration syntaxique JavaScript,    // et nous pouvons toujours y ajouter des marqueurs de différence !-   console.log('Ancien code à supprimer')+   console.log('Nouveau code brillant !')  }``` ``

```js
function ceciEstDuJavaScript() {  // Ce bloc entier utilise la coloration syntaxique JavaScript,  // et nous pouvons toujours y ajouter des marqueurs de différence !  console.log('Ancien code à supprimer')  console.log('Nouveau code brillant !')}
```

#### Cadres et titres <a id="cadres-et-titres"></a>

Les blocs de code peuvent être affichés dans un cadre ressemblant à une fenêtre.
Un cadre ressemblant à une fenêtre de terminal sera utilisé pour les langages de script shell (par exemple `bash` ou `sh`).
Les autres langages s’affichent dans un cadre de style éditeur de code s’ils incluent un titre.
Le titre optionnel d’un bloc de code peut être défini soit avec un attribut `title="..."` après les accents graves d’ouverture et l’identifiant de langage, ou avec un nom de fichier en commentaire sur la première ligne du bloc de code.
- :

[Markdown/MDX](#tab-panel-4-0)[Markdoc](#tab-panel-4-1)`` ```js// mon-fichier-de-test.jsconsole.log('Hello World!');``` ```` ```js// mon-fichier-de-test.jsconsole.log('Hello World!');``` ``

*mon-fichier-de-test.js*

```js
console.log('Hello World!');
```
- [Ajouter un titre à une fenêtre de terminal](https://expressive-code.com/key-features/frames/#terminal-frames) :

[Markdown/MDX](#tab-panel-5-0)[Markdoc](#tab-panel-5-1)`` ```bash title="Installation des dépendances…"npm install``` ```` ```bash {% title="Installation des dépendances…" %}npm install``` ``

*Installation des dépendances…*

```bash
npm install
```
- [Désactiver les cadres de fenêtre avec `frame="none"`](https://expressive-code.com/key-features/frames/#overriding-frame-types) :

[Markdown/MDX](#tab-panel-6-0)[Markdoc](#tab-panel-6-1)`` ```bash frame="none"echo "Ceci n'est pas affiché comme un terminal malgré l'utilisation du langage bash"``` ```` ```bash {% frame="none" %}echo "Ceci n'est pas affiché comme un terminal malgré l'utilisation du langage bash"``` ``

```bash
echo "Ceci n'est pas affiché comme un terminal malgré l'utilisation du langage bash"
```

## Détails <a id="détails"></a>

Détails (également connus comme « divulgations » ou « accordéons ») sont utiles pour masquer du contenu qui n’est pas immédiatement pertinent.
Les utilisateurs peuvent cliquer sur un court résumé pour développer et afficher le contenu complet.
Utilisez les éléments HTML standard [`<details>`](https://developer.mozilla.org/fr/docs/Web/HTML/Element/details) et [`<summary>`](https://developer.mozilla.org/fr/docs/Web/HTML/Element/summary) dans votre contenu Markdown pour créer un widget de divulgation.
Vous pouvez imbriquer n’importe quelle autre syntaxe Markdown à l’intérieur d’un élément `<details>`.
> **Où et quand la constellation d’Andromède est-elle la plus visible ?**

La [constellation d’Andromède](https://fr.wikipedia.org/wiki/Androm%C3%A8de_(constellation)) est la plus visible dans le ciel nocturne pendant le mois de novembre aux latitudes comprises entre `+90°` et `−40°`.
```md
<details><summary>Où et quand la constellation d'Andromède est-elle la plus visible ?</summary>
La [constellation d'Andromède](<https://fr.wikipedia.org/wiki/Androm%C3%A8de_(constellation)>) est la plus visible dans le ciel nocturne pendant le mois de novembre aux latitudes comprises entre `+90°` et `−40°`.
</details>
```

## Notes de bas de page <a id="notes-de-bas-de-page"></a>

Les [notes de bas de page](https://www.markdownguide.org/extended-syntax/#footnotes) sont utiles pour ajouter de brèves références ou des précisions sans interrompre la lecture. Elles se présentent sous forme de liens numérotés en exposant qui permettent d’accéder au texte référencé, regroupé en bas de page.
Définissez une note de bas de page à l’aide de crochets contenant un accent circonflexe et une référence numérotée :
```md
Voici une note de bas de page[^1] avec un texte complémentaire après.
[^1]: Ma référence.
```

## Autres fonctionnalités courantes de Markdown <a id="autres-fonctionnalités-courantes-de-markdown"></a>

Starlight prend en charge toutes les autres syntaxes de rédaction Markdown, telles que les listes et les tableaux. Voir [Markdown Cheat Sheet from The Markdown Guide](https://www.markdownguide.org/cheat-sheet/) pour un aperçu rapide de tous les éléments de la syntaxe Markdown.
## Configuration avancée de Markdown et MDX <a id="configuration-avancée-de-markdown-et-mdx"></a>

Starlight effectue le rendu de Markdown et MDX à l’aide du paramètre [`markdown.processor`](https://docs.astro.build/fr/reference/configuration-reference/#markdownprocessor) d’Astro. Vous pouvez ajouter la prise en charge de syntaxe et comportement personnalisés en transmettant des modules d’extension et des options au processeur configuré. Pour en savoir plus, consultez [« Modules d’extension pour les processeurs Markdown »](https://docs.astro.build/fr/guides/markdown-content/#modules-dextension-pour-les-processeurs-markdown) dans la documentation d’Astro.
## Markdoc <a id="markdoc"></a>

Starlight prend en charge la création de contenu en Markdoc en utilisant l’intégration expérimentale [Astro Markdoc](https://docs.astro.build/fr/guides/integrations-guide/markdoc/) et le préréglage Markdoc de Starlight.
### Créer un nouveau projet avec Markdoc <a id="créer-un-nouveau-projet-avec-markdoc"></a>

Créez un nouveau projet Starlight avec Markdoc préconfiguré en utilisant `create astro` :
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight/markdoc
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight/markdoc
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight/markdoc
```

### Ajouter Markdoc à un projet existant <a id="ajouter-markdoc-à-un-projet-existant"></a>

Si vous disposez déjà d’un site Starlight et que vous souhaitez ajouter Markdoc, suivez ces étapes.
1. Ajoutez l’intégration Markdoc d’Astro :
[npm](#tab-panel-8-0)[pnpm](#tab-panel-8-1)[Yarn](#tab-panel-8-2)`npx astro add markdoc``pnpm astro add markdoc``yarn astro add markdoc`
2. Installez le préréglage Markdoc de Starlight :
[npm](#tab-panel-9-0)[pnpm](#tab-panel-9-1)[Yarn](#tab-panel-9-2)`npm install @astrojs/starlight-markdoc``pnpm add @astrojs/starlight-markdoc``yarn add @astrojs/starlight-markdoc`
3. Créez une configuration Markdoc dans le fichier `markdoc.config.mjs` et utilisez le préréglage Markdoc de Starlight :

```js
import { defineMarkdocConfig } from '@astrojs/markdoc/config';import starlightMarkdoc from '@astrojs/starlight-markdoc';
export default defineMarkdocConfig({  extends: [starlightMarkdoc()],});
```

Pour en savoir plus sur la syntaxe et les fonctionnalités de Markdoc, consultez la [documentation Markdoc](https://markdoc.dev/docs/syntax) ou le [guide de l’intégration Astro Markdoc](https://docs.astro.build/fr/guides/integrations-guide/markdoc/).
### Configuration du préréglage Markdoc <a id="configuration-du-préréglage-markdoc"></a>

Le préréglage `starlightMarkdoc()` accepte les options de configuration suivantes :
#### `headingLinks` <a id="headinglinks"></a>

**Type :** `boolean`  

**Par défaut :** `true`
Contrôle si les en-têtes sont affichés avec des liens d’ancrage cliquables ou non.
Équivaut à l’option [`markdown.headingLinks`](/fr/reference/configuration/#markdown) qui s’applique aux fichiers Markdown et MDX.
```js
export default defineMarkdocConfig({  // Désactive les liens d'ancrage par défaut pour les en-têtes  extends: [starlightMarkdoc({ headingLinks: false })],});
```