---
title: Seitenleisten-Navigation | Starlight
source_url: https://starlight.astro.build/de/guides/sidebar
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:46.416553Z'
content_hash: d0eec081990ef6aa0ef40c02c6e444042cbf22a04b3e54ae08957fe59392a94e
breadcrumbs: []
parent: null
order: 72
license: null
---

# Seitenleisten-Navigation <a id="_top"></a>

Eine gut organisierte Seitenleiste ist der Schlüssel zu einer guten Dokumentation, da sie einer der Hauptwege ist, auf denen die Benutzer durch deine Website navigieren werden. Starlight bietet eine ganze Reihe von Optionen, um das Layout und den Inhalt der Seitenleiste anzupassen.
## Standard-Seitenleiste <a id="standard-seitenleiste"></a>

Standardmäßig erzeugt Starlight automatisch eine Seitenleiste, die auf der Dateistruktur deiner Dokumentation basiert und die Eigenschaft `title` jeder Datei als Seitenleisten­eintrag verwendet.
Zum Beispiel wird mit der folgenden Dateistruktur:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromeda.md
        - orion.md
      - 

> **stars/**

        - betelgeuse.md

Die folgende Seitenleiste automatisch generiert:
- 

> **constellations**

  - [Andromeda](#_)
  - [Orion](#_)
- 

> **stars**

  - [Beteigeuze](#_)

Erfahre mehr über autogenerierte Seitenleisten im Abschnitt [autogenerierte Links](#automatisch-generierte-links).
## Links und Linkgruppen hinzufügen <a id="links-und-linkgruppen-hinzufügen"></a>

Um die Links und Gruppen von Links deiner Seitenleiste (innerhalb einer einklappbaren Kopfzeile) zu konfigurieren, verwende die Eigenschaft [`starlight.sidebar`](/de/reference/configuration/#sidebar) in `astro.config.mjs`.
Durch die Kombination von Links und Gruppen kannst du eine Vielzahl von Seitenleisten­layouts erstellen.
### Interne Links <a id="interne-links"></a>

Füge einen Link zu einer Seite in `src/content/docs/` mithilfe eines Objekts mit der Eigenschaft `slug` hinzu.
Der Titel der verlinkten Seite wird standardmäßig als Bezeichnung verwendet.
Zum Beispiel wird mit der folgenden Konfiguration:
```js
starlight({  sidebar: [    { slug: 'constellations/andromeda' },    { slug: 'constellations/orion' },  ],});
```

Und der folgenden Dateistruktur:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromeda.md
        - orion.md

Die folgende Seitenleiste erstellt:
- [Andromeda](#_)
- [Orion](#_)

Um die Werte zu überschreiben, die aus dem Frontmatter einer verlinkten Seite abgeleitet werden, kannst du die Eigenschaften `label`, [`translations`](#internationalisierung) und [`attrs`](#benutzerdefinierte-html-attribute) hinzufügen.
Unter [„Anpassen von automatisch generierten Links“](#autogenerierte-links-im-frontmatter-anpassen) findest du weitere Informationen über die Steuerung des Erscheinungsbildes der Seitenleiste über das Frontmatter der Seite.
#### Kürzel für interne Links <a id="kürzel-für-interne-links"></a>

Interne Links können auch angegeben werden, indem nur ein String für den Slug der Seite als Kurzform angegeben wird.
Die folgende Konfiguration entspricht zum Beispiel der obigen Konfiguration, die `slug` verwendet:
```js
starlight({  sidebar: ['constellations/andromeda', 'constellations/orion'],});
```

### Andere Links <a id="andere-links"></a>

Füge einen Link zu einer externen oder Nicht-Dokumentations-Seite hinzu, indem du ein Objekt mit den Eigenschaften `label` und `link` verwendest.
```js
starlight({  sidebar: [    // Ein Link zu einer Nicht-Dokumentations-Seite auf dieser Website.    { label: 'Meteor-Laden', link: '/laden/' },    // Ein externer Link zur NASA-Website.    { label: 'NASA', link: 'https://www.nasa.gov/' },  ],});
```

Die obige Konfiguration erzeugt die folgende Seitenleiste:
- [Meteor-Laden](#_)
- [NASA](https://www.nasa.gov/)

### Gruppen <a id="gruppen"></a>

Du kannst deine Seitenleiste strukturieren, indem du zusammengehörige Links unter einer zusammenklappbaren Überschrift gruppierst.
Gruppen können sowohl Links als auch andere Untergruppen enthalten.
Füge eine Gruppe mit einem Objekt mit den Eigenschaften `label` und `items` hinzu.
Das `label` wird als Überschrift für die Gruppe verwendet.
Füge Links oder Untergruppen zu dem `items` Array hinzu.
```js
starlight({  sidebar: [    // Eine Gruppe von Links mit der Bezeichnung 'Konstellationen'.    {      label: 'Konstellationen',      items: [        'constellations/carina',        'constellations/centaurus',        // Eine verschachtelte Gruppe von Links für saisonale Konstellationen.        {          label: 'Saisonale',          items: [            'constellations/andromeda',            'constellations/orion',            'constellations/ursa-minor',          ],        },      ],    },  ],});
```

Die obige Konfiguration erzeugt die folgende Seitenleiste:
- 

> **Konstellationen**

  - [Kiel des Schiffes](#_)
  - [Zentaur](#_)
  - 

> **Saisonale**

    - [Andromeda](#_)
    - [Orion](#_)
    - [Kleiner Bär](#_)

### Automatisch generierte Links <a id="automatisch-generierte-links"></a>

Starlight kann automatisch Links in deiner Seitenleiste erzeugen, die auf einem Verzeichnis deiner Dokumente basieren.
Dies ist hilfreich, wenn du nicht jedes Element der Seitenleiste manuell in eine Gruppe eintragen willst.
Standardmäßig werden die Seiten in alphabetischer Reihenfolge nach der Datei [`id`](/de/reference/route-data/#id) sortiert.
Füge automatisch generierte Links hinzu, indem du ein Objekt mit der Eigenschaft `autogenerate` verwendest.
In der Konfiguration von `autogenerate` muss das `directory` angegeben werden, das für die Einträge in der Seitenleiste verwendet werden soll.
Zum Beispiel wird mit der folgenden Konfiguration:
```js
starlight({  sidebar: [    {      label: 'Konstellationen',      // Automatisches Erzeugen von Links für das Verzeichnis 'constellations'.      items: [{ autogenerate: { directory: 'constellations' } }],    },  ],});
```

Und der folgenden Dateistruktur:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carina.md
        - centaurus.md
        - 

> **seasonal/**

          - andromeda.md

Die folgende Seitenleiste erzeugt:
- 

> **Konstellationen**

  - [Kiel des Schiffes](#_)
  - [Zentaur](#_)
  - 

> **seasonal**

    - [Andromeda](#_)

## Autogenerierte Links im Frontmatter anpassen <a id="autogenerierte-links-im-frontmatter-anpassen"></a>

Verwende das [`sidebar`-Frontmatter-Feld](/de/reference/frontmatter/#sidebar) in einzelnen Seiten, um automatisch generierte Links anzupassen.
Mit den Frontmatter-Optionen in der Seitenleiste kannst du eine [benutzerdefinierte Bezeichnung](/de/reference/frontmatter/#label) festlegen, [benutzerdefinierte Attribute](/de/reference/frontmatter/#attrs) verwenden, ein [Abzeichen](/de/reference/frontmatter/#badge) zu einem Link hinzufügen, einen Link aus der Seitenleiste [verstecken](/de/reference/frontmatter/#hidden) oder eine [eigene Reihenfolge](/de/reference/frontmatter/#order) definieren.
*src/content/docs/example.md*

```md
---title: Meine Seitesidebar:  # Setzt eine eigene Beschriftung für den Link  label: Benutzerdefinierte Seitenleistenbeschriftung  # Lege eine benutzerdefinierte Reihenfolge für den Link fest (niedrigere Zahlen werden weiter oben angezeigt)  order: 2  # Füge dem Link ein Abzeichen hinzu  badge:    text: Neu    variant: tip---
```

Eine Gruppe mit autogenerierten Links, die eine Seite mit dem obigen Frontmatter enthält, erzeugt die folgende Seitenleiste:
- 

> **Anleitungen**

  - [Eine Seite](#_)
  - [Benutzerdefinierte SeitenleistenbeschriftungNeu](#_)
  - [Andere Seite](#_)

## Abzeichen <a id="abzeichen"></a>

Links und Gruppen können auch eine `badge`-Eigenschaft enthalten, um ein Abzeichen neben dem jeweiligen Text anzuzeigen.
```js
starlight({  sidebar: [    {      label: 'Sterne',      items: [        // Ein Link mit einem „Überriese“-Abzeichen.        {          slug: 'stars/persei',          badge: 'Überriese',        },      ],    },    // Eine Gruppe mit einem „Veraltet“-Abzeichen.    {      label: 'Monde',      badge: 'Veraltet',      items: [{ autogenerate: { directory: 'moons' } }],    },  ],});
```

Die obige Konfiguration erzeugt die folgende Seitenleiste:
- 

> **Sterne**

  - [PerseiÜberriese](#_)
- 

> **MondeVeraltet**

  - [Io](#_)
  - [Europa](#_)
  - [Ganymed](#_)

### Abzeichenvarianten <a id="abzeichenvarianten"></a>

Passe das Design des Abzeichens mit einem Objekt mit den Eigenschaften `text`, `variant` und `class` an.
Der `text` steht für den anzuzeigenden Inhalt (z. B. „Neu“).
Überschreibe das `default`-Styling, das die Akzentfarbe deiner Website verwendet, indem du die Eigenschaft `variant` auf einen der folgenden Werte setzt: `note`, `tip`, `danger`, `caution` oder `success`.
Optional kannst du einen benutzerdefinierten Abzeichenstil erstellen, indem du die Eigenschaft `class` auf einen CSS-Klassennamen setzt.
```js
starlight({  sidebar: [    {      label: 'Sterne',      items: [        // Ein Link mit einem gelben „Platzhalter“-Abzeichen.        {          slug: 'stars/sirius',          badge: { text: 'Platzhalter', variant: 'caution' },        },      ],    },  ],});
```

Die obige Konfiguration erzeugt die folgende Seitenleiste:
- 

> **Sterne**

  - [SiriusPlatzhalter](#_)

Erfahre mehr über [Verwendung und Anpassung von Badges](/de/components/badges/#verwendung).
## Benutzerdefinierte HTML-Attribute <a id="benutzerdefinierte-html-attribute"></a>

Links können auch eine Eigenschaft `attrs` enthalten, um dem Link-Element benutzerdefinierte HTML-Attribute hinzuzufügen.
Im folgenden Beispiel wird `attrs` verwendet, um ein `target="_blank"`-Attribut hinzuzufügen, sodass der Link in einem neuen Tab geöffnet wird, und um ein benutzerdefiniertes `style`-Attribut anzuwenden, um die Linkbeschriftung kursiv zu machen:
```js
starlight({  sidebar: [    {      label: 'Ressourcen',      items: [        // Ein externer Link zur NASA-Website, der in einem neuen Tab geöffnet wird.        {          label: 'NASA',          link: 'https://www.nasa.gov/',          attrs: { target: '_blank', style: 'font-style: italic' },        },      ],    },  ],});
```

Die obige Konfiguration erzeugt die folgende Seitenleiste:
- 

> **Ressourcen**

  - [NASA](https://www.nasa.gov/)

### Benutzerdefinierte HTML-Attribute für automatisch generierte Links <a id="benutzerdefinierte-html-attribute-für-automatisch-generierte-links"></a>

Du kannst die HTML-Attribute aller [automatisch generierten Links](#automatisch-generierte-links) anpassen, indem du die Eigenschaft `attrs` in der Konfiguration `autogenerate` festlegst.
Einzelne Seiten können eigene Attribute über das [`sidebar.attrs`-Frontmatter-Feld](/de/reference/frontmatter/#attrs) festlegen, welches mit der `autogenerate.attrs`-Konfiguration zusammengeführt wird.
Zum Beispiel wird mit der folgenden Konfiguration:
```js
starlight({  sidebar: [    {      autogenerate: {        // Erstelle automatisch Links für das Verzeichnis 'constellations'.        directory: 'constellations',        // Alle automatisch generierten Link-Bezeichnungen kursiv darstellen.        attrs: { style: 'font-style: italic' },      },    },  ],});
```

Und der folgenden Dateistruktur:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carina.md
        - centaurus.md
        - 

> **seasonal/**

          - andromeda.md

Die folgende Seitenleiste mit allen automatisch generierten Links in Kursivschrift erstellt:
- [Kiel des Schiffes](#_)
- [Zentaur](#_)
- 

> **seasonal**

  - [Andromeda](#_)

## Internationalisierung <a id="internationalisierung"></a>

Verwende die Eigenschaft `translations` für Link- und Gruppeneinträge, um die Link- oder Gruppenbeschriftung für jede unterstützte Sprache zu übersetzen, indem du ein [BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags) Sprach-Tag, z. B. `"en"`, `"ar"`, oder `"zh-CN"`, als Schlüssel und die übersetzte Beschriftung als Wert angibst.
Die Eigenschaft `label` wird für das Standard­gebietsschema und für Sprachen ohne Übersetzung verwendet.
```js
starlight({  sidebar: [    {      label: 'Konstellationen',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          label: 'Andromeda',          translations: {            'pt-BR': 'Andrômeda',          },          slug: 'constellations/andromeda',        },        {          label: 'Skorpion',          translations: {            'pt-BR': 'Escorpião',          },          slug: 'constellations/scorpius',        },      ],    },  ],});
```

Wenn du die Dokumentation in brasilianischem Portugiesisch durchsuchst, wird die folgende Seitenleiste angezeigt:
- 

> **Constelação**

  - [Andrômeda](#_)
  - [Escorpião](#_)

### Internationalisierung mit internen Links <a id="internationalisierung-mit-internen-links"></a>

[Interne Links](#interne-links) verwenden standardmäßig automatisch übersetzte Seitentitel aus dem Frontmatter des Inhalts:
```js
starlight({  sidebar: [    {      label: 'Konstellationen',      translations: {        'pt-BR': 'Constelações',      },      items: [        { slug: 'constellations/andromeda' },        { slug: 'constellations/scorpius' },      ],    },  ],});
```

Wenn du die Dokumentation in brasilianischem Portugiesisch durchsuchst, wird die folgende Seitenleiste angezeigt:
- 

> **Constelações**

  - [Andrômeda](#_)
  - [Escorpião](#_)

Bei mehrsprachigen Websites enthält der Wert von `slug` nicht den sprachlichen Teil der URL.
Wenn du zum Beispiel Seiten unter `en/intro` und `pt-br/intro` hast, ist der Slug `intro`, wenn du die Seitenleiste konfigurierst.
### Internationalisierung mit Badges <a id="internationalisierung-mit-badges"></a>

Für [Abzeichen](#abzeichen) kann die Eigenschaft `text` ein String sein oder für mehrsprachige Seiten ein Objekt mit Werten für jedes unterschiedliche Gebietsschema.
Wenn du die Objektform verwendest, müssen die Schlüssel [BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags) Tags sein (z. B. `en`, `ar` oder `zh-CN`):
```js
starlight({  sidebar: [    {      label: 'Konstellationen',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          slug: 'constellations/andromeda',          badge: {            text: {              de: 'Neu',              'pt-BR': 'Novo',            },          },        },      ],    },  ],});
```

Wenn du die Dokumentation in brasilianischem Portugiesisch durchsuchst, wird die folgende Seitenleiste angezeigt:
- 

> **Constelações**

  - [AndrômedaNovo](#_)

## Zusammenklappen von Gruppen <a id="zusammenklappen-von-gruppen"></a>

Gruppen von Links können standardmäßig eingeklappt werden, indem man die Eigenschaft `collapsed` auf `true` setzt.
```js
starlight({  sidebar: [    {      label: 'Konstellationen',      // Schließe die Gruppe standardmäßig.      collapsed: true,      items: ['constellations/andromeda', 'constellations/orion'],    },  ],});
```

Die obige Konfiguration erzeugt die folgende Seitenleiste:
- 

> **Konstellationen**

  - [Andromeda](#_)
  - [Orion](#_)

[Automatisch generierte Untergruppen](#automatisch-generierte-links) können standardmäßig eingeklappt werden, indem du die Eigenschaft `autogenerate.collapsed` auf `true` setzt.
```js
starlight({  sidebar: [    {      label: 'Konstellationen',      items: [        {          autogenerate: {            directory: 'constellations',            // Klappe automatisch generierte Untergruppen standardmäßig ein.            collapsed: true,          },        },      ],    },  ],});
```

Die obige Konfiguration erzeugt die folgende Seitenleiste:
- 

> **Konstellationen**

  - [Kiel des Schiffes](#_)
  - [Zentaur](#_)
  - 

> **seasonal**

    - [Andromeda](#_)