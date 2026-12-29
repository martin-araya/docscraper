---
title: Иконки | Starlight
source_url: https://starlight.astro.build/ru/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:32.092801Z'
content_hash: e1ade59bfb16b8edc34bf199654ab93f2f2b19b0413904f120910facba5a0ec5
breadcrumbs: []
parent: null
order: 496
license: null
---

# Иконки <a id="_top"></a>

Starlight предоставляет набор общих иконок, которые вы можете отображать в своем контенте, используя компонент `<Icon>`.
## Использование иконок <a id="использование-иконок"></a>

Иконки можно отображать с помощью компонента [`<Icon>`](/ru/components/icons/).
Они также часто используются в других компонентах, таких как [карточки](/ru/components/cards/) или в настройках, таких как [hero](/ru/reference/frontmatter/#hero).
## Тип `StarlightIcon` <a id="тип-starlighticon"></a>

Используйте тип TypeScript `StarlightIcon`, чтобы ссылаться на названия [встроенных иконок Starlight](#%D0%B2%D1%81%D0%B5-%D0%B8%D0%BA%D0%BE%D0%BD%D0%BA%D0%B8).
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## Все иконки <a id="все-иконки"></a>

Список всех доступных иконок показан ниже с их соответствующими именами. Кликните по значку, чтобы скопировать код компонента для него.