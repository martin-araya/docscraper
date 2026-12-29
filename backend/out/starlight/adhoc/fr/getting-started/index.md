---
title: Mise en route | Starlight
source_url: https://starlight.astro.build/fr/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:32.017173Z'
content_hash: 83c52fc46d6404a37b24259f689fe912f6c6b20f683625812f9dd867d21bcd3e
breadcrumbs: []
parent: null
order: 172
license: null
---

# Mise en route <a id="_top"></a>

Starlight est un thème de documentation complet construit sur la base du framework [Astro](https://astro.build).
Ce guide vous aidera à démarrer un nouveau projet.
Consultez les [instructions d’installation manuelle](/fr/manual-setup/) pour ajouter Starlight à un projet Astro existant.
## Démarrage rapide <a id="démarrage-rapide"></a>

### Créer un nouveau projet <a id="créer-un-nouveau-projet"></a>

Créez un nouveau projet Astro + Starlight en lançant la commande suivante dans votre terminal :
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight
```

Cela créera un nouveau [répertoire de projet](/fr/guides/project-structure/) avec tous les fichiers et configurations nécessaires pour votre site.
### Démarrer le serveur de développement <a id="démarrer-le-serveur-de-développement"></a>

Lorsque vous travaillez localement, [le serveur de développement d’Astro](https://docs.astro.build/fr/reference/cli-reference/#astro-dev) vous permet de prévisualiser votre travail et actualise automatiquement votre navigateur lorsque vous apportez des modifications.
À l’intérieur du répertoire de votre projet, exécutez la commande suivante pour démarrer le serveur de développement :
<!-- tab: npm -->

```sh
npm run dev
```
<!-- tab: pnpm -->

```sh
pnpm dev
```
<!-- tab: Yarn -->

```sh
yarn dev
```

Un message indiquant l’URL de votre aperçu local s’affichera dans votre terminal.
Ouvrez cette URL pour commencer à naviguer sur votre site.
### Ajouter du contenu <a id="ajouter-du-contenu"></a>

Starlight est prêt pour que vous puissiez ajouter du nouveau contenu, ou apporter vos fichiers existants !
Ajoutez de nouvelles pages à votre site en créant des fichiers Markdown dans le répertoire `src/content/docs/`.
Pour en savoir plus sur le routage par fichier et la prise en charge des fichiers MDX et Markdoc, consultez le guide [« Pages »](/fr/guides/pages/).
### Prochaines étapes <a id="prochaines-étapes"></a>

- **Configurer :** Découvrez les options courantes dans [« Personnaliser Starlight »](/fr/guides/customization/).
- **Naviguer :** Configurez votre barre latérale avec le guide [« Barre latérale de navigation »](/fr/guides/sidebar/).
- **Composants :** Découvrez les cartes, les onglets et d’autres composants intégrés dans le guide [« Composants »](/fr/components/using-components/).
- **Enrichir :** Explorez les modules complémentaires créés par la communauté dans nos galeries [« Modules d’extension »](/fr/resources/plugins/) et [« Thèmes »](/fr/resources/themes/).
- **Déployer :** Publiez votre travail avec le guide [« Déployer votre site »](https://docs.astro.build/fr/guides/deploy/) dans la documentation d’Astro.

## Mettre à jour Starlight <a id="mettre-à-jour-starlight"></a>

Starlight est une intégration Astro. Vous pouvez la mettre à jour ainsi que tout autre paquet d’Astro en exécutant la commande suivante dans votre terminal :
<!-- tab: npm -->

```sh
npx @astrojs/upgrade
```
<!-- tab: pnpm -->

```sh
pnpm dlx @astrojs/upgrade
```
<!-- tab: Yarn -->

```sh
yarn dlx @astrojs/upgrade
```

Consultez le [journal des modifications de Starlight](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md) pour une liste complète des modifications apportées à chaque version.
## Dépannage de Starlight <a id="dépannage-de-starlight"></a>

Utilisez les pages de référence de [configuration de projet](/fr/reference/configuration/) et de [configuration du frontmatter pour chaque page](/fr/reference/frontmatter/) pour vous assurer que votre site Starlight est configuré et fonctionne correctement.
Consultez les guides de la barre latérale pour vous aider à ajouter du contenu et à personnaliser votre site Starlight.
Si vous ne trouvez pas votre réponse dans cette documentation, merci de consulter la [documentation d’Astro](https://docs.astro.build/fr/) pour la documentation complète d’Astro.
Votre question peut être résolue en comprenant comment Astro fonctionne de manière générale, sous ce thème Starlight.
Vous pouvez également vérifier [tous les problèmes connus de Starlight sur GitHub](https://github.com/withastro/starlight/issues) et obtenir de l’aide auprès de notre communauté active et sympathique dans le [Discord d’Astro](https://astro.build/chat/) ! Publiez des questions dans notre forum `#support` avec le tag « starlight » ou visiter notre canal dédié `#starlight` pour discuter des développements en cours et plus encore !