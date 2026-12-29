---
title: 경로 데이터 참조 | Starlight
source_url: https://starlight.astro.build/ko/reference/route-data
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:54.043028Z'
content_hash: 1a86f9792d3b515392e9a90fd1ab9de664767d7b535a2e73949d80151bbd55d6
breadcrumbs: []
parent: null
order: 380
license: null
---

# 경로 데이터 참조 <a id="_top"></a>

Starlight의 경로 데이터 객체는 현재 페이지에 대한 정보를 담고 있습니다.
Starlight의 데이터 모델 작동 방식에 대한 자세한 내용은 [“경로 데이터” 가이드](/ko/guides/route-data/)에서 확인하세요.
Astro 컴포넌트에서는 `Astro.locals.starlightRoute`를 통해 경로 데이터에 접근할 수 있습니다.
*src/components/Custom.astro*

```text
---const { hasSidebar } = Astro.locals.starlightRoute;---
```

[경로 미들웨어](/ko/guides/route-data/#%EA%B2%BD%EB%A1%9C-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%82%AC%EC%9A%A9%EC%9E%90-%EC%A0%95%EC%9D%98)에서는 미들웨어 함수에 전달된 컨텍스트 객체에서 경로 데이터에 접근합니다.
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  const { hasSidebar } = context.locals.starlightRoute;});
```

## `starlightRoute` <a id="starlightroute"></a>

`starlightRoute` 객체는 다음 속성을 가집니다.
### `dir` <a id="dir"></a>

**타입:** `'ltr' | 'rtl'`
페이지 작성 방향입니다.
### `lang` <a id="lang"></a>

**타입:** `string`
이 페이지의 로케일에 대한 BCP-47 언어 태그입니다. 예: `en`, `zh-CN` 또는 `pt-BR`
### `locale` <a id="locale"></a>

**타입:** `string | undefined`
언어가 제공되는 기본 경로입니다. 루트 로케일 슬러그의 경우 `undefined`입니다.
### `siteTitle` <a id="sitetitle"></a>

**타입:** `string`
이 페이지의 로케일에 대한 사이트 제목입니다.
### `siteTitleHref` <a id="sitetitlehref"></a>

**타입:** `string`
`/`처럼 홈페이지와 연결되는 사이트 제목 `href` 속성의 값입니다.
다국어 사이트의 경우 `/en/` 또는 `/zh-cn/`과 같은 현재 로케일이 포함됩니다.
### `id` <a id="id"></a>

**타입:** `string`
이 페이지의 슬러그입니다.
### `isFallback` <a id="isfallback"></a>

**타입:** `boolean | undefined`
이 페이지가 현재 언어로 번역되지 않고 기본 로케일의 대체 콘텐츠를 사용하는 경우 `true`입니다.
다국어 사이트에서만 사용됩니다.
### `entryMeta` <a id="entrymeta"></a>

**타입:** `{ dir: 'ltr' | 'rtl'; lang: string }`
페이지 콘텐츠의 로케일 메타데이터입니다. 페이지가 대체 콘텐츠를 사용하는 경우 최상위 로케일 값과 다를 수 있습니다.
### `entry` <a id="entry"></a>

현재 페이지에 대한 Astro 콘텐츠 컬렉션 항목입니다.
`entry.data`는 현재 페이지에 대한 프론트매터 값을 포함합니다.
```ts
entry: {  data: {    title: string;    description: string | undefined;    // 기타  }}
```

[Astro 컬렉션 엔트리 타입](https://docs.astro.build/ko/reference/modules/astro-content/#collectionentry) 참조에서 이 객체의 형태에 대해 자세히 알아보세요.
### `sidebar` <a id="sidebar"></a>

**타입:** `Array<SidebarLink | SidebarGroup>`
페이지에 대한 사이트 탐색 사이드바 엔트리입니다.
각 엔트리는 사이드바 링크 또는 사이드바 그룹입니다.
#### `SidebarLink` 타입 <a id="sidebarlink-타입"></a>

사이드바 링크 엔트리는 사이드바에 렌더링된 링크를 나타내며 다음과 같은 속성을 가집니다.
##### `type` <a id="type"></a>

**타입:** `'link'`
이 엔트리를 사이드바 링크로 식별하는 타입입니다.
##### `label` <a id="label"></a>

**타입:** `string`
링크의 텍스트입니다.
##### `href` <a id="href"></a>

**타입:** `string`
링크가 가리키는 URL입니다.
##### `isCurrent` <a id="iscurrent"></a>

**타입:** `boolean`
링크가 현재 페이지를 가리키는 경우 `true`입니다.
##### `attrs` <a id="attrs"></a>

**타입:** `Record<string, string | number | boolean | undefined>`
렌더링된 `<a>` 요소에 추가된 HTML 속성입니다.
##### `badge` <a id="badge"></a>

**타입:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
링크 레이블 옆에 렌더링할 배지 설정입니다(있는 경우).
자세한 내용은 [`<Badge>` 컴포넌트 속성 참조](/ko/components/badges/#badge-%EC%86%8D%EC%84%B1)를 확인하세요.
##### `autogenerate` <a id="autogenerate"></a>

**타입:** `{ directory: string } | undefined`
[자동 생성된 사이드바 엔트리](/ko/guides/sidebar/#%EC%9E%90%EB%8F%99-%EC%83%9D%EC%84%B1-%EB%A7%81%ED%81%AC)에서 생성된 링크의 경우, `directory`는 설정된 [`autogenerate.directory`](/ko/reference/configuration/#sidebar) 값과 일치합니다.
[`sidebar`](/ko/reference/configuration/#sidebar)가 설정되지 않은 경우, Starlight는 모든 문서 페이지에 대한 엔트리를 생성하고 `directory` 값으로 빈 문자열(`''`)을 사용합니다.
#### `SidebarGroup` 타입 <a id="sidebargroup-타입"></a>

사이드바 그룹 엔트리는 사이드바에 렌더링된 링크 그룹을 나타내며 다음과 같은 속성을 가집니다.
##### `type` <a id="type-1"></a>

**타입:** `'group'`
이 엔트리를 사이드바 그룹으로 식별하는 타입입니다.
##### `label` <a id="label-1"></a>

**타입:** `string`
그룹의 텍스트입니다.
##### `entries` <a id="entries"></a>

**타입:** `Array<SidebarLink | SidebarGroup>`
이 그룹 내의 중첩된 사이드바 엔트리입니다. 링크 또는 그룹일 수 있습니다.
##### `collapsed` <a id="collapsed"></a>

**타입:** `boolean`
그룹이 기본적으로 접혀 있는지 여부입니다.
##### `badge` <a id="badge-1"></a>

**타입:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
그룹 레이블 옆에 렌더링할 배지 설정입니다(있는 경우).
자세한 내용은 [`<Badge>` 컴포넌트 속성 참조](/ko/components/badges/#badge-%EC%86%8D%EC%84%B1)를 확인하세요.
##### `autogenerate` <a id="autogenerate-1"></a>

**타입:** `{ directory: string } | undefined`
[자동 생성된 사이드바 엔트리](/ko/guides/sidebar/#%EC%9E%90%EB%8F%99-%EC%83%9D%EC%84%B1-%EB%A7%81%ED%81%AC)에서 생성된 그룹의 경우, `directory`는 설정된 [`autogenerate.directory`](/ko/reference/configuration/#sidebar) 값과 일치합니다.
[`sidebar`](/ko/reference/configuration/#sidebar)가 설정되지 않은 경우, Starlight는 모든 문서 페이지에 대한 엔트리를 생성하고 `directory` 값으로 빈 문자열(`''`)을 사용합니다.
### `hasSidebar` <a id="hassidebar"></a>

**타입:** `boolean`
이 페이지에 사이드바를 표시할지 여부입니다.
### `pagination` <a id="pagination"></a>

**타입:** `{ prev: SidebarLink | undefined; next: SidebarLink | undefined }`
활성화된 경우 사이드바의 이전 및 다음 페이지로 이동하는 링크를 표시합니다.
### `toc` <a id="toc"></a>

**타입:** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
활성화된 경우 이 페이지의 목차를 표시합니다.
### `headings` <a id="headings"></a>

**타입:** `{ depth: number; slug: string; text: string }[]`
현재 페이지에서 추출된 모든 Markdown 제목의 배열입니다.
Starlight의 구성 옵션을 준수하는 콘텐츠 목차 컴포넌트를 생성하기 위해서는 [`toc`](#toc)를 사용하세요.
### `lastUpdated` <a id="lastupdated"></a>

**타입:** `Date | undefined`
활성화된 경우 이 페이지가 마지막으로 업데이트된 날짜를 나타내기 위해 JavaScript `Date`객체가 사용됩니다.
### `editUrl` <a id="editurl"></a>

**타입:** `URL | undefined`
활성화된 경우 이 페이지를 편집할 수 있는 주소를 나타내기 위해 `URL` 객체가 사용됩니다.
### `head` <a id="head"></a>

**타입:** [`HeadConfig[]`](/ko/reference/configuration/#headconfig)
현재 페이지의 `<head>`에 포함할 모든 태그의 배열입니다.
`<title>` 및 `<meta charset="utf-8">`과 같은 중요한 태그를 포함합니다.
## 유틸리티 <a id="유틸리티"></a>

### `defineRouteMiddleware()` <a id="defineroutemiddleware"></a>

`defineRouteMiddleware()` 유틸리티를 사용하여 경로 미들웨어 모듈의 타입을 지정하세요:
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  // ...});
```

### `StarlightRouteData` 타입 <a id="starlightroutedata-타입"></a>

Starlight의 경로 데이터를 사용해야 하는 코드를 작성하는 경우, `StarlightRouteData` 타입을 가져와 `Astro.locals.starlightRoute`의 형태와 일치시킬 수 있습니다.
다음 예제에서 `usePageTitleInTOC()` 함수는 경로 데이터를 업데이트하여 현재 페이지의 제목을 목차의 첫 번째 항목 레이블로 사용하고 기본 “개요” 레이블을 대체합니다. `StarlightRouteData` 타입을 사용하면 경로 데이터 변경 사항이 유효한지 확인할 수 있습니다.
*src/route-utils.ts*

```ts
import type { StarlightRouteData } from '@astrojs/starlight/route-data';
export function usePageTitleInTOC(starlightRoute: StarlightRouteData) {  const overviewLink = starlightRoute.toc?.items[0];  if (overviewLink) {    overviewLink.text = starlightRoute.entry.data.title;  }}
```

이 함수는 경로 미들웨어에서 호출할 수 있습니다.
*src/route-middleware.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';import { usePageTitleInTOC } from './route-utils';
export const onRequest = defineRouteMiddleware((context) => {  usePageTitleInTOC(context.locals.starlightRoute);});
```