---
title: Barre latérale de navigation | Starlight
source_url: https://starlight.astro.build/fr/guides/sidebar
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:39.592502Z'
content_hash: 209513642b8f68d4cad692354e90dfcaf5a554f8bf8fbfd0194ad10e1a0c14e2
breadcrumbs: []
parent: null
order: 181
license: null
---

# Barre latérale de navigation <a id="_top"></a>

Une barre latérale bien organisée est une des clés d’une bonne documentation, car c’est l’une des principales méthodes de navigation qui sera utilisée par les utilisateurs de votre site. Starlight fournit un ensemble complet d’options pour personnaliser la structure et le contenu de votre barre latérale.
## Barre latérale par défaut <a id="barre-latérale-par-défaut"></a>

Par défaut, Starlight générera automatiquement une barre latérale basée sur la structure du système de fichiers de votre documentation, en utilisant la propriété `title` de chaque fichier comme entrée de la barre latérale.
Par exemple, pour la structure de fichiers suivante :
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromede.md
        - orion.md
      - 

> **etoiles/**

        - betelgeuse.md

La barre latérale suivante sera automatiquement générée :
- 

> **constellations**

  - [Andromède](#_)
  - [Orion](#_)
- 

> **etoiles**

  - [Bételgeuse](#_)

Pour en savoir plus sur les barres latérales générées automatiquement, consultez la section sur les [liens générés automatiquement](#liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement).
## Ajouter des liens et des groupes de liens <a id="ajouter-des-liens-et-des-groupes-de-liens"></a>

Pour configurer les liens et groupes de liens (dans un en-tête rétractable) de votre barre latérale, utilisez la propriété [`starlight.sidebar`](/fr/reference/configuration/#sidebar) dans le fichier `astro.config.mjs`.
En combinant les liens et les groupes, vous pouvez créer une grande variété de structures de barre latérale.
### Liens internes <a id="liens-internes"></a>

Ajoutez un lien vers une page située dans `src/content/docs/` en utilisant un objet avec la propriété `slug`.
Le titre de la page liée sera utilisé comme étiquette par défaut.
Par exemple, avec la configuration suivante :
```js
starlight({  sidebar: [    { slug: 'constellations/andromede' },    { slug: 'constellations/orion' },  ],});
```

Et la structure de fichiers suivante :
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromede.md
        - orion.md

La barre latérale suivante sera générée :
- [Andromède](#_)
- [Orion](#_)

Pour personnaliser les valeurs inférées du frontmatter de la page liée, vous pouvez ajouter les propriétés `label`, [`translations`](#internationalisation) et [`attrs`](#attributs-html-personnalis%C3%A9s).
Consultez la section [« Personnaliser les liens générés automatiquement dans le frontmatter »](#personnaliser-les-liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement-dans-le-frontmatter) pour plus de détails sur comment contrôler l’apparence de la barre latérale à partir du frontmatter de la page.
#### Syntaxe simplifiée pour les liens internes <a id="syntaxe-simplifiée-pour-les-liens-internes"></a>

Les liens internes peuvent également être spécifiés en utilisant uniquement une chaîne de caractères comme raccourci pour le slug de la page.
Par exemple, la configuration suivante est équivalente à la configuration ci-dessus, qui utilisait `slug` :
```js
starlight({  sidebar: ['constellations/andromede', 'constellations/orion'],});
```

### Autres liens <a id="autres-liens"></a>

Ajoutez un lien vers une page externe ou ne faisant pas partie de votre documentation en utilisant un objet avec les propriétés `label` et `link`.
```js
starlight({  sidebar: [    // Un lien vers une page ne faisant pas partie de la documentation.    { label: 'Boutique de météores', link: '/boutique/' },    // Un lien externe vers le site de la NASA.    { label: 'NASA', link: 'https://www.nasa.gov/' },  ],});
```

La configuration ci-dessus génère la barre latérale suivante :
- [Boutique de météores](#_)
- [NASA](https://www.nasa.gov/)

### Groupes <a id="groupes"></a>

Vous pouvez donner de la structure à votre barre latérale en regroupant des liens connexes sous un en-tête rétractable.
Les groupes peuvent contenir à la fois des liens et d’autres sous-groupes.
Ajoutez un groupe en utilisant un objet avec les propriétés `label` et `items`.
Le `label` sera utilisé comme en-tête pour le groupe.
Ajoutez des liens ou des sous-groupes au tableau `items`.
```js
starlight({  sidebar: [    // Un groupe de liens avec le label « Constellations ».    {      label: 'Constellations',      items: [        'constellations/carene',        'constellations/centaure',        // Un groupe de liens imbriqué pour les constellations saisonnières.        {          label: 'Saisonnières',          items: [            'constellations/andromede',            'constellations/orion',            'constellations/petite-ourse',          ],        },      ],    },  ],});
```

La configuration ci-dessus génère la barre latérale suivante :
- 

> **Constellations**

  - [Carène](#_)
  - [Centaure](#_)
  - 

> **Saisonnières**

    - [Andromède](#_)
    - [Orion](#_)
    - [Petite Ourse](#_)

### Liens générés automatiquement <a id="liens-générés-automatiquement"></a>

Starlight peut générer automatiquement des liens dans votre barre latérale en fonction d’un répertoire de votre documentation.
Cela est utile lorsque vous ne souhaitez pas entrer manuellement chaque élément de la barre latérale dans un groupe.
Par défaut, les pages sont triées par ordre alphabétique selon l’[`id`](/fr/reference/route-data/#id) du fichier.
Ajoutez des liens générés automatiquement en utilisant un objet avec la propriété `autogenerate`.
La configuration de `autogenerate` doit spécifier le répertoire (`directory`) à utiliser pour les entrées de la barre latérale.
Par exemple, avec la configuration suivante :
```js
starlight({  sidebar: [    {      label: 'Constellations',      // Générer automatiquement des liens pour le répertoire 'constellations'.      items: [{ autogenerate: { directory: 'constellations' } }],    },  ],});
```

Et la structure de fichiers suivante :
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carene.md
        - centaure.md
        - 

> **saisonnieres/**

          - andromede.md

La barre latérale suivante sera générée :
- 

> **Constellations**

  - [Carène](#_)
  - [Centaure](#_)
  - 

> **saisonnieres**

    - [Andromède](#_)

## Personnaliser les liens générés automatiquement dans le frontmatter <a id="personnaliser-les-liens-générés-automatiquement-dans-le-frontmatter"></a>

Utilisez le [champ `sidebar` du frontmatter](/fr/reference/frontmatter/#sidebar) dans différentes pages pour personnaliser les liens générés automatiquement.
Les options du frontmatter pour la barre latérale vous permettent de définir une [étiquette personnalisée](/fr/reference/frontmatter/#label), d’utiliser des [attributs personnalisés](/fr/reference/frontmatter/#attrs), d’ajouter un [badge](/fr/reference/frontmatter/#badge) à un lien, de [masquer](/fr/reference/frontmatter/#hidden) un lien de la barre latérale, ou de définir une [pondération de tri personnalisée](/fr/reference/frontmatter/#order).
*src/content/docs/exemple.md*

```md
---title: Ma pagesidebar:  # Définit une étiquette personnalisée pour le lien dans la barre latérale  label: Étiquette personnalisée  # Définit un ordre personnalisé pour le lien  # (les nombres plus petits sont affichés plus haut)  order: 2  # Ajoute un badge au lien  badge:    text: Nouveau    variant: tip---
```

Un groupe avec des liens générés automatiquement incluant une page avec le frontmatter ci-dessus générera la barre latérale suivante :
- 

> **Guides**

  - [Une page](#_)
  - [Étiquette personnaliséeNouveau](#_)
  - [Une autre page](#_)

## Badges <a id="badges"></a>

Les liens et les groupes peuvent également inclure une propriété `badge` pour afficher un badge à côté de leur étiquette.
```js
starlight({  sidebar: [    {      label: 'Étoiles',      items: [        // Un lien avec un badge « Supergéante ».        {          slug: 'etoiles/persei',          badge: 'Supergéante',        },      ],    },    // Un groupe avec un badge « Obsolète ».    {      label: 'Lunes',      badge: 'Obsolète',      items: [{ autogenerate: { directory: 'lunes' } }],    },  ],});
```

La configuration ci-dessus génère la barre latérale suivante :
- 

> **Étoiles**

  - [PerseiSupergéante](#_)
- 

> **LunesObsolète**

  - [Io](#_)
  - [Europe](#_)
  - [Ganymède](#_)

### Variantes de badges et style personnalisé <a id="variantes-de-badges-et-style-personnalisé"></a>

Personnalisez le style du badge en utilisant un objet avec les propriétés `text`, `variant`, et `class`.
La propriété `text` représente le contenu à afficher (par exemple, “Nouveau”).
Par défaut, le badge utilise la couleur d’accentuation de votre site. Pour utiliser un style de badge intégré, définissez la propriété `variant` à l’une des valeurs suivantes : `note`, `tip`, `danger`, `caution` ou `success`.
Facultativement, vous pouvez créer un style de badge personnalisé en définissant la propriété `class` à un nom de classe CSS.
```js
starlight({  sidebar: [    {      label: 'Étoiles',      items: [        // Un lien avec un badge « Ébauche » jaune.        {          slug: 'etoiles/sirius',          badge: { text: 'Ébauche', variant: 'caution' },        },      ],    },  ],});
```

La configuration ci-dessus génère la barre latérale suivante :
- 

> **Étoiles**

  - [SiriusÉbauche](#_)

En savoir plus sur [l’utilisation et la personnalisation des badges](/fr/components/badges/#utilisation).
## Attributs HTML personnalisés <a id="attributs-html-personnalisés"></a>

Les liens peuvent aussi inclure une propriété `attrs` pour ajouter des attributs HTML personnalisés à l’élément du lien.
Dans l’exemple suivant, `attrs` est utilisé pour ajouter un attribut `target="_blank"`, afin que le lien s’ouvre dans un nouvel onglet, et pour appliquer un attribut `style` personnalisé pour mettre en italique l’étiquette du lien :
```js
starlight({  sidebar: [    {      label: 'Ressources',      items: [        // Un lien externe vers le site de la NASA s'ouvrant dans un nouvel onglet.        {          label: 'NASA',          link: 'https://www.nasa.gov/',          attrs: { target: '_blank', style: 'font-style: italic' },        },      ],    },  ],});
```

La configuration ci-dessus génère la barre latérale suivante :
- 

> **Ressources**

  - [NASA](https://www.nasa.gov/)

### Attributs HTML personnalisés pour les liens générés automatiquement <a id="attributs-html-personnalisés-pour-les-liens-générés-automatiquement"></a>

Personnalisez les attributs HTML de tous les [liens générés automatiquement](#liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement) en définissant la propriété `attrs` dans la configuration `autogenerate`.
Différentes pages peuvent individuellement spécifier des attributs personnalisés en utilisant le [champ `sidebar.attrs` du frontmatter](/fr/reference/frontmatter/#attrs) qui sera fusionné avec la configuration `autogenerate.attrs`.
Par exemple, avec la configuration suivante :
```js
starlight({  sidebar: [    {      autogenerate: {        // Génère automatiquement des liens pour le répertoire 'constellations'.        directory: 'constellations',        // Met en italique toutes les étiquettes de liens générés automatiquement.        attrs: { style: 'font-style: italic' },      },    },  ],});
```

Et la structure de fichiers suivante :
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carene.md
        - centaure.md
        - 

> **saisonnieres/**

          - andromede.md

La barre latérale suivante sera générée avec tous les liens générés automatiquement en italique :
- [Carène](#_)
- [Centaure](#_)
- 

> **saisonnieres**

  - [Andromède](#_)

## Internationalisation <a id="internationalisation"></a>

Utilisez la propriété `translations` sur les liens et les groupes pour traduire l’étiquette du lien ou du groupe pour chaque langue prise en charge en spécifiant une étiquette d’identification de langue [BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags), par exemple `"en"`, `"ar"` ou `"zh-CN"`, comme clé et l’étiquette traduite comme valeur.
La propriété `label` sera utilisée pour la langue par défaut et pour les langues sans traduction.
```js
starlight({  sidebar: [    {      label: 'Constellations',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          label: 'Andromède',          translations: {            'pt-BR': 'Andrômeda',          },          slug: 'constellations/andromede',        },        {          label: 'Scorpion',          translations: {            'pt-BR': 'Escorpião',          },          slug: 'constellations/scorpion',        },      ],    },  ],});
```

Parcourir la documentation en portugais brésilien générera la barre latérale suivante :
- 

> **Constelação**

  - [Andrômeda](#_)
  - [Escorpião](#_)

### Internationalisation avec des liens internes <a id="internationalisation-avec-des-liens-internes"></a>

Les [liens internes](#liens-internes) utiliseront automatiquement les titres de page traduits depuis le frontmatter du contenu par défaut :
```js
starlight({  sidebar: [    {      label: 'Constellations',      translations: {        'pt-BR': 'Constelações',      },      items: [        { slug: 'constellations/andromede' },        { slug: 'constellations/scorpion' },      ],    },  ],});
```

Parcourir la documentation en portugais brésilien générera la barre latérale suivante :
- 

> **Constelações**

  - [Andrômeda](#_)
  - [Escorpião](#_)

Pour les sites multilingues, la valeur de la propriété `slug` n’inclut pas la portion de langue dans l’URL.
Par exemple, si vous avez des pages à `en/intro` et `pt-br/intro`, le slug est `intro` lors de la configuration de la barre latérale.
### Internationalisation avec des badges <a id="internationalisation-avec-des-badges"></a>

Pour les [badges](#badges), la propriété `text` peut être une chaîne de caractères, ou pour les sites multilingues, un objet avec des valeurs pour chaque langue différente.
Lors de l’utilisation de la forme d’objet, les clés doivent être des étiquettes d’identification de langue [BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags) (par exemple, `en`, `ar` ou `zh-CN`) :
```js
starlight({  sidebar: [    {      label: 'Constellations',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          slug: 'constellations/andromeda',          badge: {            text: {              fr: 'Nouveau',              'pt-BR': 'Novo',            },          },        },      ],    },  ],});
```

Parcourir la documentation en portugais brésilien générera la barre latérale suivante :
- 

> **Constelações**

  - [AndrômedaNovo](#_)

## Groupes rétractables <a id="groupes-rétractables"></a>

Les groupes de liens peuvent être rétractés par défaut en définissant la propriété `collapsed` à `true`.
```js
starlight({  sidebar: [    {      label: 'Constellations',      // Rétracte le groupe par défaut.      collapsed: true,      items: ['constellations/andromede', 'constellations/orion'],    },  ],});
```

La configuration ci-dessus génère la barre latérale suivante :
- 

> **Constellations**

  - [Andromède](#_)
  - [Orion](#_)

Les [sous-groupes générés automatiquement](#liens-g%C3%A9n%C3%A9r%C3%A9s-automatiquement) peuvent également être rétractés par défaut en définissant la propriété `autogenerate.collapsed` avec `true`.
```js
starlight({  sidebar: [    {      label: 'Constellations',      items: [        {          autogenerate: {            directory: 'constellations',            // Rétracte les sous-groupes générés automatiquement par défaut.            collapsed: true,          },        },      ],    },  ],});
```

La configuration ci-dessus génère la barre latérale suivante :
- 

> **Constellations**

  - [Carène](#_)
  - [Centaure](#_)
  - 

> **saisonnieres**

    - [Andromède](#_)