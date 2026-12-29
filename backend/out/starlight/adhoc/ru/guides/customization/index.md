---
title: Кастомизация Starlight | Starlight
source_url: https://starlight.astro.build/ru/guides/customization
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:29.304070Z'
content_hash: 389703ff0b4262e0b9a3b217bc358815ef508ec7f0ee4e2cdaa1ba9b5ac3d846
breadcrumbs: []
parent: null
order: 485
license: null
---

# Кастомизация Starlight <a id="_top"></a>

Starlight предоставляет осмысленные стили и функции по умолчанию, так что вы можете быстро начать работу без необходимости конфигурации.
Когда вы захотите начать настройку внешнего вида вашего сайта на Starlight, это руководство поможет вам в этом.
## Добавление своего логотипа <a id="добавление-своего-логотипа"></a>

Добавление логотипа в заголовок сайта - это быстрый способ добавить индивидуальность на ваш сайт Starlight.
1. Добавьте изображение вашего логотипа в директорию `src/assets/`:
src/
assets/
**my-logo.svg**content/…astro.config.mjs
2. Укажите путь к вашему логотипу у параметра [`logo.src`](/ru/reference/configuration/#logo) в `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Документация с моим логотипом',      logo: {        src: './src/assets/my-logo.svg',      },    }),  ],});
```

По умолчанию логотип будет отображаться рядом с `title` вашего сайта.
Если ваше изображение логотипа уже включает в себя название сайта, вы можете визуально скрыть текст заголовка, через параметр `replacesTitle`.
Текст `title` всё равно будет доступен для экранных читалок, чтобы заголовок оставался доступным.
```js
starlight({  title: 'Документация с моим логотипом',  logo: {    src: './src/assets/my-logo.svg',    replacesTitle: true,  },}),
```

### Варианты логотипа для светлой и тёмной темы <a id="варианты-логотипа-для-светлой-и-тёмной-темы"></a>

Вы можете отображать разные версии вашего логотипа в светлом и тёмном режимах.
1. Добавьте изображения для каждого варианта в директорию `src/assets/`:
src/
assets/
**light-logo.svg****dark-logo.svg**content/…astro.config.mjs
2. Укажите путь к вариантам вашего логотипа в параметрах `light` и `dark` вместо `src` в `astro.config.mjs`:

```js
starlight({  title: 'Документация с моим логотипом',  logo: {    light: './src/assets/light-logo.svg',    dark: './src/assets/dark-logo.svg',  },}),
```

## Включение карты сайта <a id="включение-карты-сайта"></a>

У Starlight есть встроенная поддержка создания карты сайта. Чтобы включить генерацию карты сайта, укажите ваш URL в качестве `site` в `astro.config.mjs`:
*astro.config.mjs*

```js
export default defineConfig({  site: 'https://stargazers.club',  integrations: [starlight({ title: 'Документация с картой сайта' })],});
```

Узнайте, как [добавить ссылку на карту сайта в `robots.txt`](https://docs.astro.build/ru/guides/integrations-guide/sitemap/#sitemap-link-in-robotstxt) в документации Astro.
## Макеты страниц <a id="макеты-страниц"></a>

По умолчанию страницы Starlight используют макет с боковой панелью и оглавлением, которое показывает заголовки текущей страницы.
Вы можете применить более широкий макет страницы без боковых панелей, установив [`template: splash`](/ru/reference/frontmatter/#template) в метаданных страницы.
Это хорошо подходит для лендингов, вы можете увидеть живой пример на [главной странице этого сайта](/ru/).
*src/content/docs/index.md*

```md
---title: Моя главная страницаtemplate: splash---
```

## Оглавление <a id="оглавление"></a>

Starlight отображает оглавление на каждой странице, чтобы читателям было проще перейти к интересующему их заголовку.
Вы можете настроить или даже отключить оглавление полностью в интеграции Starlight или отдельно для каждой страницы в метаданных.
По умолчанию заголовки `<h2>` и `<h3>` включены в оглавление. Укажите уровни заголовков, которые нужно включить на всем сайте, с помощью параметров `minHeadingLevel` и `maxHeadingLevel`, в [`tableOfContents`](/ru/reference/configuration/#tableofcontents). Переопределите эти значения для отдельных страниц, добавив свойства в [метаданные `tableOfContents`](/ru/reference/frontmatter/#tableofcontents):
<!-- tab: Метаданные -->

```md
---title: Страница только с заголовками H2 в оглавленииtableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```
<!-- tab: Глобальный конфиг -->

```js
defineConfig({  integrations: [    starlight({      title: 'Документация с изменённой конфигурацией оглавления',      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },    }),  ],});
```

Чтобы полностью отключить оглавление, установите параметр `tableOfContents` в значение `false`:
<!-- tab: Метаданные -->

```md
---title: Страница без оглавленияtableOfContents: false---
```
<!-- tab: Глобальный конфиг -->

```js
defineConfig({  integrations: [    starlight({      title: 'Документация с глобально отключенным оглавлением',      tableOfContents: false,    }),  ],});
```

## Ссылки на социальные сети <a id="ссылки-на-социальные-сети"></a>

Starlight имеет встроенную поддержку для добавления ссылок на ваши аккаунты в социальных сетях в заголовок сайта через параметр [`social`](/ru/reference/configuration/#social) в интеграции Starlight.
Каждый элемент массива `social` должен быть объектом с тремя свойствами:
- `icon`: одна из [встроенных иконок](/ru/reference/icons/) Starlight, например `"github"`.
- `label`: доступная подпись для ссылки, например `"GitHub"`.
- `href`: URL-адрес ссылки, например `"https://github.com/withastro/starlight"`.

Следующий пример добавляет ссылки на чат Astro в Discord и репозиторий Starlight на GitHub:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Документация с социальными ссылками',      social: [        { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },        {          icon: 'github',          label: 'GitHub',          href: 'https://github.com/withastro/starlight',        },      ],    }),  ],});
```

