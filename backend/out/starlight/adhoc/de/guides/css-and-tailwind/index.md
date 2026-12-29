---
title: CSS & Styling | Starlight
source_url: https://starlight.astro.build/de/guides/css-and-tailwind
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:21.953923Z'
content_hash: 043d231d531b944f4a6cad722ceef4a53535aa1484204ec4e7c8ec15f75e19fb
breadcrumbs: []
parent: null
order: 65
license: null
---

# CSS & Styling <a id="_top"></a>

Du kannst deine Starlight-Website mit benutzerdefinierten CSS-Dateien gestalten oder das Starlight Tailwind-Plugin verwenden.
Wenn du nach einer schnellen Möglichkeit suchst, das standardmäßige Aussehen deiner Website abzuändern, dann schau dir die [Community-Themes](/de/resources/themes/) an.
## Benutzerdefinierte CSS-Styles <a id="benutzerdefinierte-css-styles"></a>

Passe die Styles deiner Starlight-Website an, indem du zusätzliche CSS-Dateien bereitstellst, um die Standard-Styles von Starlight zu verändern oder zu erweitern.
1. Füge eine CSS-Datei zu deinem `src/`-Verzeichnis hinzu.
Du kannst zum Beispiel eine größere Standard-Spaltenbreite und eine größere Textgröße für den Seitentitel festlegen:

*src/styles/custom.css*

```css
:root {  --sl-content-width: 50rem;  --sl-text-5xl: 3.5rem;}
```
2. Füge in `astro.config.mjs` den Pfad zu deiner CSS-Datei zum `customCss`-Array hinzu:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit benutzerdefiniertem CSS',      customCss: [        // Relativer Pfad zu deiner benutzerdefinierten CSS-Datei        './src/styles/custom.css',      ],    }),  ],});
```

Du kannst dir alle CSS-Eigenschaften, die von Starlight verwendet werden und die du einstellen kannst, um deine Website anzupassen, in der [Datei `props.css` auf GitHub](https://github.com/withastro/starlight/blob/main/packages/starlight/src/style/props.css) ansehen.
### Kaskadenschichten <a id="kaskadenschichten"></a>

Starlight verwendet intern [Kaskadenschichten](https://developer.mozilla.org/en-US/docs/Learn/CSS/Building_blocks/Cascade_layers), um die Reihenfolge der Styles zu verwalten.
Dies gewährleistet eine vorhersehbare CSS-Reihenfolge und ermöglicht einfachere Überschreibungen.
Jedes benutzerdefinierte CSS ohne Schichten überschreibt die Standardstile von Starlight.
Wenn du Kaskadenschichten verwendest, kannst du [`@layer`](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) in deinem benutzerdefinierten CSS verwenden, um die Rangfolge der verschiedenen Schichten in Bezug auf die Styles der Schicht `starlight` festzulegen:
*src/styles/custom.css*

```css
@layer my-reset, starlight, my-overrides;
```

Das obige Beispiel definiert eine benutzerdefinierte Schicht namens `my-reset`, die vor allen Starlight-Schichten angewendet wird, und eine weitere Schicht namens `my-overrides`, die nach allen Starlight-Schichten angewendet wird.
Alle Styles in der Schicht `my-overrides` haben Vorrang vor den Styles von Starlight, aber Starlight kann immer noch Styles ändern, die in der Schicht `my-reset` festgelegt wurden.
## Tailwind CSS <a id="tailwind-css"></a>

Die Unterstützung für Tailwind CSS v4 in Astro-Projekten wird durch das [Tailwind Vite-Plugin](https://tailwindcss.com/docs/installation/using-vite) bereitgestellt.
Starlight bietet komplementäres CSS, um Tailwind für die Kompatibilität mit den Styles von Starlight zu konfigurieren.
Das Starlight Tailwind CSS wendet die folgende Konfiguration an:
- Konfiguriert Tailwinds `dark:`-Varianten so, dass sie mit Starlights Dark Mode funktionieren.
- Verwendet Tailwind [Themenfarben und Schriftarten](#starlight-mit-tailwind-designen) in Starlights UI.
- Stellt wesentliche Teile der Preflight-Reset-Styles von Tailwind wieder her.

### Erstelle ein neues Projekt mit Tailwind <a id="erstelle-ein-neues-projekt-mit-tailwind"></a>

Starte ein neues, mit Tailwind CSS vorkonfiguriertes Starlight-Projekt, indem du `create astro` verwendest:
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight/tailwind
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight/tailwind
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight/tailwind
```

