---
title: Documentations écologiques | Starlight
source_url: https://starlight.astro.build/fr/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:26.162560Z'
content_hash: 3abe7bf92ac5caf398f787135586acecb2c1fda861f3acdb138a60f7ff5d8e66
breadcrumbs: []
parent: null
order: 171
license: null
---

# Documentations écologiques <a id="_top"></a>

Les estimations de l’impact climatique de l’industrie du web varient entre [2 %](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) et [4 % des émissions mondiales de carbone](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), ce qui équivaut à peu près aux émissions de l’industrie du transport aérien.
Le calcul de l’impact écologique d’un site web repose sur de nombreux facteurs complexes, mais ce guide contient quelques conseils pour réduire l’empreinte écologique de votre site de documentation.
La bonne nouvelle, c’est que le choix de Starlight est un excellent début.
Selon le Website Carbon Calculator, ce site est [plus propre que 98 % des pages web testées](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), produisant 0,01 g de CO₂ par page visitée.
## Poids de la page <a id="poids-de-la-page"></a>

Plus une page web transfère de données, plus elle nécessite de ressources énergétiques.
En avril 2023, la page web médiane demandait à l’utilisateur de télécharger plus de 2 000 Ko selon les [données de l’archive HTTP](https://httparchive.org/reports/state-of-the-web).
Starlight crée des pages aussi légères que possible.
Par exemple, lors de sa première visite, un utilisateur téléchargera moins de 50 Ko de données compressées, soit seulement 2,5 % de la médiane des archives HTTP.
Avec une bonne stratégie de mise en cache, les navigations suivantes peuvent télécharger jusqu’à 10 Ko.
### Images <a id="images"></a>

Bien que Starlight fournisse une bonne base de référence, les images que vous ajoutez à vos pages de documentation peuvent rapidement augmenter le poids de vos pages.
Starlight utilise la [prise en charge des ressources optimisées](https://docs.astro.build/fr/guides/images/) d’Astro pour optimiser les images locales dans vos fichiers Markdown et MDX.
### Composants d’interface utilisateur <a id="composants-dinterface-utilisateur"></a>

Les composants créés avec des frameworks d’interface utilisateur tels que React ou Vue peuvent facilement ajouter de grandes quantités de JavaScript à une page.
Starlight étant construit sur Astro, les composants de ce type chargent **zéro JavaScript côté client par défaut** grâce aux [îlots d’Astro](https://docs.astro.build/fr/concepts/islands/).
### Mise en cache <a id="mise-en-cache"></a>

La mise en cache est utilisée pour contrôler la durée pendant laquelle un navigateur stocke et réutilise les données qu’il a déjà téléchargées.
Une bonne stratégie de mise en cache permet à l’utilisateur d’obtenir un nouveau contenu dès qu’il est modifié, tout en évitant de télécharger inutilement le même contenu à plusieurs reprises lorsqu’il n’a pas changé.
La façon la plus courante de configurer la mise en cache est d’utiliser l’en-tête HTTP [`Cache-Control`](https://csswizardry.com/2019/03/cache-control-for-civilians/).
Lorsque vous utilisez Starlight, vous pouvez définir une longue durée de mise en cache pour tout ce qui se trouve dans le répertoire `/_astro/`.
Ce répertoire contient des fichiers CSS, JavaScript, et d’autres ressources intégrées qui peuvent être mises en cache pour toujours, réduisant ainsi les téléchargements inutiles :
```plaintext
Cache-Control: public, max-age=604800, immutable
```

La configuration de la mise en cache dépend de votre hébergeur. Par exemple, Vercel applique cette stratégie de mise en cache pour vous sans configuration nécessaire, tandis que vous pouvez définir des [en-têtes personnalisés pour Netlify](https://docs.netlify.com/routing/headers/) en ajoutant un fichier `public/_headers` à votre projet :
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Consommation d’énergie <a id="consommation-dénergie"></a>

La façon dont une page web est construite peut avoir un impact sur la puissance nécessaire pour fonctionner sur l’appareil d’un utilisateur.
En utilisant un minimum de JavaScript, Starlight réduit la puissance de traitement dont le téléphone, la tablette ou l’ordinateur d’un utilisateur a besoin pour charger et afficher les pages.
Soyez vigilant lorsque vous ajoutez des fonctionnalités telles que des scripts de suivi analytique ou des contenus à forte teneur en JavaScript, comme des vidéos intégrées, car ils peuvent augmenter la consommation d’énergie de la page.
Si vous avez besoin de mesures d’audience, envisagez de choisir une option légère comme [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/), ou [Plausible](https://plausible.io/).
Les vidéos intégrées comme celles de YouTube et de Vimeo peuvent être améliorées en attendant de [charger la vidéo lors de l’interaction avec l’utilisateur](https://web.dev/iframe-lazy-loading/).
Des paquets comme [`astro-embed`](https://www.npmjs.com/package/astro-embed) peuvent aider pour les services communs.
## Hébergement <a id="hébergement"></a>

Le lieu d’hébergement d’une page web peut avoir un impact important sur le degré de respect de l’environnement de votre site de documentation.
Les centres de données et les fermes de serveurs peuvent avoir un impact écologique important, notamment en raison de leur consommation élevée d’électricité et de leur utilisation intensive de l’eau.
Le choix d’un hébergeur utilisant des énergies renouvelables se traduira par une réduction des émissions de carbone pour votre site. Le [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) est un outil qui peut vous aider à trouver des hébergeurs.
## Comparaisons <a id="comparaisons"></a>

Curieux de savoir comment les autres frameworks de documentation se comparent ?
Ces tests réalisés avec [Website Carbon Calculator](https://www.websitecarbon.com/) comparent des pages similaires construites avec différents outils.
```mermaid
block-beta
columns 3
  h_0["<b>Framework</b>"]
  h_1["<b>CO₂ par page visitée</b>"]
  h_2["<b>Notation</b>"]
  c_0_0["Starlight"]
  c_0_1["0,01g"]
  c_0_2["A+"]
  c_1_0["VitePress"]
  c_1_1["0,04g"]
  c_1_2["A+"]
  c_2_0["Read the Docs"]
  c_2_1["0,04g"]
  c_2_2["A"]
  c_3_0["docsify"]
  c_3_1["0,04g"]
  c_3_2["A"]
  c_4_0["Sphinx"]
  c_4_1["0,04g"]
  c_4_2["A"]
  c_5_0["mdBook"]
  c_5_1["0,05g"]
  c_5_2["A"]
  c_6_0["Vocs"]
  c_6_1["0,05g"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0,08g"]
  c_7_2["A"]
  c_8_0["Fumadocs"]
  c_8_1["0,09g"]
  c_8_2["B"]
  c_9_0["Docusaurus"]
  c_9_1["0,09g"]
  c_9_2["B"]
  c_10_0["Nextra"]
  c_10_1["0,10g"]
  c_10_2["B"]
  c_11_0["Docus"]
  c_11_1["0,11g"]
  c_11_2["B"]
  c_12_0["GitBook"]
  c_12_1["0,44g"]
  c_12_2["F"]
  c_13_0["Mintlify"]
  c_13_1["0,73g"]
  c_13_2["F"]
```

| Framework | CO₂ par page visitée | Notation |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0,01g | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0,04g | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0,04g | A |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0,04g | A |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0,04g | A |
| [mdBook](https://www.websitecarbon.com/website/rust-lang-github-io-mdbook/) | 0,05g | A |
| [Vocs](https://www.websitecarbon.com/website/vocs-dev-docs/) | 0,05g | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0,08g | A |
| [Fumadocs](https://www.websitecarbon.com/website/fumadocs-dev-docs-ui/) | 0,09g | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0,09g | B |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0,10g | B |
| [Docus](https://www.websitecarbon.com/website/docus-dev-en-getting-started-project-structure/) | 0,11g | B |
| [GitBook](https://www.websitecarbon.com/website/gitbook-com-docs/) | 0,44g | F |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 0,73g | F |


Données collectées le 21 avril 2026. Cliquez sur l'un des liens pour voir les chiffres actualisés.
## Plus de ressources <a id="plus-de-ressources"></a>

### Outils <a id="outils"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### Articles et discussions <a id="articles-et-discussions"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg), conférence de Michelle Barker
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), article par Michelle Barker
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), conférence de Tom Greenwood
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), article de Benjamin Poulain et Simon Fraser