## Ссылки редактирования <a id="ссылки-редактирования"></a>

Starlight может отображать ссылку «Редактировать страницу» в нижней части каждой страницы.
Это упрощает для читателя поиск файла, который можно редактировать, чтобы улучшить документацию.
Особенно это может помочь open-source проектам, упрощая процесс внесения вклада от сообщества.
Чтобы включить ссылки редактирования, установите URL в параметре , для редактирования репозитория.
Значение `editLink.baseUrl` будет добавлено в начало пути текущей страницы, чтобы сформировать полную ссылку для редактирования.
Примеры:
- GitHub: `https://github.com/USER_NAME/REPO_NAME/edit/BRANCH_NAME/`
- GitLab: `https://gitlab.com/USER_NAME/REPO_NAME/-/edit/BRANCH_NAME/`

Если ваш проект Starlight не находится в корне вашего репозитория, включите путь к проекту в конце базового URL.
В этом примере показана настройка ссылки для редактирования документации Starlight, которая находится в подкаталоге `docs/` в ветке `main` репозитория `withastro/starlight` на GitHub:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Документация со ссылками для редактирования',      editLink: {        baseUrl: 'https://github.com/withastro/starlight/edit/main/docs/',      },    }),  ],});
```

## Настройка страницы 404 <a id="настройка-страницы-404"></a>

Сайты на Starlight по умолчанию отображают простую страницу 404.
Вы можете настроить это, добавив файл `404.md` (или `404.mdx`) в директорию `src/content/docs/`:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **404.md**
      - index.md
- astro.config.mjs

Вы можете использовать другие макеты и настройки страниц Starlight в вашей странице 404.
Например, страница 404 по умолчанию использует макет [`splash`](#%D0%BC%D0%B0%D0%BA%D0%B5%D1%82%D1%8B-%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86) и компонент [`hero`](/ru/reference/frontmatter/#hero) в метаданных.
```md
---title: '404'template: splasheditUrl: falsehero:  title: '404'  tagline: Страница не найдена. Проверьте URL или попробуйте использовать поиск.---
```

### Отключение стандартной страницы 404 <a id="отключение-стандартной-страницы-404"></a>

Если вашему проекту требуется полностью настроенный макет 404, вы можете создать маршрут `src/pages/404.astro` и установить параметр конфигурации [`disable404Route`](/ru/reference/configuration/#disable404route), чтобы отключить маршрут Starlight по умолчанию:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Документация с пользовательской страницей 404',      disable404Route: true,    }),  ],});
```

## Пользовательские шрифты <a id="пользовательские-шрифты"></a>

