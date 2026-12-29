---
title: Код | Starlight
source_url: https://starlight.astro.build/ru/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:53.165482Z'
content_hash: 661f5a0603f0ced587f7844b5ae82cad782ebc616d5871b9d372788aefb7d02e
breadcrumbs: []
parent: null
order: 473
license: null
---

# Код <a id="_top"></a>

Компонент `<Code>` отображает код с подсветкой синтаксиса.
Это полезно, когда использование [блоков кода Markdown](/ru/guides/authoring-content/#%D0%B1%D0%BB%D0%BE%D0%BA%D0%B8-%D0%BA%D0%BE%D0%B4%D0%B0) невозможно, например, для отображения данных, поступающих из внешних источников, таких как файлы, базы данных или API.
*Превью*

*example.md*

```md
## Добро пожаловать
Привет из **космоса**!
```

## Импорт <a id="импорт"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Используйте компонент `<Code>` для отображения кода с подсветкой синтаксиса, например, при отображении кода, полученного из внешних источников.
См. главу [Компонент кода](https://expressive-code.com/key-features/code-component/) в документации Expressive Code для получения полной информации о параметрах, которые поддерживает `<Code>`.
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log('Это может быть файл или CMS!');`;export const fileName = 'example.js';export const highlights = ['файл', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log('Это может быть файл или CMS!');"   lang="js"   title="example.js"   meta="'файл' 'CMS'" /%}
```
*Превью*

*example.js*

```js
console.log('Это может быть файл или CMS!');
```

### Отображение импортированного кода <a id="отображение-импортированного-кода"></a>

Используйте [суффикс `?raw`](https://vite.dev/guide/assets#importing-asset-as-string) в MDX-файлах и компонентах Astro, чтобы импортировать любой файл кода в виде строки.
Затем можно передать эту импортированную строку компоненту `<Code>`, чтобы включить её на свою страницу.
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*Превью*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## Параметры `<Code>` <a id="параметры-code"></a>

**Реализация:** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
Компонент `<Code>` принимает все параметры, описанные в документации [Компонент кода](https://expressive-code.com/key-features/code-component/#available-props) Expressive Code.