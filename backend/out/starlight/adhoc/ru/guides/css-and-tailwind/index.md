---
title: CSS и стилизация | Starlight
source_url: https://starlight.astro.build/ru/guides/css-and-tailwind
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:44.178687Z'
content_hash: c3186383b6a533a40d359be05bb4de0f29e814b9eba3854eaf4e4c4455fe68a0
breadcrumbs: []
parent: null
order: 484
license: null
---

# CSS и стилизация <a id="_top"></a>

Вы можете стилизовать ваш сайт Starlight с помощью CSS-файлов или использовать плагин Starlight Tailwind.
Для быстрого изменения стандартного стиля вашего сайта ознакомьтесь с [темами от сообщества](/ru/resources/themes/).
## Ваши CSS стили <a id="ваши-css-стили"></a>

Настройте стили, применяемые к вашему сайту Starlight, предоставив дополнительные CSS-файлы для изменения или расширения стандартных стилей Starlight.
1. Добавьте CSS-файл в ваш каталог `src/`.
Например, вы можете установить большую ширину колонки по умолчанию и бóльший размер текста для заголовков страниц:

*src/styles/custom.css*

```css
:root {  --sl-content-width: 50rem;  --sl-text-5xl: 3.5rem;}
```
2. Добавьте путь к вашему CSS-файлу в массив `customCss` Starlight в `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Документация с изменёнными CSS-стилями',      customCss: [        // Относительный путь к вашему CSS файлу        './src/styles/custom.css',      ],    }),  ],});
```