По умолчанию Starlight использует шрифты семейства Sans-Serif, доступные на устройстве пользователя, для всего текста.
Это обеспечивает быструю загрузку документации с использованием шрифта, знакомого каждому пользователю, и не требует скачивания больших файлов шрифтов.
Если вам необходимо добавить пользовательский шрифт на ваш сайт Starlight, вы можете настроить шрифты в CSS-файлах или с помощью любой другой [техники оформления Astro](https://docs.astro.build/ru/guides/styling/).
### Настройка шрифтов <a id="настройка-шрифтов"></a>

Если у вас уже есть файлы шрифтов, следуйте [руководству по локальной настройке](#%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0-%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D1%85-%D1%88%D1%80%D0%B8%D1%84%D1%82%D0%BE%D0%B2).
Чтобы использовать Google Fonts, следуйте [руководству по настройке Fontsource](#%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0-%D1%88%D1%80%D0%B8%D1%84%D1%82%D0%B0-%D0%B8%D0%B7-fontsource).
#### Настройка локальных шрифтов <a id="настройка-локальных-шрифтов"></a>

1. Добавьте ваши шрифты в директорию `src/fonts/` и создайте пустой файл `font-face.css`:
src/
content/…fonts/
**CustomFont.woff2****font-face.css**astro.config.mjs
2. Добавьте объявление [`@font-face`](https://developer.mozilla.org/ru/docs/Web/CSS/@font-face) для каждого из ваших шрифтов в файл `src/fonts/font-face.css`.
Используйте относительный путь к шрифту в функции `url()`.

*src/fonts/font-face.css*

```css
@font-face {  font-family: 'Custom Font';  /* Используйте относительный путь к шрифту в функции `url()`. */  src: url('./CustomFont.woff2') format('woff2');  font-weight: normal;  font-style: normal;  font-display: swap;}
```
3. Добавьте путь к вашему файлу `font-face.css` в массив `customCss` в `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Документация с пользовательским шрифтом',      customCss: [        // Относительный путь к вашему CSS-файлу с @font-face.        './src/fonts/font-face.css',      ],    }),  ],});
```

#### Настройка шрифта из Fontsource <a id="настройка-шрифта-из-fontsource"></a>

Проект [Fontsource](https://fontsource.org/) упрощает использование шрифтов Google Fonts и других open-source шрифтов.
Проект предоставляет npm-пакеты, для использования шрифтов, которые вас интересуют, и включает готовые CSS-файлы, которые можно добавить в ваш проект.
1. Найдите шрифт, который вы хотите использовать, в [каталоге Fontsource](https://fontsource.org/).
В данном примере будет использоваться шрифт [IBM Plex Serif](https://fontsource.org/fonts/ibm-plex-serif).
2. Установите пакет для выбранного вами шрифта.
Вы можете найти имя пакета, нажав «Install» на странице шрифта Fontsource.
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @fontsource/ibm-plex-serif``pnpm add @fontsource/ibm-plex-serif``yarn add @fontsource/ibm-plex-serif`
3. Добавьте CSS-файлы Fontsource в массив `customCss` в `astro.config.mjs`:

Fontsource предоставляет несколько CSS-файлов для каждого шрифта. См. [документацию Fontsource](https://fontsource.org/docs/getting-started/install#4-weights-and-styles) по включению различных начертаний и стилей, чтобы понять, какие использовать.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Документация с пользовательским шрифтом',      customCss: [        // Файлы Fontsource для regular и semi-bold шрифтов.        '@fontsource/ibm-plex-serif/400.css',        '@fontsource/ibm-plex-serif/600.css',      ],    }),  ],});
```

### Использование шрифтов <a id="использование-шрифтов"></a>

Чтобы применить шрифт, который вы настроили для вашего сайта, используйте имя вашего выбранного шрифта в [CSS-файле](/ru/guides/css-and-tailwind/#%D0%B2%D0%B0%D1%88%D0%B8-css-%D1%81%D1%82%D0%B8%D0%BB%D0%B8).
Например, чтобы заменить шрифт по умолчанию везде, установите пользовательское свойство `--sl-font`:
*src/styles/custom.css*

```css
:root {  --sl-font: 'IBM Plex Serif', serif;}
```

Вы также можете написать более точные стили CSS, если хотите применить ваш шрифт более выборочно.
Например, чтобы установить шрифт только для основного контента, но не для боковых панелей:
*src/styles/custom.css*

```css
main {  font-family: 'IBM Plex Serif', serif;}
```

Следуйте [инструкциям по настройке пользовательских стилей CSS](/ru/guides/css-and-tailwind/#%D0%B2%D0%B0%D1%88%D0%B8-css-%D1%81%D1%82%D0%B8%D0%BB%D0%B8), чтобы добавить свои стили на ваш сайт.