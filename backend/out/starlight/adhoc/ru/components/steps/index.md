---
title: Шаги | Starlight
source_url: https://starlight.astro.build/ru/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:35.293655Z'
content_hash: dbc12c73f6bfc052007879de9f4f0c9bf322616c8b51276bf542dddd4112606b
breadcrumbs: []
parent: null
order: 478
license: null
---

# Шаги <a id="_top"></a>

Для стилизации нумерованного списка задач, при создании пошаговых руководств, используйте компонент `<Steps>`.
*Превью*

1. Создайте новый проект Starlight:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. Напишите первую страницу документации.

## Импорт <a id="импорт"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Используйте компонент `<Steps>` для стилизации нумерованных списков задач.
Это удобно для сложных пошаговых руководств, где каждый шаг должен быть чётко выделен.
Оберните `<Steps>` вокруг стандартного упорядоченного списка Markdown.
Внутри `<Steps>` применим весь обычный синтаксис Markdown.
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. Импортируйте компонент в свой MDX-файл:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Оберните `<Steps>` вокруг элементов упорядоченного списка.
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. Импортируйте компонент в свой MDX-файл:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Оберните `<Steps>` вокруг элементов упорядоченного списка.
{% /steps %}
```
*Превью*

1. Импортируйте компонент в свой MDX-файл:

```js
import { Steps } from '@astrojs/starlight/components';
```
2. Оберните `<Steps>` вокруг элементов упорядоченного списка.

## Параметры `<Steps>` <a id="параметры-steps"></a>

**Реализация:** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
Компонент `<Steps>` не принимает никаких параметров.