### Tailwind zu einem bestehenden Projekt hinzufügen <a id="tailwind-zu-einem-bestehenden-projekt-hinzufügen"></a>

Wenn du bereits eine Starlight-Website hast und Tailwind CSS hinzufügen möchtest, folge dieser Anleitung.
1. Richte Tailwind in deinem Projekt ein, indem du den folgenden Befehl ausführst und den Anweisungen in deinem Terminal folgst:
[npm](#tab-panel-1-0)[pnpm](#tab-panel-1-1)[Yarn](#tab-panel-1-2)`npx astro add tailwind``pnpm astro add tailwind``yarn astro add tailwind`
2. Installiere das Tailwind-Kompatibilitätspaket von Starlight:
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @astrojs/starlight-tailwind``pnpm add @astrojs/starlight-tailwind``yarn add @astrojs/starlight-tailwind`
3. Ersetze für die Kompatibilität mit Starlight den Inhalt der von Astro erzeugten Datei `src/styles/global.css`:

Diese Tailwind-Theme-Konfiguration legt die Reihenfolge der [Kaskadenschichten](#kaskadenschichten) von Starlight fest, importiert das ergänzende CSS von Starlight für Tailwind und importiert die Theme- und Utility-Styles von Tailwind.
Wenn dein Projekt eine zusätzliche Tailwind-Konfiguration erfordert, schau dir den Abschnitt [„Mehrere Tailwind-Konfigurationen verwenden“](#mehrere-tailwind-konfigurationen-verwenden) an.

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
```
4. Aktualisiere die Starlight-Konfiguration, um die Tailwind-CSS-Datei als erstes Element im Array `customCss` hinzuzufügen:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import tailwindcss from '@tailwindcss/vite';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit Tailwind',      customCss: [        // Pfad zu deinen grundlegenden Tailwind-Styles:        './src/styles/global.css',      ],    }),  ],  vite: { plugins: [tailwindcss()] },});
```

### Starlight mit Tailwind designen <a id="starlight-mit-tailwind-designen"></a>

Wenn du ein [neues Starlight-Projekt mit Tailwind erstellst](#erstelle-ein-neues-projekt-mit-tailwind) oder [Tailwind zu einem bestehenden Starlight-Projekt hinzufügst](#tailwind-zu-einem-bestehenden-projekt-hinzuf%C3%BCgen), verwendet Starlight die Werte aus deiner [Tailwind-Themenkonfiguration](https://tailwindcss.com/docs/theme) in der Datei `src/styles/global.css`, um die Benutzeroberfläche zu gestalten.
Wenn diese Option aktiviert ist, überschreiben die folgenden benutzerdefinierten CSS-Eigenschaften die Standardstile von Starlight:
- `--color-accent-*` - wird für Links und die Hervorhebung des aktuellen Elements verwendet
- `--color-gray-*` - wird für Hintergrundfarben und Rahmen verwendet
- `--font-sans` - wird für UI und Inhaltstext verwendet
- `--font-mono` - wird für Code-Beispiele verwendet

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
@theme {  /*  Deine bevorzugte Schriftart.  Starlight verwendet standardmäßig eine Systemschriftart.  */  --font-sans: 'Atkinson Hyperlegible';  /*  Deine bevorzugte Code-Schriftart.  Starlight verwendet standardmäßig die Systemschriftart Monospace.  */  --font-mono: 'IBM Plex Mono';  /*  Deine bevorzugte Akzentfarbe.  Indigo entspricht am ehesten den Standardeinstellungen von Starlight.  */  --color-accent-50: var(--color-indigo-50);  --color-accent-100: var(--color-indigo-100);  --color-accent-200: var(--color-indigo-200);  --color-accent-300: var(--color-indigo-300);  --color-accent-400: var(--color-indigo-400);  --color-accent-500: var(--color-indigo-500);  --color-accent-600: var(--color-indigo-600);  --color-accent-700: var(--color-indigo-700);  --color-accent-800: var(--color-indigo-800);  --color-accent-900: var(--color-indigo-900);  --color-accent-950: var(--color-indigo-950);  /*  Deine bevorzugte Grauskala.  Zink kommt den Standardeinstellungen von Starlight am nächsten.  */  --color-gray-50: var(--color-zinc-50);  --color-gray-100: var(--color-zinc-100);  --color-gray-200: var(--color-zinc-200);  --color-gray-300: var(--color-zinc-300);  --color-gray-400: var(--color-zinc-400);  --color-gray-500: var(--color-zinc-500);  --color-gray-600: var(--color-zinc-600);  --color-gray-700: var(--color-zinc-700);  --color-gray-800: var(--color-zinc-800);  --color-gray-900: var(--color-zinc-900);  --color-gray-950: var(--color-zinc-950);}
```

### Mehrere Tailwind-Konfigurationen verwenden <a id="mehrere-tailwind-konfigurationen-verwenden"></a>

Mehrere Tailwind-Konfigurationen können verwendet werden, um verschiedene Styles auf verschiedene Teile deiner Website anzuwenden, z. B. wenn du [Starlight in einem Unterpfad verwendest](/de/manual-setup/#starlight-mit-einem-anderen-pfad-verwenden) oder wenn du [benutzerdefinierte Seiten](/de/guides/pages/#benutzerdefinierte-seiten) zu deiner Website hinzufügst.
Du möchtest vielleicht die Preflight-Reset-Styles von Tailwind auf deinen benutzerdefinierten Seiten verwenden und trotzdem die Kompatibilitätsschicht von Starlight auf Starlight-Seiten anwenden.
Die folgende Tailwind-CSS-Konfiguration richtet Tailwind ohne Plugins oder zusätzliche Einstellungen ein und kann als Ausgangspunkt für Seiten verwendet werden, die nicht mit Starlight erstellt wurden:
*src/styles/custom-pages-tailwind.css*

```css
/* Lade Tailwind ohne die zusätzlichen CSS-Dateien von Starlight. */@import 'tailwindcss';
```

1. Nimm für Starlight-Seiten deine bevorzugte Tailwind-CSS-Konfiguration, indem du [„Tailwind zu einem bestehenden Projekt hinzufügen“](#tailwind-zu-einem-bestehenden-projekt-hinzuf%C3%BCgen) befolgst.
2. Wende für andere Seiten deine bevorzugte Tailwind-CSS-Konfiguration an, indem du sie dort importierst. Das geschieht oft in einer Layout-Komponente, damit die Tailwind-Styles auf allen Seiten mit demselben Layout verwendet werden können.

*src/layouts/CustomPageLayout.astro*

```text
---import '../styles/custom-pages-tailwind.css';---
```

Weitere Infos zu Tailwind-Theme-Konfigurationen findest du in der [Tailwind CSS-Dokumentation](https://tailwindcss.com/docs/theme).
## Themes <a id="themes"></a>

Das Farbtheme von Starlight kann gesteuert werden, indem die Standard­einstellungen überschrieben werden.
Diese Variablen werden in der gesamten Benutzeroberfläche verwendet, wobei eine Reihe von Grautönen für Text- und Hintergrundfarben sowie eine Akzentfarbe für Links und zur Hervorhebung aktueller Elemente in der Navigation verwendet werden.
### Farbdesign-Editor <a id="farbdesign-editor"></a>

Verwende die Schieberegler unten, um die Akzent- und Graufarbpalette von Starlight zu ändern.
Die dunklen und hellen Vorschaubereiche zeigen die resultierenden Farben, und die gesamte Seite wird ebenfalls aktualisiert, um deine Änderungen anzuzeigen.
Verwende die Option Kontraststufe, um festzulegen, welche der Richtlinie für die Zugänglichkeit von Webinhalten [Farbkontrast­standards](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Understanding_WCAG/Perceivable/Color_contrast) erfüllt werden soll.
Wenn du mit deinen Änderungen zufrieden bist, kopiere den CSS- oder Tailwind-Code unten und verwende ihn in deinem Projekt.
Voreinstellungen
<!-- tab: CSS -->
<!-- tab: Tailwind -->