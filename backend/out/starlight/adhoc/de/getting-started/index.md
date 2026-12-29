---
title: Erste Schritte | Starlight
source_url: https://starlight.astro.build/de/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:34.391385Z'
content_hash: 646e141702e2f80fc043de62fd56ba59a539bfa1ec0bccdab1a70cc849e4f1e9
breadcrumbs: []
parent: null
order: 63
license: null
---

# Erste Schritte <a id="_top"></a>

Starlight ist ein voll funktionsfähiges Dokumentations­framework, welches auf [Astro](https://astro.build) aufbaut.
Diese Anleitung wird dir helfen, mit einem neuen Projekt zu beginnen.
Sieh dir die [manuellen Einrichtungs­anweisungen](/de/manual-setup/) an, um Starlight zu einem bestehenden Astro-Projekt hinzuzufügen.
## Schnellstart <a id="schnellstart"></a>

### Erstelle ein neues Projekt <a id="erstelle-ein-neues-projekt"></a>

Du kannst ein neues Astro + Starlight Projekt mit dem folgenden Befehl erstellen:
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

Damit wird ein neues [Projektverzeichnis](/de/guides/project-structure/) mit allen erforderlichen Dateien und Konfigurationen für deine Website erstellt.
### Starte den Entwicklungsserver <a id="starte-den-entwicklungsserver"></a>

Wenn du lokal arbeitest, kannst du mit dem [Astro-Entwicklungsserver](https://docs.astro.build/de/reference/cli-reference/#astro-dev) eine Vorschau deiner Arbeit angezeigt bekommen und dein Browser wird automatisch aktualisiert, wenn du Änderungen vornimmst.
Führe in deinem Projektverzeichnis den folgenden Befehl aus, um den Entwicklungsserver zu starten:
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

Daraufhin wird eine Meldung mit der URL deiner lokalen Vorschau in deinem Terminal angezeigt.
Öffne diese URL, um deine Website zu betrachten.
### Inhalt hinzufügen <a id="inhalt-hinzufügen"></a>

Starlight ist bereit für dich, neuen Inhalt hinzuzufügen oder deine vorhandenen Dateien mitzubringen!
Füge neue Seiten zu deiner Website hinzu, indem du Markdown-Dateien im Verzeichnis `src/content/docs/` erstellst.
Lies mehr über dateibasiertes Routing und Unterstützung für MDX- und Markdoc-Dateien in der Anleitung [„Seiten“](/de/guides/pages/).
### Nächste Schritte <a id="nächste-schritte"></a>

- **Konfigurieren:** Erfahre mehr über die allgemeinen Optionen in [„Starlight anpassen“](/de/guides/customization/).
- **Navigieren:** Richte dir deine Seitenleiste mit der Anleitung [„Seitenleisten-Navigation“](/de/guides/sidebar/) ein.
- **Komponenten:** Entdecke die eingebauten Karten, Registerkarten und mehr in der Anleitung [„Komponenten“](/de/components/using-components/).
- **Erweitern:** Schau dir die Community-Erweiterungen in unseren Katalogen [„Plugins“](/de/resources/plugins/) und [„Themes“](/de/resources/themes/) an.
- **Veröffentlichen:** Veröffentliche deine Arbeit mit der Anleitung [„Bereitstellen deiner Website“](https://docs.astro.build/de/guides/deploy/) in der Astro-Dokumentation.

## Starlight aktualisieren <a id="starlight-aktualisieren"></a>

Starlight ist eine Astro-Integration. Dieses und andere Astro-Pakete kannst du aktualisieren, indem du den folgenden Befehl in deinem Terminal ausführst:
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

Eine vollständige Liste der Änderungen findest du im [Starlight Changelog](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md).
## Fehlerbehebung bei Starlight <a id="fehlerbehebung-bei-starlight"></a>

Benutze die Referenzseiten [Projekt­konfiguration](/de/reference/configuration/) und [Individuelle Seitenfrontmatter-Konfiguration](/de/reference/frontmatter/), um sicherzustellen, dass deine Starlight-Website richtig konfiguriert ist und funktioniert.
In den Anleitungen in der Seitenleiste findest du Hilfe beim Hinzufügen von Inhalten und Anpassen deiner Starlight-Website.
Wenn du deine Antwort nicht in dieser Dokumentation finden kannst, besuche bitte die [Astro-Dokumentation](https://docs.astro.build) für eine vollständige Dokumentation des darunterliegenden Frameworks.
Deine Frage lässt sich vielleicht beantworten, wenn du verstehst, wie Astro im Allgemeinen funktioniert, da Astro das Framework ist, auf dem Starlight basiert.
Du kannst auch nach bekannten [Starlight-Problemen auf GitHub](https://github.com/withastro/starlight/issues) suchen und im [Astro Discord](https://astro.build/chat/) Hilfe von unserer aktiven, freundlichen Community erhalten! Poste Fragen in unserem `#support` Forum mit dem „starlight“ Tag oder besuche unseren speziellen `#starlight`-Kanal, um über die aktuelle Entwicklung und mehr zu diskutieren!