---
title: Конфигурация | Starlight
source_url: https://starlight.astro.build/ru/reference/configuration
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:09.303906Z'
content_hash: e36b0a124d1fb8b98bd09e4bde0b03b9db275e8c2130227a51ba56db90adbe13
breadcrumbs: []
parent: null
order: 494
license: null
---

# Конфигурация <a id="_top"></a>

## Настройка интеграции `starlight` <a id="настройка-интеграции-starlight"></a>

Starlight — это интеграция, построенная на основе веб-фреймворка [Astro](https://astro.build). Вы можете настроить свой проект в файле конфигурации `astro.config.mjs`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Мой восхитительный сайт документации',    }),  ],});
```

Вы можете передать следующие параметры интеграции `starlight`.
### `title` (обязателен) <a id="title-обязателен"></a>

**тип:** `string | Record<string, string>`
Задайте название для вашего сайта. Будет использоваться в метаданных и в заголовке вкладки браузера.
Значение может быть строкой, а для многоязычных сайтов — объектом со значениями для каждой локали.
При использовании объектной формы ключи должны быть тегами BCP-47 (например, `en`, `ru` или `zh-CN`):
```ts
starlight({  title: {    en: 'My delightful docs site',    ru: 'Моя восхитительная документация',  },});
```

### `description` <a id="description"></a>

**тип:** `string`
Задайте описание для вашего сайта. Используется в метаданных, передаваемых поисковым системам, в теге `<meta name="description">`, если `description` не задан в метаданных страницы.
### `logo` <a id="logo"></a>

**тип:** [`LogoConfig`](#logoconfig)
Установите изображение логотипа, которое будет отображаться в навигационной панели вместе с заголовком сайта или вместо него. Вы можете задать одно свойство `src` или установить отдельные источники изображения для стилей `light` и `dark`.
```js
starlight({  logo: {    src: './src/assets/my-logo.svg',  },});
```

#### `LogoConfig` <a id="logoconfig"></a>

```ts
type LogoConfig = { alt?: string; replacesTitle?: boolean } & (  | { src: string }  | { light: string; dark: string });
```

### `tableOfContents` <a id="tableofcontents"></a>

**тип:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number }`  

**по умолчанию:** `{ minHeadingLevel: 2, maxHeadingLevel: 3 }`
Настройте оглавление, отображаемое справа на каждой странице. По умолчанию в оглавление будут включены заголовки `<h2>` и `<h3>`.
### `editLink` <a id="editlink"></a>

**тип:** `{ baseUrl: string }`
Включите ссылки “Редактировать эту страницу”, задав базовый URL, который они должны использовать. Конечной ссылкой будет `editLink.baseUrl` + путь к текущей странице. Например, чтобы разрешить редактирование страниц в репозитории `withastro/starlight` на GitHub:
```js
starlight({  editLink: {    baseUrl: 'https://github.com/withastro/starlight/edit/main/',  },});
```

При такой конфигурации страница `/introduction` будет иметь ссылку редактирования, указывающую на `https://github.com/withastro/starlight/edit/main/src/content/docs/introduction.md`.
### `sidebar` <a id="sidebar"></a>

**тип:** [`SidebarItem[]`](#sidebaritem)
Настройте элементы навигации боковой панели вашего сайта.
Боковая панель — это массив ссылок, групп ссылок и автогенерируемых записей.
Элементы боковой панели определяются с помощью одного из следующих свойств:
- `link` — одиночная ссылка на конкретный URL, например `'/home'` или `'https://example.com'`. У ссылки также обязательно должен быть `label`.
- `slug` — ссылка на внутреннюю страницу, например `'guides/getting-started'`. По умолчанию в качестве метки используется заголовок связанной страницы.
- `items` — массив, содержащий дополнительные ссылки боковой панели, подгруппы и автогенерируемые записи. У группы также обязательно должен быть `label`.
- `autogenerate` — объект, указывающий на конкретную директорию для автоматической генерации ссылок и подгрупп. Автогенерируемые записи можно размещать в массиве `items` группы.

Внутренние ссылки также могут быть указаны в виде строки, а не объекта со свойством `slug`.
```js
starlight({  sidebar: [    // Одиночный элемент ссылки, помеченный как «Главная».    { label: 'Главная', link: '/' },    // Группа с надписью «Первые шаги» содержит четыре ссылки.    {      label: 'Первые шаги',      items: [        // Использование `slug` для внутренних ссылок.        { slug: 'intro' },        { slug: 'installation' },        // Или использование сокращения для обозначения внутренних ссылок.        'tutorial',        'next-steps',      ],    },    // Группа, связывающая все страницы директории reference.    {      label: 'Справочник',      items: [{ autogenerate: { directory: 'reference' } }],    },  ],});
```

#### Сортировка <a id="сортировка"></a>

Автогенерируемые группы боковых панелей сортируются по имени файла в алфавитном порядке.
Например, страница, созданная на основе `astro.md`, будет отображаться выше страницы для `starlight.md`.
#### Сворачиваемые группы <a id="сворачиваемые-группы"></a>

Группы ссылок раскрываются по умолчанию. Вы можете изменить это поведение, установив для свойства `collapsed` группы значение `true`.
Автогенерируемые подгруппы также раскрываются по умолчанию. Установите свойство `autogenerate.collapsed`, чтобы сворачивать их.
```js
sidebar: [  // Группа свёрнутых ссылок.  {    label: 'Свёрнутые ссылки',    collapsed: true,    items: ['intro', 'next-steps'],  },  // Развёрнутая группа, содержащая свёрнутые автогенерируемые подгруппы.  {    label: 'Справочник',    items: [      {        autogenerate: {          directory: 'reference',          collapsed: true,        },      },    ],  },],
```

#### Перевод меток <a id="перевод-меток"></a>

Если ваш сайт многоязычный, считается, что `label` каждого элемента соответствует локали по умолчанию. Вы можете установить свойство `translations`, чтобы предоставить метки для других поддерживаемых вами языков:
```js
sidebar: [  // Пример боковой панели с метками, переведёнными на бразильский португальский язык.  {    label: 'Первые шаги',    translations: { 'pt-BR': 'Comece Aqui' },    items: [      {        label: 'Введение',        translations: { 'pt-BR': 'Introdução' },        link: '/getting-started',      },      {        label: 'Структура проекта',        translations: { 'pt-BR': 'Estrutura de Projetos' },        link: '/structure',      },    ],  },],
```

#### `SidebarItem` <a id="sidebaritem"></a>

```ts
type SidebarItem =  | string  | ({      translations?: Record<string, string>;      badge?: string | BadgeConfig;    } & (      | {          // Обычная ссылка          link: string;          label: string;          attrs?: Record<string, string | number | boolean | undefined>;        }      | {          // Внутренняя ссылка          slug: string;          label?: string;          attrs?: Record<string, string | number | boolean | undefined>;        }      | {          // Группа ссылок          label: string;          items: SidebarItem[];          collapsed?: boolean;        }    ))  | {      // Автогенерируемые ссылки и подгруппы      autogenerate: {        directory: string;        collapsed?: boolean;        attrs?: Record<string, string | number | boolean | undefined>;      };    };
```

#### `BadgeConfig` <a id="badgeconfig"></a>

```ts
interface BadgeConfig {  text: string;  variant?: 'note' | 'tip' | 'caution' | 'danger' | 'success' | 'default';  class?: string;}
```

### `locales` <a id="locales"></a>

**тип:** `{ [dir: string]: LocaleConfig }`
[Настройте интернационализацию (i18n)](/ru/guides/i18n/) для вашего сайта, установив, какие `locales` поддерживаются.
В каждой записи в качестве ключа должен использоваться каталог, в котором хранятся файлы этого языка.
```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Мой сайт',      // Устанавливаем русский язык в качестве языка по умолчанию для этого сайта.      defaultLocale: 'ru',      locales: {        // Русская документация в `src/content/docs/ru/`        ru: {          label: 'Русский',        },        // Китайская документация в `src/content/docs/zh-cn/`        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },        // Арабская документация в `src/content/docs/ar/`        ar: {          label: 'العربية',          dir: 'rtl',        },      },    }),  ],});
```

#### `LocaleConfig` <a id="localeconfig"></a>

```ts
interface LocaleConfig {  label: string;  lang?: string;  dir?: 'ltr' | 'rtl';}
```

Для каждой локали можно задать следующие параметры:
##### `label` (required) <a id="label-required"></a>

**тип:** `string`
Метка для этого языка, которую нужно показывать пользователям, например, в переключателе языков. Чаще всего вы хотите, чтобы это было название языка в том виде, в котором пользователь этого языка ожидал бы его прочитать, например `"English"`, `"Русский` или `"简体中文"`.
##### `lang` <a id="lang"></a>

**тип:** `string`
Метка BCP-47 для этого языка, например, `"en"`, `"ru"`, или `"zh-CN"`. Если не задано, то по умолчанию будет использоваться имя каталога языка. Языковые теги с региональными подтегами (например, `"pt-BR"` или `"en-US"`) будут использовать встроенные переводы пользовательского интерфейса для своего базового языка, если не будут найдены переводы для конкретного региона.
##### `dir` <a id="dir"></a>

**тип:** `'ltr' | 'rtl'`
Направление письма на этом языке; `"ltr"` — слева направо (по умолчанию) или `"rtl"` — справа налево.
#### Корневая локаль <a id="корневая-локаль"></a>

Вы можете использовать язык по умолчанию без каталога `/lang/`, установив локаль `root`:
```js
starlight({  locales: {    root: {      label: 'English',      lang: 'en',    },    ru: {      label: 'Русский',    },  },});
```

Например, это позволит вам обслуживать `/getting-started/` как маршрут по умолчанию и использовать `/ru/getting-started/` как эквивалентную русскую страницу.
### `defaultLocale` <a id="defaultlocale"></a>

**тип:** `string`
Установите язык, который используется по умолчанию для этого сайта.
Значение должно соответствовать одному из ключей вашего объекта [`locales`](#locales).
(Если языком по умолчанию является ваша [корневая локаль](#%D0%BA%D0%BE%D1%80%D0%BD%D0%B5%D0%B2%D0%B0%D1%8F-%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C), это можно пропустить).
Локаль по умолчанию будет использоваться для предоставления резервного содержимого, если перевод отсутствует.
### `social` <a id="social"></a>

**тип:** `Array<{ label: string; icon: StarlightIcon; href: string }>`
Необязательные данные об аккаунтах в социальных сетях для этого сайта.
Каждая запись будет отображаться в виде иконки-ссылки в шапке сайта.
```js
starlight({  social: [    { icon: 'codeberg', label: 'Codeberg', href: 'https://codeberg.org/knut' },    { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },    { icon: 'github', label: 'GitHub', href: 'https://github.com/withastro' },    { icon: 'gitlab', label: 'GitLab', href: 'https://gitlab.com/delucis' },    { icon: 'mastodon', label: 'Mastodon', href: 'https://m.webtoo.ls/@astro' },  ],}),
```

### `customCss` <a id="customcss"></a>

**тип:** `string[]`
Предоставьте CSS-файлы для настройки внешнего вида вашего сайта Starlight.
Поддерживаются локальные CSS-файлы относительно корня вашего проекта, например: `'./src/custom.css'`, и CSS, которые вы установили как модуль npm, например: `'@fontsource/roboto'`.
```js
starlight({  customCss: ['./src/custom-styles.css', '@fontsource/roboto'],});
```

### `markdown` <a id="markdown"></a>

**тип:** `{ headingLinks?: boolean; processedDirs?: string[] }`  

**по умолчанию:** `{ headingLinks: true, processedDirs: [] }`
Настройте обработку Markdown в Starlight.
#### `headingLinks` <a id="headinglinks"></a>

**тип:** `boolean`  

**по умолчанию:** `true`
Определяет, будут ли заголовки отображаться с кликабельной якорной ссылкой.
```js
starlight({  markdown: {    // Отключаем кликабельные якорные ссылки заголовков в Starlight.    headingLinks: false,  },}),
```

#### `processedDirs` <a id="processeddirs"></a>

**тип:** `string[]`  

**по умолчанию:** `[]`
Определяет дополнительные директории, в которых файлы должны обрабатываться конвейером Markdown от Starlight.
По умолчанию Starlight обрабатывает только Markdown и MDX-файлы, загруженные через [`docsLoader()`](/ru/reference/configuration/#docsloader).
Поддерживаются локальные директории относительно корня проекта, например `'./src/data/comments/'`.
Обработка Starlight включает [кликабельные якорные ссылки в заголовках](#headinglinks), [синтаксис директивы `<aside>`](/ru/guides/authoring-content/#%D0%B2%D1%81%D1%82%D0%B0%D0%B2%D0%BA%D0%B8), и поддержку RTL для блоков кода.
Эта опция полезна, если вы выводите контент из собственной коллекции в [кастомной странице](/ru/guides/pages/#%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D1%81%D0%BA%D0%B8%D0%B5-%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D1%8B) с помощью компонента `<StarlightPage>` и хотите, чтобы к этому контенту применялась стандартная обработка Markdown от Starlight.
```js
starlight({  markdown: {    // Обработка Markdown-файлов из коллекции `reviews`, расположенной в    // директории src/data/reviews/    processedDirs: ['./src/data/reviews/'],  },}),
```

### `expressiveCode` <a id="expressivecode"></a>

**тип:** `StarlightExpressiveCodeOptions | boolean`  

**по умолчанию:** `true`
Starlight использует [Expressive Code](https://expressive-code.com) для визуализации блоков кода и добавляет поддержку выделения частей примеров кода, добавления имён файлов к блокам кода и многое другое.
Смотрите руководство [Блоки кода](/ru/guides/authoring-content/#%D0%B1%D0%BB%D0%BE%D0%BA%D0%B8-%D0%BA%D0%BE%D0%B4%D0%B0), чтобы узнать, как использовать синтаксис выразительного кода в Markdown и MDX-содержимом.
Вы также можете использовать любые стандартные [параметры конфигурации Expressive Code](https://expressive-code.com/reference/configuration/), как некоторые свойства, специфичные для Starlight, установив их в опции `expressiveCode` Starlight.
Например, установите опцию `styleOverrides` в Expressive Code, чтобы переопределить CSS по умолчанию. Это позволяет настраивать код, например, сделать блокам кода закругленные углы:
```js
starlight({  expressiveCode: {    styleOverrides: { borderRadius: '0.5rem' },  },});
```

Если вы хотите отключить Expressive Code, установите `expressiveCode: false` в конфигурации Starlight:
```js
starlight({  expressiveCode: false,});
```

В дополнение к стандартным параметрам Expressive Code вы также можете установить следующие свойства, специфичные для Starlight, в вашей конфигурации `expressiveCode` для дальнейшей настройки поведения темы для ваших блоков кода:
#### `themes` <a id="themes"></a>

**тип:** `Array<string | ThemeObject | ExpressiveCodeTheme>`  

**по умолчанию:** `['starlight-dark', 'starlight-light']`
Установите темы, используемые для оформления блоков кода.
См. [документацию по темам Expressive Code](https://expressive-code.com/guides/themes/) для получения подробной информации о поддерживаемых форматах тем.
По умолчанию Starlight использует тёмный и светлый варианты [темы Night Owl](https://github.com/sdras/night-owl-vscode-theme) Сары Драснер.
Если вы предоставите хотя бы одну тёмную и одну светлую тему, Starlight автоматически синхронизирует активную тему блока кода с текущей темой сайта.
Настройте это поведение с помощью параметра [`useStarlightDarkModeSwitch`](#usestarlightdarkmodeswitch).
#### `useStarlightDarkModeSwitch` <a id="usestarlightdarkmodeswitch"></a>

**тип:** `boolean`  

**по умолчанию:** `true`
Если установлено значение true, блоки кода автоматически переключаются между светлой и тёмной темами при изменении темы сайта.
Если установлено значение false, вам придется вручную добавить CSS для переключения между несколькими темами.
#### `useStarlightUiThemeColors` <a id="usestarlightuithemecolors"></a>

**тип:** `boolean`  

**по умолчанию:** `true` если `themes` не задано, иначе — `false`
Если `true`, то для цветов элементов пользовательского интерфейса кодового блока (фонов, кнопок, теней и т. д.) используются CSS-переменные Starlight, соответствующие [цветовой теме сайта](/ru/guides/css-and-tailwind/#%D1%82%D0%B5%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F).
Если `false`, то для этих элементов используются цвета, предоставляемые активной темой подсветки синтаксиса.
### `pagefind` <a id="pagefind"></a>

**тип:** `boolean | PagefindOptions`  

**по умолчанию:** `true`
Настройте стандартный поставщик поиска по сайту Starlight — [Pagefind](https://pagefind.app/).
Установите значение `false`, чтобы отключить индексацию вашего сайта с помощью Pagefind.
Это также скроет стандартный пользовательский интерфейс поиска, если он используется.
Pagefind не может быть включен, если для параметра [`prerender`](#prerender) установлено значение `false`.
Установите объект в качестве значения `pagefind` для настройки клиента поиска Pagefind:
- Смотрите [Настройка ранжирования результатов Pagefind (English)](https://pagefind.app/docs/ranking/) в документации Pagefind для получения дополнительных сведений об использовании опции `pagefind.ranking` для управления порядком сортировки результатов поиска.
- Смотрите [Поиск по нескольким сайтам (English)](https://pagefind.app/docs/multisite/) в документации Pagefind для получения дополнительных сведений об использовании опции `pagefind.mergeIndex` для управления поиском по нескольким сайтам.
- Смотрите [Исключение селекторов (English)](https://pagefind.app/docs/config-options/#exclude-selectors) и [Включение символов (English)](https://pagefind.app/docs/config-options/#include-characters) в документации Pagefind для получения дополнительных сведений об использовании опции `pagefind.index` для настройки индексации содержимого.
(Другие параметры индексации Pagefind недоступны в Starlight.)

#### `PagefindOptions` <a id="pagefindoptions"></a>

```ts
interface PagefindOptions {  ranking?: PagefindRankingOptions;  indexWeight?: number;  mergeIndex?: Array<{    bundlePath: string;    indexWeight?: number;    basePath?: string;    baseUrl?: string;    mergeFilter?: Record<string, string | string[]>;    language?: string;    ranking?: PagefindRankingOptions;  }>;  index?: {    excludeSelectors?: string[];    includeCharacters?: string;  };}
interface PagefindRankingOptions {  pageLength?: number;  termFrequency?: number;  termSaturation?: number;  termSimilarity?: number;  diacriticSimilarity?: number;  metaWeights?: Record<string, number>;}
```

### `prerender` <a id="prerender"></a>

**тип:** `boolean`  

**по умолчанию:** `true`
Определите, должны ли страницы Starlight предварительно отрисовываться в статический HTML или отрисовываться по требованию с помощью [SSR-адаптера](https://docs.astro.build/ru/guides/on-demand-rendering/).
Страницы Starlight предварительно отрисовываются по умолчанию.
Если вы используете адаптер SSR и хотите рендерить страницы Starlight по требованию, установите `prerender: false`.
### `head` <a id="head"></a>

**тип:** [`HeadConfig[]`](#headconfig)
Добавьте пользовательские теги в `<head>` вашего сайта Starlight.
Может пригодиться для добавления аналитики и других сторонних скриптов и ресурсов.
```js
starlight({  head: [    // Пример: добавляем тег скрипта аналитики Fathom.    {      tag: 'script',      attrs: {        src: 'https://cdn.usefathom.com/script.js',        'data-site': 'MY-FATHOM-ID',        defer: true,      },    },  ],});
```

Записи в `head` преобразуются непосредственно в HTML-элементы и не проходят через обработку [скриптов](https://docs.astro.build/ru/guides/client-side-scripts/#%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0-%D1%81%D0%BA%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B2) или [стилей](https://docs.astro.build/ru/guides/styling/#styling-in-astro) Astro.
Если вам нужно импортировать локальные ресурсы, такие как скрипты, стили или изображения, [переопределите компонент Head](/ru/guides/overriding-components/#%D0%BF%D0%B5%D1%80%D0%B5%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5-%D0%B2%D1%81%D1%82%D1%80%D0%BE%D0%B5%D0%BD%D0%BD%D0%BE%D0%B3%D0%BE-%D0%BA%D0%BE%D0%BC%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%82%D0%B0).
#### `HeadConfig` <a id="headconfig"></a>

```ts
interface HeadConfig {  tag: string;  attrs?: Record<string, string | boolean | undefined>;  content?: string;}
```

### `lastUpdated` <a id="lastupdated"></a>

**тип:** `boolean`  

**по умолчанию:** `false`
Укажите, показывать ли в нижнем колонтитуле дату последнего обновления страницы.
По умолчанию эта функция полагается на историю Git вашего репозитория и может быть неточной на некоторых платформах развёртывания, создающих [копии репозитория, включающие только самый последний коммит](https://git-scm.com/docs/git-clone#Documentation/git-clone.txt---depthltdepthgt). Страница может переопределить эту настройку или дату, основанную на Git, с помощью поля [`lastUpdated` frontmatter](/ru/reference/frontmatter/#lastupdated).
### `pagination` <a id="pagination"></a>

**тип:** `boolean`  

**по умолчанию:** `true`
Определите, должен ли нижний колонтитул включать ссылки на предыдущую и следующую страницы.
Страница может переопределить эту настройку или текст ссылки и/или URL с помощью полей [`prev`](/ru/reference/frontmatter/#prev) и [`next`](/ru/reference/frontmatter/#next) в метаданных страницы.
### `favicon` <a id="favicon"></a>

**тип:** `string`  

**по умолчанию:** `'/favicon.svg'`
Задайте путь к фавиконке по умолчанию для вашего сайта, который должен находиться в директории `public/` и быть валидным (`.ico`, `.gif`, `.jpg`, `.png` или `.svg`) файлом иконок.
```js
starlight({  favicon: '/images/favicon.svg',}),
```

Если вам нужно задать дополнительные варианты или резервные фавиконки, вы можете добавить теги с помощью опции [`head`](#head):
```js
starlight({  favicon: '/images/favicon.svg',  head: [    // Добавляем резервную фавиконку для Safari    {      tag: 'link',      attrs: {        rel: 'icon',        href: '/images/favicon.ico',        sizes: '32x32',      },    },  ],});
```

### `titleDelimiter` <a id="titledelimiter"></a>

**тип:** `string`  

**по умолчанию:** `'|'`
Устанавливает разделитель между заголовком страницы и заголовком сайта в теге `<title>`, который отображается на вкладках браузера.
По умолчанию каждая страница имеет `<title>` вида `Заголовок страницы | Заголовок сайта`.
Например, эта страница называется «Конфигурация», а этот сайт — «Starlight», поэтому `<title>` для этой страницы будет «Конфигурация | Starlight».
### `disable404Route` <a id="disable404route"></a>

**тип:** `boolean`  

**по умолчанию:** `false`
Отключает внедрение стандартной [страницы 404](https://docs.astro.build/ru/basics/astro-pages/#custom-404-error-page) Starlight. Чтобы использовать в своем проекте собственный маршрут `src/pages/404.astro`, установите для этого параметра значение `true`.
### `routeMiddleware` <a id="routemiddleware"></a>

**тип:** `string | string[]`
Укажите пути к мидлвару маршрута, который может изменять обработку данных в Starlight.  

Эти пути к файлам не должны конфликтовать с [мидлварами Astro](https://docs.astro.build/ru/guides/middleware/).
Подробнее о создании мидлваров маршрута см. в [руководстве по данным маршрута](/ru/guides/route-data/#%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0-%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85-%D0%BC%D0%B0%D1%80%D1%88%D1%80%D1%83%D1%82%D0%B0).
### `components` <a id="components"></a>

**тип:** `Record<string, string>`
Укажите пути к компонентам для переопределения реализаций Starlight по умолчанию.
```js
starlight({  components: {    SocialIcons: './src/components/MySocialIcons.astro',  },});
```

См. [Справочник по переопределениям](/ru/reference/overrides/) для получения подробной информации обо всех компонентах, которые можно переопределить.
### `plugins` <a id="plugins"></a>

**тип:** [`StarlightPlugin[]`](/ru/reference/plugins/#%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%B0%D1%8F-%D1%81%D0%BF%D1%80%D0%B0%D0%B2%D0%BA%D0%B0-%D0%BF%D0%BE-api)
Расширьте Starlight с помощью пользовательских плагинов.
Плагины вносят изменения в ваш проект, чтобы изменить или добавить функции Starlight.
Посетите [витрину плагинов](/ru/resources/plugins/#%D0%BF%D0%BB%D0%B0%D0%B3%D0%B8%D0%BD%D1%8B), чтобы увидеть список доступных плагинов.
```js
starlight({  plugins: [starlightPlugin()],});
```

См. [Справочник по плагинам](/ru/reference/plugins/) для получения подробной информации о создании собственных плагинов.
### `credits` <a id="credits"></a>

**тип:** `boolean`  

**по умолчанию:** `false`
Включите отображение ссылки «Сделано с помощью Starlight» в подвале вашего сайта.
```js
starlight({  credits: true,});
```

## Настройка коллекций контента <a id="настройка-коллекций-контента"></a>

Starlight использует [коллекции контента](https://docs.astro.build/ru/guides/content-collections/) Astro для загрузки вашего контента.
Загрузчики контента и схемы Starlight помогают настроить коллекции в соответствии с вашими потребностями.
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  // Необязательно: коллекция i18n используется для перевода  // пользовательского интерфейса на многоязычных сайтах  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),};
```

### Загрузчики <a id="загрузчики"></a>

Starlight экспортирует следующие [загрузчики Astro](https://docs.astro.build/ru/reference/content-loader-reference/) из модуля `@astrojs/starlight/loaders`, чтобы упростить настройку коллекций контента.
#### `docsLoader()` <a id="docsloader"></a>

Загрузчик `docsLoader()` загружает локальные файлы Markdown, MDX и Markdoc из директории `src/content/docs/`. Файлы, названия которых начинаются с подчёркивания (`_`), игнорируются.
##### Импорт <a id="импорт"></a>

```js
import { docsLoader } from '@astrojs/starlight/loaders';
```

##### Параметры <a id="параметры"></a>

###### `generateId()` <a id="generateid"></a>

**тип:** `({ entry: string; base: URL; data: Record<string, unknown> }) => string`
По умолчанию страницы, созданные с помощью `docsLoader()`, обрабатывают имена файлов с помощью «слагификатора» (sluggifier), который удаляет специальные символы и приводит имя к нижнему регистру.  

Если вы хотите переопределить это поведение, можно предоставить собственную функцию `generateId()`.
Например, это может быть полезно для сохранения специальных символов, которые в противном случае были бы удалены.  

По умолчанию файл `Example.File.md` будет доступен по пути `/examplefile`.  

Если нужно, чтобы он был доступен по пути `/Example.File`, можно определить кастомную функцию `generateId()`:
```js
docsLoader({  // Удаляет расширение `.md` или `.mdx`, но в остальном не изменяет названия файлов.  generateId: ({ entry }) => entry.split('.').slice(0, -1).join('.'),}),
```

Подробнее см. [`generateId()` в документации Astro](https://docs.astro.build/ru/reference/content-loader-reference/#generateid).
#### `i18nLoader()` <a id="i18nloader"></a>

Загрузчик `i18nLoader()` загружает локальные файлы JSON и YAML из директории `src/content/i18n/`.  

Файлы, названия которых начинаются с подчёркивания (`_`), игнорируются.
##### Импорт <a id="импорт-1"></a>

```js
import { i18nLoader } from '@astrojs/starlight/loaders';
```

##### Параметры <a id="параметры-1"></a>

На данный момент у `i18nLoader()` нет доступных параметров.
### Схемы <a id="схемы"></a>

Starlight предоставляет следующие [схемы для коллекций контента](https://docs.astro.build/ru/guides/content-collections/#%D0%BE%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5-%D1%81%D1%85%D0%B5%D0%BC%D1%8B-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%86%D0%B8%D0%B8) из модуля `@astrojs/starlight/schema`.  

Эти схемы обязательны для использования в коллекциях `docs` и `i18n`, от которых зависит Starlight.
#### `docsSchema()` <a id="docsschema"></a>

`schema()` обрабатывает метаданные для всего контента в коллекции `docs`.
##### Импорт <a id="импорт-2"></a>

```js
import { docsSchema } from '@astrojs/starlight/schema';
```

##### Параметры <a id="параметры-2"></a>

###### `extend` <a id="extend"></a>

**тип:** схема Zod или функция, возвращающая схему Zod  

**по умолчанию:** `z.object({})`
Расширяет схему метаданных Starlight дополнительными полями.  

Подробнее об использовании опции `extend` см. в разделе [Настройка схемы метаданных](/ru/reference/frontmatter/#%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0-%D1%81%D1%85%D0%B5%D0%BC%D1%8B-%D0%BC%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85).
#### `i18nSchema()` <a id="i18nschema"></a>

Схема `i18nSchema()` обрабатывает все файлы данных в коллекции `i18n`.
##### Импорт <a id="импорт-3"></a>

```js
import { i18nSchema } from '@astrojs/starlight/schema';
```

##### Параметры <a id="параметры-3"></a>

###### `extend` <a id="extend-1"></a>

**тип:** объект Zod  

**по умолчанию:** `z.object({})`
Расширяет схему интернационализации (i18n) Starlight дополнительными полями.  

Подробнее об использовании опции `extend` см. в разделе [Расширение схемы переводов](/ru/guides/i18n/#%D1%80%D0%B0%D1%81%D1%88%D0%B8%D1%80%D0%B5%D0%BD%D0%B8%D0%B5-%D1%81%D1%85%D0%B5%D0%BC%D1%8B-%D0%BF%D0%B5%D1%80%D0%B5%D0%B2%D0%BE%D0%B4%D0%BE%D0%B2).