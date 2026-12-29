
# Symbole Referenz <a id="_top"></a>

Starlight bietet eine Reihe von eingebauten Symbolen, die du mithilfe der `<Icon>`-Komponente in deinem Inhalt anzeigen kannst.
## Symbole verwenden <a id="symbole-verwenden"></a>

Symbole können mit der [`<Icon>`](/de/components/icons/)-Komponente angezeigt werden.
Sie werden auch häufig in anderen Komponenten verwendet, wie [Karten](/de/components/cards/) oder Einstellungen wie [Hero-Aktionen](/de/reference/frontmatter/#hero).
## `StarlightIcon`-Typ <a id="starlighticon-typ"></a>

Verwende den TypeScript-Typ `StarlightIcon`, um die Namen der [in Starlight integrierten Symbole](#alle-symbole) zu referenzieren.
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## Alle Symbole <a id="alle-symbole"></a>

Nachstehend findest du eine Liste aller verfügbaren Symbole mit den zugehörigen Namen. Klicke auf ein Symbol, um den Namen in deine Zwischenablage zu kopieren.