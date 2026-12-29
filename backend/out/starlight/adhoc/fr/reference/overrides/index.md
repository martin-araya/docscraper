---
title: Référence des redéfinitions | Starlight
source_url: https://starlight.astro.build/fr/reference/overrides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:54.203910Z'
content_hash: 74dbdf25a0cb688227130fd06ff50d58f8546b8a053e5b522a254be7f29a5b9a
breadcrumbs: []
parent: null
order: 187
license: null
---

# Référence des redéfinitions <a id="_top"></a>

Vous pouvez redéfinir les composants intégrés à Starlight en spécifiant des chemins vers des composants de remplacement avec l’option de configuration [`components`](/fr/reference/configuration/#components) de Starlight.
Cette page répertorie tous les composants disponibles qui peuvent être redéfinis et fournit des liens vers leurs implémentations par défaut sur GitHub.
Pour en savoir plus, consultez le [guide des redéfinitions de composants](/fr/guides/overriding-components/).
## Composants <a id="composants"></a>

### Métadonnées <a id="métadonnées"></a>

Ces composants sont utilisés dans l’élément `<head>` de chaque page.
Ils ne doivent inclure que des [éléments autorisés à l’intérieur de `<head>`](https://developer.mozilla.org/fr/docs/Web/HTML/Element/head).
#### `Head` <a id="head"></a>

**Composant par défaut :** [`Head.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Head.astro)
Composant utilisé à l’intérieur de l’élément `<head>` de chaque page.
Redéfinissez ce composant en dernier recours.
Préférez [l’option de configuration `head`](/fr/reference/configuration/#head), le [champ `head` du frontmatter](/fr/reference/frontmatter/#head), ou un [middleware de données de route](/fr/guides/route-data/#personnalisation-des-donn%C3%A9es-de-route) pour personnaliser les données de route affichées par le composant par défaut si possible.
#### `ThemeProvider` <a id="themeprovider"></a>

**Composant par défaut :** [`ThemeProvider.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ThemeProvider.astro)
Composant utilisé à l’intérieur de l’élément `<head>` qui configure la prise en charge du thème sombre/clair.
L’implémentation par défaut inclut un script en ligne et un élément `<template>` utilisé par le script situé dans [`<ThemeSelect />`](#themeselect).
---

### Accessibilité <a id="accessibilité"></a>

#### `SkipLink` <a id="skiplink"></a>

**Composant par défaut :** [`SkipLink.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SkipLink.astro)
Composant utilisé comme premier élément à l’intérieur du `<body>` qui relie au contenu principal de la page pour des raisons d’accessibilité.
L’implémentation par défaut est masquée jusqu’à ce qu’il reçoive le focus d’un utilisateur utilisant la navigation au clavier.
---

### Mise en page <a id="mise-en-page"></a>

Ces composants sont responsables de la mise en page des composants de Starlight et de la gestion des vues pour différents points d’arrêt.
Redéfinir ceux-ci implique une complexité significative.
Lorsque cela est possible, préférez redéfinir un composant de plus bas niveau.
#### `PageFrame` <a id="pageframe"></a>

**Composant par défaut :** [`PageFrame.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageFrame.astro)  

**Slots nommés :** `header`, `sidebar`
Composant de mise en page contenant la plupart du contenu de la page.
L’implémentation par défaut configure la mise en page de l’en-tête, de la barre latérale et du contenu principal et inclut des slots nommés `header` et `sidebar` en plus du slot par défaut pour le contenu principal.
Il affiche également [`<MobileMenuToggle />`](#mobilemenutoggle) qui prend en charge l’affichage de la barre latérale de navigation sur petits écrans (mobiles).
#### `MobileMenuToggle` <a id="mobilemenutoggle"></a>

**Composant par défaut :** [`MobileMenuToggle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileMenuToggle.astro)
Composant utilisé à l’intérieur de [`<PageFrame>`](#pageframe) qui est responsable de l’affichage de la barre latérale de navigation sur petits écrans (mobiles).
#### `TwoColumnContent` <a id="twocolumncontent"></a>

**Composant par défaut :** [`TwoColumnContent.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/TwoColumnContent.astro)  

**Slot nommé :** `right-sidebar`
Composant de mise en page enveloppant le contenu principal de la page et la barre latérale de droite (table des matières).
L’implémentation par défaut prend en charge le changement entre une mise en page à une seule colonne pour petits écrans et une mise en page à deux colonnes pour écrans plus larges.
---

### En-tête <a id="en-tête"></a>

Ces composants affichent la barre de navigation supérieure de Starlight.
#### `Header` <a id="header"></a>

**Composant par défaut :** [`Header.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Header.astro)
Composant d’en-tête affiché en haut de chaque page.
L’implémentation par défaut affiche [`<SiteTitle />`](#sitetitle), [`<Search />`](#search), [`<SocialIcons />`](#socialicons), [`<ThemeSelect />`](#themeselect) et [`<LanguageSelect />`](#languageselect).
#### `SiteTitle` <a id="sitetitle"></a>

**Composant par défaut :** [`SiteTitle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SiteTitle.astro)
Composant utilisé au début de l’en-tête du site pour afficher le titre du site.
L’implémentation par défaut inclut la logique pour afficher les logos définis dans la configuration de Starlight.
#### `Search` <a id="search"></a>

**Composant par défaut :** [`Search.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Search.astro)
Composant utilisé pour afficher l’interface de recherche de Starlight.
L’implémentation par défaut inclut le bouton dans l’en-tête et le code pour afficher une fenêtre modale de recherche lorsqu’il est cliqué et charger [l’interface utilisateur de Pagefind](https://pagefind.app/).
Lorsque [`pagefind`](/fr/reference/configuration/#pagefind) est désactivé, le composant de recherche par défaut ne sera pas affiché.
Cependant, si vous redéfinissez `Search`, votre composant personnalisé sera toujours affiché même si l’option de configuration `pagefind` est `false`.
Cela vous permet d’ajouter une interface de recherche alternative lorsque vous désactivez Pagefind.
#### `SocialIcons` <a id="socialicons"></a>

**Composant par défaut :** [`SocialIcons.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SocialIcons.astro)
Composant utilisé dans l’en-tête du site qui inclut des liens avec des icônes vers différents médias sociaux.
L’implémentation par défaut utilise l’option [`social`](/fr/reference/configuration/#social) de la configuration de Starlight pour afficher les icônes et les liens.
#### `ThemeSelect` <a id="themeselect"></a>

**Composant par défaut :** [`ThemeSelect.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ThemeSelect.astro)
Composant utilisé dans l’en-tête du site qui permet aux utilisateurs de sélectionner leur thème de couleur préféré.
#### `LanguageSelect` <a id="languageselect"></a>

**Composant par défaut :** [`LanguageSelect.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/LanguageSelect.astro)
Component utilisé dans l’en-tête du site qui permet aux utilisateurs de changer de langue.
---

### Barre latérale globale <a id="barre-latérale-globale"></a>

La barre latérale globale de Starlight contient la navigation principale du site.
Sur des écrans peu larges, elle est masquée derrière un menu déroulant.
#### `Sidebar` <a id="sidebar"></a>

**Composant par défaut :** [`Sidebar.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Sidebar.astro)
Composant utilisé avant le contenu de la page qui contient la navigation globale.
L’implémentation par défaut est affichée comme une barre latérale sur des écrans suffisamment larges et à l’intérieur d’un menu déroulant sur des écrans plus petits (mobiles).
Il utilise aussi [`<MobileMenuFooter />`](#mobilemenufooter) pour afficher des éléments supplémentaires dans le menu mobile.
#### `MobileMenuFooter` <a id="mobilemenufooter"></a>

**Composant par défaut :** [`MobileMenuFooter.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileMenuFooter.astro)
Composant utilisé à la fin du menu déroulant mobile.
L’implémentation par défaut affiche [`<ThemeSelect />`](#themeselect) et [`<LanguageSelect />`](#languageselect).
---

### Barre latérale de page <a id="barre-latérale-de-page"></a>

La barre latérale de page de Starlight est responsable d’afficher une table des matières mettant en avant les titres de section de la page courante.
Sur des écrans peu larges, elle est remplacée par un menu déroulant adhérant.
#### `PageSidebar` <a id="pagesidebar"></a>

**Composant par défaut :** [`PageSidebar.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageSidebar.astro)
Composant affiché avant le contenu de la page et contenant la table des matières.
L’implémentation par défaut affiche [`<TableOfContents />`](#tableofcontents) et [`<MobileTableOfContents />`](#mobiletableofcontents).
#### `TableOfContents` <a id="tableofcontents"></a>

**Composant par défaut :** [`TableOfContents.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/TableOfContents.astro)
Composant qui affiche la table des matières de la page courante sur des écrans suffisamment larges.
#### `MobileTableOfContents` <a id="mobiletableofcontents"></a>

**Composant par défaut :** [`MobileTableOfContents.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileTableOfContents.astro)
Composant qui affiche la table des matières de la page courante sur des petits écrans (mobiles).
---

### Contenu <a id="contenu"></a>

Ces composants sont utilisés dans la colonne principale de contenu de la page.
#### `Banner` <a id="banner"></a>

**Composant par défaut :** [`Banner.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Banner.astro)
Composant représentant une bannière affichée en haut de chaque page.
L’implémentation par défaut utilise la valeur du champ [`banner`](/fr/reference/frontmatter/#banner) du frontmatter de la page pour décider de l’affichage ou non.
#### `ContentPanel` <a id="contentpanel"></a>

**Composant par défaut :** [`ContentPanel.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ContentPanel.astro)
Composant de mise en page utilisé pour envelopper les section de la colonne principale de contenu.
#### `PageTitle` <a id="pagetitle"></a>

**Composant par défaut :** [`PageTitle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageTitle.astro)
Composant contenant l’élement `<h1>` de la page courante.
Les implémentations personnalisées doivent s’assurer qu’elles définissent `id="_top"` sur l’élément `<h1>` comme dans l’implémentation par défaut.
#### `DraftContentNotice` <a id="draftcontentnotice"></a>

**Composant par défaut :** [`DraftContentNotice.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/DraftContentNotice.astro)
Note affichée aux utilisateurs durant le développement lorsque la page actuelle est marquée comme une ébauche.
#### `FallbackContentNotice` <a id="fallbackcontentnotice"></a>

**Composant par défaut :** [`FallbackContentNotice.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/FallbackContentNotice.astro)
Note affichée aux utilisateurs sur les pages où une traduction pour la langue courante n’est pas disponible.
Utilisé uniquement sur les sites multilingues.
#### `Hero` <a id="hero"></a>

**Composant par défaut :** [`Hero.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Hero.astro)
Composant affiché en haut de la page lorsque le champ [`hero`](/fr/reference/frontmatter/#hero) est défini dans le frontmatter.
L’implémentation par défaut affiche un large titre, une accroche et des liens d’appel à l’action à côté d’une image facultative.
#### `MarkdownContent` <a id="markdowncontent"></a>

**Composant par défaut :** [`MarkdownContent.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MarkdownContent.astro)
Composant affiché autour du contenu principal de chaque page.
L’implémentation par défaut définit les styles de base à appliquer au contenu Markdown.
Les styles de contenu Markdown sont également exposés dans `@astrojs/starlight/style/markdown.css` avec une portée limitée à la classe CSS `.sl-markdown-content`.
---

### Pied de page <a id="pied-de-page"></a>

Ces composants sont affichés en bas de la colonne principale de contenu de la page.
#### `Footer` <a id="footer"></a>

**Composant par défaut :** [`Footer.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Footer.astro)
Composant pied de page affiché en bas de chaque page.
L’implémentation par défaut affiche [`<LastUpdated />`](#lastupdated), [`<Pagination />`](#pagination) et .
#### `LastUpdated` <a id="lastupdated"></a>

**Composant par défaut :** [`LastUpdated.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/LastUpdated.astro)
Composant utilisé dans le pied de page pour afficher la date de dernière mise à jour de la page.
#### `EditLink` <a id="editlink"></a>

**Composant par défaut :** [`EditLink.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/EditLink.astro)
Composant utilisé dans le pied de page pour afficher un lien vers l’emplacement où la page peut être modifiée.
#### `Pagination` <a id="pagination"></a>

**Composant par défaut :** [`Pagination.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Pagination.astro)
Composant utilisé dans le pied de page pour afficher des flèches de navigation entre les pages précédentes/suivantes.