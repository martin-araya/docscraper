---
title: Umweltfreundliche Dokumentation | Starlight
source_url: https://starlight.astro.build/de/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:31.953781Z'
content_hash: c4f23f34201c26fc2eb61dbd19941b456a0a6d77b6f6be9c0653c9d3ef9ef000
breadcrumbs: []
parent: null
order: 62
license: null
---

# Umweltfreundliche Dokumentation <a id="_top"></a>

Schätzungen über die Auswirkungen der Webindustrie auf das Klima liegen zwischen [2 %](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) und [4 % der weltweiten Kohlenstoff­emissionen](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), was in etwa den Emissionen der Luftfahrtindustrie entspricht.
Es gibt viele komplexe Faktoren bei der Berechnung der ökologischen Auswirkungen einer Website, aber diese Anleitung enthält einige Tipps, wie du den ökologischen Fußabdruck deiner Docs-Website verringern kannst.
Die gute Nachricht ist, dass die Wahl von Starlight ein guter Anfang ist.
Laut dem Website Carbon Calculator ist diese Website [sauberer als 98 % der getesteten Websites](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) und erzeugt 0,01 g CO₂ pro Seitenbesuch.
## Seitengewicht <a id="seitengewicht"></a>

Je mehr Daten eine Website überträgt, desto mehr Energieressourcen benötigt sie.
Im April 2023 musste ein Nutzer laut [Daten aus dem HTTP-Archiv](https://httparchive.org/reports/state-of-the-web) für die durchschnittliche Seite mehr als 2 000 kB herunterladen.
Starlight erstellt Seiten, die so leicht wie möglich sind.
So lädt ein Benutzer beim ersten Besuch weniger als 50 kB an komprimierten Daten herunter - nur 2,5 % des Medianwerts des HTTP-Archivs.
Mit einer guten Caching-Strategie können nachfolgende Besuche sogar nur 10 kB herunterladen.
### Bilder <a id="bilder"></a>

Während Starlight eine gute Grundlage bietet, können Bilder, die du deinen Dokumentationsseiten hinzufügst, das Seitengewicht schnell erhöhen.
Starlight nutzt die [optimierte Asset-Unterstützung](https://docs.astro.build/de/guides/images/) von Astro, um lokale Bilder in deinen Markdown- und MDX-Dateien zu optimieren.
### UI-Komponenten <a id="ui-komponenten"></a>

Komponenten, die mit UI-Frameworks wie React oder Vue erstellt wurden, können leicht große Mengen an JavaScript zu einer Website hinzufügen.
Da Starlight auf Astro aufbaut, laden Komponenten wie diese dank [Astro Islands](https://docs.astro.build/de/concepts/islands/) standardmäßig **kein clientseitiges JavaScript**.
### Caching <a id="caching"></a>

Caching wird verwendet, um zu kontrollieren, wie lange ein Browser Daten speichert und wiederverwendet, die er bereits heruntergeladen hat.
Eine gute Caching-Strategie stellt sicher, dass ein Benutzer neue Inhalte so schnell wie möglich erhält, wenn sich diese ändern, vermeidet aber auch, dass derselbe Inhalt unnötigerweise immer wieder heruntergeladen wird, wenn er sich nicht geändert hat.
Die gebräuchlichste Art, das Zwischenspeichern zu konfigurieren, ist der [`Cache-Control` HTTP-Header](https://csswizardry.com/2019/03/cache-control-for-civilians/).
Wenn du Starlight verwendest, kannst du eine lange Cache-Zeit für alles im Verzeichnis `/_astro/` einstellen.
Dieses Verzeichnis enthält CSS, JavaScript und andere gebündelte Inhalte, die sicher für immer zwischengespeichert werden können, wodurch unnötige Downloads vermieden werden:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

Wie du das Caching konfigurierst, hängt von deinem Webhost ab. Zum Beispiel wendet Vercel diese Caching-Strategie für dich an, ohne dass eine Konfiguration erforderlich ist, während du [benutzerdefinierte Header für Netlify](https://docs.netlify.com/routing/headers/) einstellen kannst, indem du eine `public/_headers`-Datei zu deinem Projekt hinzufügst:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Stromverbrauch <a id="stromverbrauch"></a>

Die Art und Weise, wie eine Website aufgebaut ist, kann sich auf den Stromverbrauch auswirken, den sie auf dem Gerät des Benutzers benötigt.
Durch die Verwendung von minimalem JavaScript reduziert Starlight die Rechenleistung, die das Telefon, Tablet oder der Computer eines Nutzers zum Laden und Rendern von Seiten benötigt.
Sei jedoch vorsichtig, wenn du Funktionen wie analytische Tracking-Skripte oder JavaScript-lastige Inhalte wie Videoeinbettungen hinzufügst, da diese den Stromverbrauch der Seite erhöhen können.
Wenn du Analysen benötigst, solltest du eine schlanke Option wie [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/) oder [Plausible](https://plausible.io/) wählen.
Einbettungen wie YouTube- und Vimeo-Videos können verbessert werden, indem man auf [Laden des Videos bei Benutzerinteraktion](https://web.dev/iframe-lazy-loading/) wartet.
Pakete wie [`astro-embed`](https://www.npmjs.com/package/astro-embed) können bei gängigen Diensten helfen.
## Hosting <a id="hosting"></a>

Wo eine Website gehostet wird, kann einen großen Einfluss darauf haben, wie umweltfreundlich deine Dokumentationswebsite ist.
Rechenzentren und Serveranlagen können große ökologische Auswirkungen haben, einschließlich eines hohen Stromverbrauchs und eines intensiven Wasserverbrauchs.
Wenn du dich für einen Hoster entscheidest, der erneuerbare Energien einsetzt, wird deine Website weniger Kohlenstoff­emissionen verursachen. Das [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) ist ein Tool, das dir helfen kann, Hosting-Unternehmen zu finden.
## Gegenüberstellungen <a id="gegenüberstellungen"></a>

Bist du neugierig, wie andere Dokumentations-Frameworks im Vergleich abschneiden?
Diese Tests mit dem [Website Carbon Calculator](https://www.websitecarbon.com/) vergleichen ähnliche Seiten, die mit verschiedenen Tools erstellt wurden.
```mermaid
block-beta
columns 3
  h_0["<b>Framework</b>"]
  h_1["<b>CO₂ pro Seitenaufruf</b>"]
  h_2["<b>Bewertung</b>"]
  c_0_0["Starlight"]
  c_0_1["0,01 g"]
  c_0_2["A+"]
  c_1_0["VitePress"]
  c_1_1["0,04 g"]
  c_1_2["A+"]
  c_2_0["Read the Docs"]
  c_2_1["0,04 g"]
  c_2_2["A"]
  c_3_0["docsify"]
  c_3_1["0,04 g"]
  c_3_2["A"]
  c_4_0["Sphinx"]
  c_4_1["0,04 g"]
  c_4_2["A"]
  c_5_0["mdBook"]
  c_5_1["0,05 g"]
  c_5_2["A"]
  c_6_0["Vocs"]
  c_6_1["0,05 g"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0,08 g"]
  c_7_2["A"]
  c_8_0["Fumadocs"]
  c_8_1["0,09 g"]
  c_8_2["B"]
  c_9_0["Docusaurus"]
  c_9_1["0,09 g"]
  c_9_2["B"]
  c_10_0["Nextra"]
  c_10_1["0,10 g"]
  c_10_2["B"]
  c_11_0["Docus"]
  c_11_1["0,11 g"]
  c_11_2["B"]
  c_12_0["GitBook"]
  c_12_1["0,44 g"]
  c_12_2["F"]
  c_13_0["Mintlify"]
  c_13_1["0,73 g"]
  c_13_2["F"]
```

| Framework | CO₂ pro Seitenaufruf | Bewertung |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0,01 g | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0,04 g | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0,04 g | A |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0,04 g | A |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0,04 g | A |
| [mdBook](https://www.websitecarbon.com/website/rust-lang-github-io-mdbook/) | 0,05 g | A |
| [Vocs](https://www.websitecarbon.com/website/vocs-dev-docs/) | 0,05 g | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0,08 g | A |
| [Fumadocs](https://www.websitecarbon.com/website/fumadocs-dev-docs-ui/) | 0,09 g | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0,09 g | B |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0,10 g | B |
| [Docus](https://www.websitecarbon.com/website/docus-dev-en-getting-started-project-structure/) | 0,11 g | B |
| [GitBook](https://www.websitecarbon.com/website/gitbook-com-docs/) | 0,44 g | F |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 0,73 g | F |


Daten erhoben am 21. April 2026. Klicke auf einen Link, um aktuelle Zahlen zu sehen.
## Weitere Ressourcen <a id="weitere-ressourcen"></a>

### Werkzeuge <a id="werkzeuge"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### Artikel und Vorträge <a id="artikel-und-vorträge"></a>

- [„Building a greener web“](https://youtu.be/EfPoOt7T5lg), Vortrag von Michelle Barker
- [„Sustainable Web Development Strategies Within An Organization“](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), Artikel von Michelle Barker
- [„A sustainable web for everyone“](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), Vortrag von Tom Greenwood
- [„How Web Content Can Affect Power Usage“](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), Artikel von Benjamin Poulain und Simon Fraser