---
title: Данные маршрута | Starlight
source_url: https://starlight.astro.build/ru/reference/route-data
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:49.107382Z'
content_hash: d351465a1502012b8f48bcf82691bd37ed72c39cf5baf9335f37e79fb46ec215
breadcrumbs: []
parent: null
order: 499
license: null
---

# Данные маршрута <a id="_top"></a>

Объект данных маршрута Starlight содержит информацию о текущей странице.
Подробнее о том, как работает модель данных Starlight, читайте в [руководстве «Данные маршрута»](/ru/guides/route-data/).
В компонентах Astro доступ к данным маршрута осуществляется через `Astro.locals.starlightRoute`:
*src/components/Custom.astro*

```text
---const { hasSidebar } = Astro.locals.starlightRoute;---
```

В [мидлварах для маршрутов](/ru/guides/route-data/#%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0-%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85-%D0%BC%D0%B0%D1%80%D1%88%D1%80%D1%83%D1%82%D0%B0) доступ к данным маршрута осуществляется через объект `context`, передаваемый в вашу функцию-мидлвар:
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  const { hasSidebar } = context.locals.starlightRoute;});
```

## `starlightRoute` <a id="starlightroute"></a>

Объект `starlightRoute` имеет следующие свойства:
### `dir` <a id="dir"></a>

**Тип:** `'ltr' | 'rtl'`
Направление текста страницы.
### `lang` <a id="lang"></a>

**Тип:** `string`
Тег языка BCP-47 для локали этой страницы. Например: `en`, `zh-CN` или `pt-BR`.
### `locale` <a id="locale"></a>

**Тип:** `string | undefined`
Базовый путь, по которому доступен язык. `undefined` для корневых локалей.
### `siteTitle` <a id="sitetitle"></a>

**Тип:** `string`
Заголовок сайта для локали этой страницы.
### `siteTitleHref` <a id="sitetitlehref"></a>

**Тип:** `string`
Значение для атрибута `href` заголовка сайта, ссылающегося на главную страницу, например, `/`.
Для многоязычных сайтов это будет включать текущую локаль. Например: `/en/` или `/zh-cn/`.
### `id` <a id="id"></a>

**Тип:** `string`
Слаг для этой страницы.
### `isFallback` <a id="isfallback"></a>

**Тип:** `boolean | undefined`
`true`, если эта страница не переведена на текущий язык и отображает контент по умолчанию из основной локали.
Используется только на многоязычных сайтах.
### `entryMeta` <a id="entrymeta"></a>

**Тип:** `{ dir: 'ltr' | 'rtl'; lang: string }`
Метаданные локали для контента страницы. Могут отличаться от значений локали верхнего уровня, если страница использует контент по умолчанию.
### `entry` <a id="entry"></a>

Запись коллекции контента Astro для текущей страницы.
Включает значения метаданных для текущей страницы в `entry.data`.
```ts
entry: {  data: {    title: string;    description: string | undefined;    // и т. д.  }}
```

Узнайте больше о структуре этого объекта в справочнике: [`CollectionEntry`](https://docs.astro.build/en/reference/modules/astro-content/#collectionentry).
### `sidebar` <a id="sidebar"></a>

**Тип:** `Array<SidebarLink | SidebarGroup>`
Элементы боковой панели навигации сайта для этой страницы.
Каждая запись представляет собой либо ссылку боковой панели, либо группу боковой панели.
#### Тип `SidebarLink` <a id="тип-sidebarlink"></a>

Записи ссылок боковой панели представляют собой ссылку, отображаемую в боковой панели, и имеют следующие свойства:
##### `type` <a id="type"></a>

**Тип:** `'link'`
Тип, определяющий эту запись как ссылку боковой панели.
##### `label` <a id="label"></a>

**Тип:** `string`
Текст ссылки.
##### `href` <a id="href"></a>

**Тип:** `string`
URL, на который указывает ссылка.
##### `isCurrent` <a id="iscurrent"></a>

**Тип:** `boolean`
`true`, если ссылка ведёт на текущую страницу.
##### `attrs` <a id="attrs"></a>

**Тип:** `Record<string, string | number | boolean | undefined>`
HTML-атрибуты, добавляемые к отображаемому элементу `<a>`.
##### `badge` <a id="badge"></a>

**Тип:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Настройка значка, отображаемого рядом с меткой ссылки (если есть).  

Подробнее см. в [справочнике по пропсам компонента `<Badge>`](/ru/components/badges/#%D0%BF%D0%B0%D1%80%D0%B0%D0%BC%D0%B5%D1%82%D1%80%D1%8B-badge).
##### `autogenerate` <a id="autogenerate"></a>

**Тип:** `{ directory: string } | undefined`
Для ссылок, созданных из [автогенерируемой записи боковой панели](/ru/guides/sidebar/#%D0%B0%D0%B2%D1%82%D0%BE%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B8%D1%80%D1%83%D0%B5%D0%BC%D1%8B%D0%B5-%D1%81%D1%81%D1%8B%D0%BB%D0%BA%D0%B8), `directory` соответствует настроенному значению [`autogenerate.directory`](/ru/reference/configuration/#sidebar).
Если конфигурация [`sidebar`](/ru/reference/configuration/#sidebar) не задана, Starlight генерирует записи для всех страниц документации и использует пустую строку (`''`) в качестве значения `directory`.
#### Тип `SidebarGroup` <a id="тип-sidebargroup"></a>

Записи групп боковой панели представляют собой группу ссылок, отображаемую в боковой панели, и имеют следующие свойства:
##### `type` <a id="type-1"></a>

**Тип:** `'group'`
Тип, определяющий эту запись как группу боковой панели.
##### `label` <a id="label-1"></a>

**Тип:** `string`
Текст группы.
##### `entries` <a id="entries"></a>

**Тип:** `Array<SidebarLink | SidebarGroup>`
Вложенные записи боковой панели внутри этой группы (могут быть ссылками или группами).
##### `collapsed` <a id="collapsed"></a>

**Тип:** `boolean`
Сворачивается ли группа по умолчанию.
##### `badge` <a id="badge-1"></a>

**Тип:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Настройка значка, отображаемого рядом с меткой группы (если есть).  

Подробнее см. в [справочнике по пропсам компонента `<Badge>`](/ru/components/badges/#%D0%BF%D0%B0%D1%80%D0%B0%D0%BC%D0%B5%D1%82%D1%80%D1%8B-badge).
##### `autogenerate` <a id="autogenerate-1"></a>

**Тип:** `{ directory: string } | undefined`
Для групп, созданных из [автогенерируемой записи боковой панели](/ru/guides/sidebar/#%D0%B0%D0%B2%D1%82%D0%BE%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B8%D1%80%D1%83%D0%B5%D0%BC%D1%8B%D0%B5-%D1%81%D1%81%D1%8B%D0%BB%D0%BA%D0%B8), `directory` соответствует настроенному значению [`autogenerate.directory`](/ru/reference/configuration/#sidebar).
Если конфигурация [`sidebar`](/ru/reference/configuration/#sidebar) не задана, Starlight генерирует записи для всех страниц документации и использует пустую строку (`''`) в качестве значения `directory`.
### `hasSidebar` <a id="hassidebar"></a>

**Тип:** `boolean`
Отображать ли боковую панель на этой странице.
### `pagination` <a id="pagination"></a>

**Тип:** `{ prev: SidebarLink | undefined; next: SidebarLink | undefined }`
Ссылки на предыдущую и следующую страницы в боковой панели, если она включена.
### `toc` <a id="toc"></a>

**Тип:** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
Содержание для этой страницы, если оно включено.
### `headings` <a id="headings"></a>

**Тип:** `{ depth: number; slug: string; text: string }[]`
Массив всех заголовков Markdown, извлечённых с текущей страницы.  

Используйте [`toc`](#toc), если хотите создать компонент содержания, который будет учитывать параметры конфигурации Starlight.
### `lastUpdated` <a id="lastupdated"></a>

**Тип:** `Date | undefined`
Объект JavaScript `Date`, представляющий дату последнего обновления этой страницы, если это включено.
### `editUrl` <a id="editurl"></a>

**Тип:** `URL | undefined`
Объект `URL` для адреса, по которому можно отредактировать эту страницу, если это включено.
### `head` <a id="head"></a>

**Тип:** [`HeadConfig[]`](/ru/reference/configuration/#headconfig)
Массив всех тегов, которые следует включить в `<head>` текущей страницы.
Включает важные теги, такие как `<title>` и `<meta charset="utf-8">`.
## Утилиты <a id="утилиты"></a>

### `defineRouteMiddleware()` <a id="defineroutemiddleware"></a>

Используйте утилиту `defineRouteMiddleware()`, чтобы типизировать мидлвар-модуль для маршрута:
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  // ...});
```

### Тип `StarlightRouteData` <a id="тип-starlightroutedata"></a>

Если вы пишете код, который должен работать с данными маршрута Starlight, вы можете импортировать тип `StarlightRouteData`, чтобы соответствовать структуре `Astro.locals.starlightRoute`.
В следующем примере функция `usePageTitleInTOC()` обновляет данные маршрута, чтобы использовать заголовок текущей страницы в качестве метки для первого элемента в содержании, заменяя стандартную метку «Обзор».
Тип `StarlightRouteData` позволяет проверить, являются ли изменения данных маршрута допустимыми.
*src/route-utils.ts*

```ts
import type { StarlightRouteData } from '@astrojs/starlight/route-data';
export function usePageTitleInTOC(starlightRoute: StarlightRouteData) {  const overviewLink = starlightRoute.toc?.items[0];  if (overviewLink) {    overviewLink.text = starlightRoute.entry.data.title;  }}
```

Эту функцию затем можно вызвать из мидлвара маршрута:
*src/route-middleware.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';import { usePageTitleInTOC } from './route-utils';
export const onRequest = defineRouteMiddleware((context) => {  usePageTitleInTOC(context.locals.starlightRoute);});
```