Вы можете увидеть все кастомные свойства CSS, используемые Starlight, которые вы можете установить для настройки вашего сайта, в [файле `props.css` на GitHub](https://github.com/withastro/starlight/blob/main/packages/starlight/src/style/props.css).
### Каскадные слои <a id="каскадные-слои"></a>

Starlight использует [каскадные слои](https://developer.mozilla.org/en-US/docs/Learn/CSS/Building_blocks/Cascade_layers) внутри для управления порядком своих стилей.
Это обеспечивает предсказуемый порядок CSS и упрощает переопределение стилей.
Любые пользовательские CSS-стили без слоёв переопределят стандартные стили Starlight.
Если вы используете каскадные слои, вы можете применить [`@layer`](https://developer.mozilla.org/ru/docs/Web/CSS/@layer) в вашем пользовательском CSS для определения порядка приоритета различных слоёв относительно стилей из слоя `starlight`:
*src/styles/custom.css*

```css
@layer my-reset, starlight, my-overrides;
```

Пример выше определяет пользовательский слой `my-reset`, применяемый перед всеми слоями Starlight, и другой слой `my-overrides`, применяемый после всех слоёв Starlight.
Любые стили в слое `my-overrides` будут иметь приоритет над стилями Starlight, но Starlight всё ещё сможет изменять стили, установленные в слое `my-reset`.
## Tailwind CSS <a id="tailwind-css"></a>

Поддержка Tailwind CSS v4 в проектах Astro обеспечивается [плагином Tailwind Vite](https://tailwindcss.com/docs/installation/using-vite).
Starlight предоставляет дополнительный CSS для настройки Tailwind, обеспечивающий совместимость со стилями Starlight.
CSS Tailwind от Starlight применяет следующую конфигурацию:
- Настраивает `dark:` варианты Tailwind для работы с тёмным режимом Starlight.
- Использует [цвета и шрифты темы Tailwind](#%D1%81%D1%82%D0%B8%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F-starlight-%D1%81-%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC-tailwind) в пользовательском интерфейсе Starlight.
- Восстанавливает основные части стилей сброса Preflight от Tailwind.

### Создание нового проекта с Tailwind <a id="создание-нового-проекта-с-tailwind"></a>

Создайте новый проект Starlight с предварительно настроенным Tailwind CSS, используя `create astro`:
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

### Добавление Tailwind в существующий проект <a id="добавление-tailwind-в-существующий-проект"></a>

Если у вас уже есть сайт на Starlight и вы хотите добавить Tailwind CSS, следуйте этим шагам.
1. Настройте Tailwind в вашем проекте, выполнив следующую команду и следуя инструкциям в терминале:
[npm](#tab-panel-1-0)[pnpm](#tab-panel-1-1)[Yarn](#tab-panel-1-2)`npx astro add tailwind``pnpm astro add tailwind``yarn astro add tailwind`
2. Установите пакет совместимости Tailwind для Starlight:
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @astrojs/starlight-tailwind``pnpm add @astrojs/starlight-tailwind``yarn add @astrojs/starlight-tailwind`
3. Замените содержимое файла `src/styles/global.css`, созданного Astro, для обеспечения совместимости со Starlight:

Эта конфигурация темы Tailwind определяет порядок [каскадных слоев](#%D0%BA%D0%B0%D1%81%D0%BA%D0%B0%D0%B4%D0%BD%D1%8B%D0%B5-%D1%81%D0%BB%D0%BE%D0%B8) Starlight, импортирует дополнительные стили Tailwind от Starlight, а также стили темы и утилиты Tailwind.
Если вашему проекту требуется дополнительная конфигурация Tailwind, ознакомьтесь с разделом [Использование нескольких конфигураций Tailwind](#%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5-%D0%BD%D0%B5%D1%81%D0%BA%D0%BE%D0%BB%D1%8C%D0%BA%D0%B8%D1%85-%D0%BA%D0%BE%D0%BD%D1%84%D0%B8%D0%B3%D1%83%D1%80%D0%B0%D1%86%D0%B8%D0%B9-tailwind).

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
```
4. Обновите конфигурацию Starlight, добавив файл Tailwind CSS как первый элемент массива `customCss`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import tailwindcss from '@tailwindcss/vite';
export default defineConfig({  integrations: [    starlight({      title: 'Docs with Tailwind',      customCss: [        // Путь к базовым стилям Tailwind:        './src/styles/global.css',      ],    }),  ],  vite: { plugins: [tailwindcss()] },});
```

### Стилизация Starlight с использованием Tailwind <a id="стилизация-starlight-с-использованием-tailwind"></a>

При [создании нового проекта Starlight с Tailwind](#%D1%81%D0%BE%D0%B7%D0%B4%D0%B0%D0%BD%D0%B8%D0%B5-%D0%BD%D0%BE%D0%B2%D0%BE%D0%B3%D0%BE-%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D0%B0-%D1%81-tailwind) или при [добавлении Tailwind в существующий проект Starlight](#%D0%B4%D0%BE%D0%B1%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5-tailwind-%D0%B2-%D1%81%D1%83%D1%89%D0%B5%D1%81%D1%82%D0%B2%D1%83%D1%8E%D1%89%D0%B8%D0%B9-%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82), Starlight будет использовать значения из вашей [конфигурации темы Tailwind](https://tailwindcss.com/docs/theme), расположенной в файле `src/styles/global.css`, для стилизации своего пользовательского интерфейса.
Если установлены, следующие пользовательские свойства CSS переопределят стили Starlight по умолчанию:
- `--color-accent-*` — используется для ссылок и выделения текущего элемента;
- `--color-gray-*` — используется для цветов фона и границ;
- `--font-sans` — используется для текста в интерфейсе и контента;
- `--font-mono` — используется для примеров кода.

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
@theme {  /* Предпочитаемый шрифт для текста. По умолчанию Starlight использует системный стек шрифтов. */  --font-sans: 'Atkinson Hyperlegible';  /* Предпочитаемый шрифт для кода. По умолчанию Starlight использует системные моноширинные шрифты. */  --font-mono: 'IBM Plex Mono';  /* Предпочитаемый акцентный цвет. Indigo наиболее близок к цветам по умолчанию в Starlight. */  --color-accent-50: var(--color-indigo-50);  --color-accent-100: var(--color-indigo-100);  --color-accent-200: var(--color-indigo-200);  --color-accent-300: var(--color-indigo-300);  --color-accent-400: var(--color-indigo-400);  --color-accent-500: var(--color-indigo-500);  --color-accent-600: var(--color-indigo-600);  --color-accent-700: var(--color-indigo-700);  --color-accent-800: var(--color-indigo-800);  --color-accent-900: var(--color-indigo-900);  --color-accent-950: var(--color-indigo-950);  /* Предпочитаемая серая палитра. Zinc наиболее близок к значениям по умолчанию в Starlight. */  --color-gray-50: var(--color-zinc-50);  --color-gray-100: var(--color-zinc-100);  --color-gray-200: var(--color-zinc-200);  --color-gray-300: var(--color-zinc-300);  --color-gray-400: var(--color-zinc-400);  --color-gray-500: var(--color-zinc-500);  --color-gray-600: var(--color-zinc-600);  --color-gray-700: var(--color-zinc-700);  --color-gray-800: var(--color-zinc-800);  --color-gray-900: var(--color-zinc-900);  --color-gray-950: var(--color-zinc-950);}
```

### Использование нескольких конфигураций Tailwind <a id="использование-нескольких-конфигураций-tailwind"></a>

Несколько конфигураций Tailwind могут быть использованы для применения различных стилей к разным частям вашего сайта, например, при [использовании Starlight с подкаталогами](/ru/manual-setup/#%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5-starlight-%D1%81-%D0%BF%D0%BE%D0%B4%D0%BA%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3%D0%B0%D0%BC%D0%B8) или при добавлении [пользовательских страниц](/ru/guides/pages/#%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D1%81%D0%BA%D0%B8%D0%B5-%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D1%8B) на ваш сайт.
Например, вы можете захотеть использовать стили сброса Preflight от Tailwind на пользовательских страницах, сохраняя при этом слой совместимости Starlight для страниц Starlight.
Следующая конфигурация Tailwind CSS настраивает Tailwind без каких-либо плагинов или дополнительной конфигурации и может использоваться как отправная точка для страниц, не относящихся к Starlight:
*src/styles/custom-pages-tailwind.css*

```css
/* Загрузка Tailwind без дополнительных стилей от Starlight. */@import 'tailwindcss';
```

1. Для страниц Starlight примените предпочитаемую конфигурацию Tailwind CSS, следуя инструкциям из раздела [Добавление Tailwind в существующий проект](#%D0%B4%D0%BE%D0%B1%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5-tailwind-%D0%B2-%D1%81%D1%83%D1%89%D0%B5%D1%81%D1%82%D0%B2%D1%83%D1%8E%D1%89%D0%B8%D0%B9-%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82).
2. Для других страниц примените предпочитаемую конфигурацию Tailwind CSS, импортируя её на этих страницах. Это часто делается в компоненте макета, чтобы стили Tailwind могли использоваться на всех страницах, использующих этот макет.

*src/layouts/CustomPageLayout.astro*

```text
---import '../styles/custom-pages-tailwind.css';---
```

Чтобы узнать больше о конфигурациях тем Tailwind, ознакомьтесь с [документацией Tailwind CSS](https://tailwindcss.com/docs/theme).
## Темизация <a id="темизация"></a>

Цветовая тема Starlight может быть настроена путем переопределения её стандартных кастомных свойств.
Эти переменные используются по всему интерфейсу, причём различные оттенки серого используются для текста и цветов фона, а акцентный цвет используется для ссылок и выделения текущих элементов в навигации.
### Редактор цветовой темы <a id="редактор-цветовой-темы"></a>

Используйте ползунки ниже, чтобы изменить палитры акцентного и серого цветов Starlight.
Тёмные и светлые области предпросмотра будут показывать результирующие цвета, и вся страница также обновится, чтобы показать ваши изменения.
Используйте параметр «Уровень контрастности», чтобы указать, какому из [стандартов цветовой контрастности](https://developer.mozilla.org/ru/docs/Web/Accessibility/Understanding_WCAG/Perceivable/Color_contrast) должен соответствовать веб-контент.
Когда вы будете довольны внесёнными изменениями, скопируйте приведённый ниже код CSS или Tailwind и используйте его в своем проекте.
Заготовки
<!-- tab: CSS -->
<!-- tab: Tailwind -->