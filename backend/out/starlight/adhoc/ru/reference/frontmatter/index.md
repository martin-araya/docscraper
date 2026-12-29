---
title: Метаданные | Starlight
source_url: https://starlight.astro.build/ru/reference/frontmatter
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:14.120117Z'
content_hash: 4b91c02e74b4ab7a1f2d1447b33ca63eaf802ca83e16456aca8e367877c2abf3
breadcrumbs: []
parent: null
order: 495
license: null
---

# Метаданные <a id="_top"></a>

Вы можете настроить отдельные страницы Markdown и MDX в Starlight, задав значения в их метаданных. Например, на обычной странице можно задать поля `title` и `description`:
*src/content/docs/example.md*

```md
---title: Об этом проектеdescription: Узнайте больше о проекте, над которым я работаю.---
Добро пожаловать на страницу «О сайте»!
```

## Поля метаданных <a id="поля-метаданных"></a>

### `title` (обязательно) <a id="title-обязательно"></a>

**тип:** `string`
Вы должны указать заголовок для каждой страницы. Это будет отображаться в верхней части страницы, на вкладках браузера и в метаданных страницы.
### `description` <a id="description"></a>

**тип:** `string`
Описание страницы используется в качестве метаданных страницы и будет воспринято поисковыми системами и в превью социальных сетей.
### `slug` <a id="slug"></a>

**type**: `string`
Переопределите slug страницы. Более подробную информацию вы найдете в разделе [Определение пользовательских идентификаторов](https://docs.astro.build/en/guides/content-collections/#defining-custom-ids) в документации Astro.
### `editUrl` <a id="editurl"></a>

**тип:** `string | boolean`
Переопределяет . Установите значение `false`, чтобы отключить ссылку «Редактировать страницу» для конкретной страницы или предоставить альтернативный URL, по которому можно редактировать содержимое этой страницы.
### `head` <a id="head"></a>

**тип:** [`HeadConfig[]`](/ru/reference/configuration/#headconfig)
Вы можете добавить дополнительные теги в `<head>` вашей страницы, используя поле `head` метаданных. Это означает, что вы можете добавлять пользовательские стили, метаданные и другие теги на одну страницу. Аналогично [глобальной опции `head`](/ru/reference/configuration/#head).
*src/content/docs/example.md*

```md
---title: О насhead:  # Используем свой тег <title>  - tag: title    content: Пользовательский заголовок---
```

### `tableOfContents` <a id="tableofcontents"></a>

**тип:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number; }`
Переопределяет [глобальную конфигурацию `tableOfContents`](/ru/reference/configuration/#tableofcontents).
Настройте уровни заголовков, которые будут включены, или установите значение `false`, чтобы скрыть оглавление на этой странице.
*src/content/docs/example.md*

```md
---title: Страница, содержащая только H2 в оглавленииtableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```

*src/content/docs/example.md*

```md
---title: Страница без оглавленияtableOfContents: false---
```

### `template` <a id="template"></a>

**тип:** `'doc' | 'splash'`  

**по умолчанию:** `'doc'`
Установите шаблон макета для этой страницы.
Страницы используют макет `'doc'` по умолчанию.
Установите значение `'splash'`, чтобы использовать более широкий макет без боковых панелей, предназначенный для целевых страниц.
### `hero` <a id="hero"></a>

**тип:** [`HeroConfig`](#heroconfig)
Добавьте компонент hero в верхнюю часть этой страницы. Хорошо сочетается с `template: splash`.
Например, в этом конфиге показаны некоторые общие опции, включая загрузку изображения из вашего репозитория.
*src/content/docs/example.md*

```md
---title: Моя домашняя страницаtemplate: splashhero:  title: 'Мой проект: Быстрая доставка в космосе'  tagline: Доставьте свои вещи на Луну и обратно в мгновение ока.  image:    alt: Сверкающий, ярко раскрашенный логотип    file: ~/assets/logo.png  actions:    - text: Расскажите мне больше      link: /getting-started/      icon: right-arrow    - text: Просмотр на GitHub      link: https://github.com/astronaut/my-project      icon: external      variant: minimal      attrs:        rel: me---
```

Вы можете отображать разные версии главного изображения в светлом и тёмном режимах.
*src/content/docs/example.md*

```md
---hero:  image:    alt: Сверкающий, ярко раскрашенный логотип    dark: ~/assets/logo-dark.png    light: ~/assets/logo-light.png---
```

#### `HeroConfig` <a id="heroconfig"></a>

```ts
interface HeroConfig {  title?: string;  tagline?: string;  image?:    | {        // Относительный путь к изображению в вашем репозитории.        file: string;        // Alt-текст, чтобы сделать изображение доступным для вспомогательных технологий        alt?: string;      }    | {        // Относительный путь к изображению в вашем репозитории, которое будет использоваться для тёмного режима.        dark: string;        // Относительный путь к изображению в вашем репозитории, которое будет использоваться для светлого режима.        light: string;        // Alt-текст, чтобы сделать изображение доступным для вспомогательных технологий        alt?: string;      }    | {        // Необработанный HTML для использования в слоте изображения.        // Это может быть пользовательский тег `<img>` или встроенный `<svg>`.        html: string;      };  actions?: Array<{    text: string;    link: string;    variant?: 'primary' | 'secondary' | 'minimal';    icon?: string;    attrs?: Record<string, string | number | boolean>;  }>;}
```

### `banner` <a id="banner"></a>

**тип:** `{ content: string }`
Отображает баннер объявления в верхней части этой страницы.
Значение `content` может включать HTML для ссылок или другого содержимого.
Например, на этой странице отображается баннер со ссылкой на `example.com`.
*src/content/docs/example.md*

```md
---title: Страница с баннеромbanner:  content: |    Мы только что запустили нечто крутое!    <a href="https://example.com">Проверьте</a>---
```

### `lastUpdated` <a id="lastupdated"></a>

**тип:** `Date | boolean`
Переопределяет [глобальную опцию `lastUpdated`](/ru/reference/configuration/#lastupdated). Если указана дата, она должна быть действительной [временной меткой YAML](https://yaml.org/type/timestamp.html) и будет переопределять дату, хранящуюся в истории Git для этой страницы.
*src/content/docs/example.md*

```md
---title: Страница с пользовательской датой последнего обновленияlastUpdated: 2022-08-09---
```

### `prev` <a id="prev"></a>

**тип:** `boolean | string | { link?: string; label?: string }`
Переопределяет [глобальную опцию `pagination`](/ru/reference/configuration/#pagination). Если указана строка, будет заменен сгенерированный текст ссылки, а если указан объект, будут переопределены и ссылка, и текст.
*src/content/docs/example.md*

```md
---# Скрываем ссылку на предыдущую страницуprev: false---
```

*src/content/docs/example.md*

```md
---# Переопределяем текст ссылки на предыдущую страницуprev: Продолжить обучение---
```

*src/content/docs/example.md*

```md
---# Переопределяем ссылку и текст предыдущей страницыprev:  link: /unrelated-page/  label: Загляните на другую страницу---
```

### `next` <a id="next"></a>

**тип:** `boolean | string | { link?: string; label?: string }`
То же самое, что и [`prev`](#prev), но для ссылки на следующую страницу.
*src/content/docs/example.md*

```md
---# Скрываем ссылку на следующую страницуnext: false---
```

### `pagefind` <a id="pagefind"></a>

**тип:** `boolean`  

**по умолчанию:** `true`
Установите, должна ли эта страница быть включена в поисковый индекс [Pagefind](https://pagefind.app/). Установите значение `false`, чтобы исключить страницу из результатов поиска:
*src/content/docs/example.md*

```md
---# Скрываем эту страницу из поискового индексаpagefind: false---
```

### `draft` <a id="draft"></a>

**тип:** `boolean`  

**по умолчанию:** `false`
Установите, следует ли считать эту страницу черновиком и не включать её в [продакшен-сборки](https://docs.astro.build/ru/reference/cli-reference/#astro-build). Установите значение `true`, чтобы пометить страницу как черновик и сделать её видимой только во время разработки.
*src/content/docs/example.md*

```md
---# Исключить эту страницу из продакшен-сборокdraft: true---
```

Поскольку черновики страниц не включаются в выходные данные сборки, вы не можете добавить черновики страниц напрямую в конфигурацию боковой панели вашего сайта, используя [слаги](/ru/guides/sidebar/#%D0%B2%D0%BD%D1%83%D1%82%D1%80%D0%B5%D0%BD%D0%BD%D0%B8%D0%B5-%D1%81%D1%81%D1%8B%D0%BB%D0%BA%D0%B8).
Черновики страниц в каталогах, используемых для [автоматически сгенерированных ссылок боковой панели](/ru/guides/sidebar/#%D0%B0%D0%B2%D1%82%D0%BE%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B8%D1%80%D1%83%D0%B5%D0%BC%D1%8B%D0%B5-%D1%81%D1%81%D1%8B%D0%BB%D0%BA%D0%B8), автоматически исключаются в продакшен-сборках.
### `sidebar` <a id="sidebar"></a>

**тип:** [`SidebarConfig`](#sidebarconfig)
Управление отображением этой страницы в [боковой панели](/ru/reference/configuration/#sidebar) при использовании автогенерируемой группы ссылок.
#### `SidebarConfig` <a id="sidebarconfig"></a>

```ts
interface SidebarConfig {  label?: string;  order?: number;  hidden?: boolean;  badge?: string | BadgeConfig;  attrs?: Record<string, string | number | boolean | undefined>;}
```

#### `label` <a id="label"></a>

**тип:** `string`  

**по умолчанию:** [`title`](#title-%D0%BE%D0%B1%D1%8F%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE) страницы
Устанавливает метку для этой страницы в боковой панели при отображении в автогенерируемой группе ссылок.
*src/content/docs/example.md*

```md
---title: Об этом проектеsidebar:  label: О сайте---
```

#### `order` <a id="order"></a>

**тип:** `number`
Управляйте порядком этой страницы при сортировке автоматически созданной группы ссылок.
Страницы с меньшим значением параметра `order` отображаются выше в группе ссылок.
*src/content/docs/example.md*

```md
---title: Страница, которая будет отображаться первойsidebar:  order: 1---
```

#### `hidden` <a id="hidden"></a>

**тип:** `boolean`  

**по умолчанию:** `false`
Запрещает включать эту страницу в автоматически создаваемую группу боковой панели.
*src/content/docs/example.md*

```md
---title: Страница, которую нужно скрыть из автоматически созданной боковой панелиsidebar:  hidden: true---
```

#### `badge` <a id="badge"></a>

**тип:** `string | BadgeConfig`
Добавьте значок на страницу в боковой панели, если она отображается в автогенерируемой группе ссылок.
При использовании строки значок будет отображаться с акцентным цветом по умолчанию.
В качестве опции передайте объект [`BadgeConfig`](/ru/reference/configuration/#badgeconfig) с полями `text`, `variant` и `class` для настройки значка.
*src/content/docs/example.md*

```md
---title: Страница со значкомsidebar:  # Используется вариант по умолчанию, соответствующий акцентному цвету вашего сайта  badge: Новое---
```

*src/content/docs/example.md*

```md
---title: Страница со значкомsidebar:  badge:    text: Экспериментально    variant: caution---
```

#### `attrs` <a id="attrs"></a>

**тип:** `Record<string, string | number | boolean | undefined>`
Атрибуты HTML для добавления к ссылке на страницу в боковой панели при отображении в автогенерируемой группе ссылок.
Если поле [`autogenerate.attrs`](/ru/guides/sidebar/#%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D1%81%D0%BA%D0%B8%D0%B5-html-%D0%B0%D1%82%D1%80%D0%B8%D0%B1%D1%83%D1%82%D1%8B-%D0%B4%D0%BB%D1%8F-%D0%B0%D0%B2%D1%82%D0%BE%D0%BC%D0%B0%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8-%D1%81%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D1%8B%D1%85-%D1%81%D1%81%D1%8B%D0%BB%D0%BE%D0%BA) установлено для автоматически сгенерированной группы, к которой относится эта страница, атрибуты в метаданных будут объединены с атрибутами группы.
*src/content/docs/example.md*

```md
---title: Открытие страницы в новой вкладкеsidebar:  # Открывает страницу в новой вкладке  attrs:    target: _blank---
```

## Настройка схемы метаданных <a id="настройка-схемы-метаданных"></a>

Схема метаданных для коллекции контента Starlight `docs` настраивается в файле `src/content.config.ts` с помощью хелпера `docsSchema()`:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Подробнее о схемах коллекций содержимого читайте в разделе [Определение схемы коллекции](https://docs.astro.build/ru/guides/content-collections/#%D0%BE%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5-%D1%81%D1%85%D0%B5%D0%BC%D1%8B-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%86%D0%B8%D0%B8) в документации Astro.
`docsSchema()` принимает следующие параметры:
### `extend` <a id="extend"></a>

**тип:** Схема Zod или функция, возвращающая схему Zod  

**по умолчанию:** `z.object({})`
Расширьте схему Starlight дополнительными полями, задав `extend` в опциях `docsSchema()`.
Значение должно быть [схемой Zod](https://docs.astro.build/ru/guides/content-collections/#defining-datatypes-with-zod).
В следующем примере мы задаем более строгий тип для `description`, чтобы сделать его обязательным, и добавляем новое необязательное поле `category`:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: z.object({        // Делаем встроенное поле обязательным        description: z.string(),        // Добавляем новое поле в схему        category: z.enum(['tutorial', 'guide', 'reference']).optional(),      }),    }),  }),};
```

Чтобы воспользоваться преимуществами [хелпера `image()`](https://docs.astro.build/ru/guides/images/#images-in-content-collections), используйте функцию, которая возвращает расширение вашей схемы:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: ({ image }) => {        return z.object({          // Добавляем поле, которое должно разрешаться в локальное изображение          cover: image(),        });      },    }),  }),};
```