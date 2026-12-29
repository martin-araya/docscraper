---
title: 프런트매터 참조 | Starlight
source_url: https://starlight.astro.build/ko/reference/frontmatter
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:09.660130Z'
content_hash: fcc369269f978ff72105d790a0e1d7254b765659a3d02b49f4ecc00f5119400e
breadcrumbs: []
parent: null
order: 376
license: null
---

# 프런트매터 참조 <a id="_top"></a>

프런트매터의 값을 설정하여 Starlight에서 개별 Markdown 및 MDX 페이지를 변경할 수 있습니다. 예를 들어 일반 페이지에서는 `title` 및 `description` 필드를 설정할 수 있습니다.
*src/content/docs/example.md*

```md
---title: 이 프로젝트에 대하여description: 내가 진행 중인 프로젝트에 대해 자세히 알아보세요.---
나를 소개하는 페이지에 오신 것을 환영합니다!
```

## 프런트매터 필드 <a id="프런트매터-필드"></a>

### `title` (필수) <a id="title-필수"></a>

**타입:** `string`
모든 페이지에 제목을 제공해야 합니다. 이는 페이지 상단, 브라우저 탭 및 페이지 메타데이터에 표시됩니다.
### `description` <a id="description"></a>

**타입:** `string`
페이지 설명은 페이지 메타데이터에 사용되며 검색 엔진과 소셜 미디어 미리 보기에서 선택됩니다.
### `slug` <a id="slug"></a>

**타입**: `string`
페이지의 슬러그를 재정의합니다. 자세한 내용은 Astro 공식문서의 [“사용자 지정 ID 정의”](https://docs.astro.build/ko/guides/content-collections/#%EC%82%AC%EC%9A%A9%EC%9E%90-%EC%A7%80%EC%A0%95-id-%EC%A0%95%EC%9D%98)를 참조하세요.
### `editUrl` <a id="editurl"></a>

**타입:** `string | boolean`
을 변경합니다. 특정 페이지에 대한 “페이지 편집” 링크를 비활성화하거나 이 페이지의 콘텐츠를 편집할 수 있는 대체 URL을 제공하려면 `false`로 설정합니다.
### `head` <a id="head"></a>

**타입:** [`HeadConfig[]`](/ko/reference/configuration/#headconfig)
`head` 프런트매터 필드를 사용하여 페이지의 `<head>`에 태그를 추가할 수 있습니다. 이는 사용자 정의 스타일, 메타데이터 또는 기타 태그를 단일 페이지에 추가할 수 있음을 의미합니다. [전역 `head` 옵션](/ko/reference/configuration/#head)과 유사합니다.
*src/content/docs/example.md*

```md
---title: 회사 소개head:  # 사용자 정의 <title> 태그 사용  - tag: title    content: title에 대한 사용자 정의---
```

### `tableOfContents` <a id="tableofcontents"></a>

**타입:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number; }`
[전역 tableOfContents 구성](/ko/reference/configuration/#tableofcontents)을 변경합니다.
포함된 제목의 레벨을 변경하거나 값을 `false`로 설정하여 페이지에서 목차를 숨길 수 있습니다.
*src/content/docs/example.md*

```md
---title: 목차에 H2만 있는 페이지tableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```

*src/content/docs/example.md*

```md
---title: 목차가 없는 페이지tableOfContents: false---
```

### `template` <a id="template"></a>

**타입:** `'doc' | 'splash'`  

**기본값:** `'doc'`
이 페이지의 레이아웃 템플릿을 설정합니다. 페이지는 기본적으로 `'doc'` 레이아웃을 사용합니다. 랜딩 페이지용으로 설계된 사이드바 없이 더 넓은 레이아웃을 사용하려면 `'splash'`로 설정하세요.
### `hero` <a id="hero"></a>

**타입:** [`HeroConfig`](#heroconfig)
페이지 상단에 hero 컴포넌트를 추가합니다. `template: splash`와 잘 작동합니다.
예를 들어 이 구성은 저장소에서 이미지를 로드하는 것을 포함하여 몇 가지 일반적인 옵션을 보여줍니다.
*src/content/docs/example.md*

```md
---title: 나의 홈페이지template: splashhero:  title: '내 프로젝트: Stellar Stuff Sooner'  tagline: 물건을 달에 가져갔다가 눈 깜짝할 사이에 다시 가져올 수 있습니다.  image:    alt: 반짝이는 밝은 색상의 로고    file: ../../assets/logo.png  actions:    - text: 더보기      link: /getting-started/      icon: right-arrow    - text: Github에서 보기      link: https://github.com/astronaut/my-project      icon: external      variant: minimal      attrs:        rel: me---
```

밝은 모드와 어두운 모드에서 다양한 버전의 hero 이미지를 표시할 수 있습니다.
*src/content/docs/example.md*

```md
---hero:  image:    alt: 반짝이는 밝은 색상의 로고    dark: ../../assets/logo-dark.png    light: ../../assets/logo-light.png---
```

#### `HeroConfig` <a id="heroconfig"></a>

```ts
interface HeroConfig {  title?: string;  tagline?: string;  image?:    | {        // 저장소에 있는 이미지의 상대 경로입니다.        file: string;        // 보조 기술이 이미지에 접근할 수 있도록 하는 대체 텍스트입니다.        alt?: string;      }    | {        // 어두운 모드에 사용할 저장소의 이미지에 대한 상대 경로입니다.        dark: string;        // 밝은 모드에 사용할 저장소의 이미지에 대한 상대 경로입니다.        light: string;        // 보조 기술이 이미지에 접근할 수 있도록 하는 대체 텍스트입니다.        alt?: string;      }    | {        // 이미지 슬롯에 사용할 원시 HTML입니다.        // 사용자 정의 `<img>` 태그 또는 인라인 `<svg>` 태그일 수 있습니다.        html: string;      };  actions?: Array<{    text: string;    link: string;    variant?: 'primary' | 'secondary' | 'minimal';    icon?: string;    attrs?: Record<string, string | number | boolean>;  }>;}
```

### `banner` <a id="banner"></a>

**타입:** `{ content: string }`
이 페이지 상단에 공지 배너를 표시합니다.
`content` 값에는 링크나 다른 콘텐츠에 대한 HTML이 포함될 수 있습니다.
예를 들어, 이 페이지에서는 `example.com`으로 이동하는 링크가 포함된 배너가 표시됩니다.
*src/content/docs/example.md*

```md
---title: 배너가 포함된 페이지banner:  content: |    방금 멋진 것을 출시했습니다!    <a href="https://example.com">확인하러 가기</a>---
```

### `lastUpdated` <a id="lastupdated"></a>

**타입:** `Date | boolean`
[전역 `lastUpdated` 옵션](/ko/reference/configuration/#lastupdated)을 변경합니다. 날짜가 지정된 경우 유효한 [YAML 타임스탬프](https://yaml.org/type/timestamp.html)여야 하며 이 페이지의 Git 기록에 저장된 날짜를 변경합니다.
*src/content/docs/example.md*

```md
---title: 수정된 최종 업데이트 날짜가 포함된 페이지lastUpdated: 2022-08-09---
```

### `prev` <a id="prev"></a>

**타입:** `boolean | string | { link?: string; label?: string }`
[전역 `pagination` 옵션](/ko/reference/configuration/#pagination)을 변경합니다. 문자열로 설정하면 생성된 링크 텍스트가 대체되고, 객체로 설정하면 링크와 텍스트가 모두 변경됩니다.
*src/content/docs/example.md*

```md
---# 이전 페이지 링크 숨기기prev: false---
```

*src/content/docs/example.md*

```md
---# 이전 페이지 링크의 텍스트 변경prev: 튜토리얼 계속하기---
```

*src/content/docs/example.md*

```md
---# 이전 페이지 링크와 텍스트 모두 변경prev:  link: /unrelated-page/  label: 다른 페이지를 확인하세요.---
```

### `next` <a id="next"></a>

**타입:** `boolean | string | { link?: string; label?: string }`
[`prev`](#prev)와 동일하지만 다음 페이지 링크용입니다.
*src/content/docs/example.md*

```md
---# 다음 페이지 링크 숨기기next: false---
```

### `pagefind` <a id="pagefind"></a>

**타입:** `boolean`  

**기본값:** `true`
이 페이지를 [Pagefind](https://pagefind.app/) 검색 색인에 포함할지 여부를 설정합니다. 검색 결과에서 페이지를 제외하려면 값을 `false`로 설정하세요.
*src/content/docs/example.md*

```md
---# 검색 색인에서 이 페이지 숨기기pagefind: false---
```

### `draft` <a id="draft"></a>

**타입:** `boolean`  

**기본값:** `false`
이 페이지를 초안으로 간주하여 [프로덕션 빌드](https://docs.astro.build/ko/reference/cli-reference/#astro-build)에서 제외할지 설정합니다. 페이지를 초안으로 표시하여 개발 중에만 표시하려면 `true`로 설정하세요.
*src/content/docs/example.md*

```md
---# 프로덕션 빌드에서 이 페이지 제외draft: true---
```

초안 페이지는 빌드 출력에 포함되지 않으므로 [슬러그](/ko/guides/sidebar/#%EB%82%B4%EB%B6%80-%EB%A7%81%ED%81%AC)를 사용하여 사이트 사이드바 구성에 직접 초안 페이지를 추가할 수 없습니다.
[자동 생성된 사이드바 링크](/ko/guides/sidebar/#%EC%9E%90%EB%8F%99-%EC%83%9D%EC%84%B1-%EB%A7%81%ED%81%AC)에 사용되는 디렉터리의 초안 페이지는 프로덕션 빌드에서 자동으로 제외됩니다.
### `sidebar` <a id="sidebar"></a>

**타입:** [`SidebarConfig`](#sidebarconfig)
자동 생성된 링크 그룹을 사용할 때 이 페이지가 [사이드바](/ko/reference/configuration/#sidebar)에 표시되는 방식을 제어합니다.
#### `SidebarConfig` <a id="sidebarconfig"></a>

```ts
interface SidebarConfig {  label?: string;  order?: number;  hidden?: boolean;  badge?: string | BadgeConfig;  attrs?: Record<string, string | number | boolean | undefined>;}
```

#### `label` <a id="label"></a>

**타입:** `string`  

**기본값:** 페이지의 [`title`](#title-%ED%95%84%EC%88%98)
자동 생성된 링크 그룹에 표시될 때 사이드바에서 이 페이지에 대한 라벨을 설정합니다.
*src/content/docs/example.md*

```md
---title: 이 프로젝트에 대하여sidebar:  label: 소개---
```

#### `order` <a id="order"></a>

**타입:** `number`
자동 생성된 링크 그룹을 정렬할 때 이 페이지의 순서를 제어합니다. 링크 그룹에서는 낮은 숫자가 위쪽에 표시됩니다.
*src/content/docs/example.md*

```md
---title: 첫 번째로 표시될 페이지sidebar:  order: 1---
```

#### `hidden` <a id="hidden"></a>

**타입:** `boolean`
**기본값:** `false`
이 페이지가 자동 생성된 사이드바 그룹에 포함되지 않도록 합니다.
*src/content/docs/example.md*

```md
---title: 자동 생성된 사이드바에서 숨길 페이지sidebar:  hidden: true---
```

#### `badge` <a id="badge"></a>

**타입:** `string | BadgeConfig`
자동 생성된 링크 그룹에 표시될 때 사이드바의 페이지에 배지를 추가합니다. 문자열을 사용하면 배지가 기본 강조 색상으로 표시됩니다. 선택적으로, `text`, `variant`, `class` 필드가 포함된 [BadgeConfig 객체](/ko/reference/configuration/#badgeconfig)를 전달하여 배지를 사용자가 원하는대로 변경할 수 있습니다.
*src/content/docs/example.md*

```md
---title: 배지를 사용하는 페이지sidebar:  # 사이트의 강조 색상과 일치하는 기본 변형을 사용합니다.  badge: New---
```

*src/content/docs/example.md*

```md
---title: 배지를 사용하는 페이지sidebar:  badge:    text: 실험적 기능    variant: caution---
```

#### `attrs` <a id="attrs"></a>

**타입:** `Record<string, string | number | boolean | undefined>`
사이드바에서 자동 생성된 링크 그룹을 사용할 때, 이 페이지의 링크에 추가할 HTML 속성을 설정합니다.
이 페이지가 속한 자동 생성 그룹에 [`autogenerate.attrs`](/ko/guides/sidebar/#%EC%9E%90%EB%8F%99-%EC%83%9D%EC%84%B1-%EB%A7%81%ED%81%AC%EC%9D%98-%EC%82%AC%EC%9A%A9%EC%9E%90-%EC%A0%95%EC%9D%98-html-%EC%86%8D%EC%84%B1)가 설정되어 있으면 프런트매터 속성이 그룹 속성과 병합됩니다.
*src/content/docs/example.md*

```md
---title: 새 탭에서 열리는 페이지sidebar:  # 새 탭에서 페이지를 엽니다.  attrs:    target: _blank---
```

## 프런트매터 스키마 사용자 정의 <a id="프런트매터-스키마-사용자-정의"></a>

Starlight의 `docs` 콘텐츠 컬렉션에 대한 프런트매터 스키마는 `docsSchema()` 도우미를 사용하여 `src/content.config.ts`에 구성됩니다.
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Astro 공식문서의 [“컬렉션 스키마 정의”](https://docs.astro.build/ko/guides/content-collections/#%EC%BB%AC%EB%A0%89%EC%85%98-%EC%8A%A4%ED%82%A4%EB%A7%88-%EC%A0%95%EC%9D%98)에서 콘텐츠 컬렉션 스키마에 대해 자세히 알아보세요.
`docsSchema()`는 다음 옵션을 사용합니다:
### `extend` <a id="extend"></a>

**타입:** Zod 스키마 또는 Zod 스키마를 반환하는 함수  

**기본값:** `z.object({})`
`docsSchema()` 옵션에서 `extend`를 설정하여 추가 필드로 Starlight의 스키마를 확장하세요.
값은 [Zod 스키마](https://docs.astro.build/ko/guides/content-collections/#zod%EB%A5%BC-%EC%82%AC%EC%9A%A9%ED%95%9C-%EB%8D%B0%EC%9D%B4%ED%84%B0-%ED%83%80%EC%9E%85-%EC%A0%95%EC%9D%98)여야 합니다.
다음 예시에서는 `description` 필드에 더 엄격한 타입을 제공하여 필수 항목으로 만들고, 새로운 선택적 필드인 `category`를 추가합니다.
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: z.object({        // 기본 제공 필드를 선택 사항이 아닌 필수 항목으로 변경합니다.        description: z.string(),        // 스키마에 새 필드를 추가합니다.        category: z.enum(['tutorial', 'guide', 'reference']).optional(),      }),    }),  }),};
```

[Astro `image()` 도우미](https://docs.astro.build/ko/guides/images/#%EC%BD%98%ED%85%90%EC%B8%A0-%EC%BB%AC%EB%A0%89%EC%85%98%EC%9D%98-%EC%9D%B4%EB%AF%B8%EC%A7%80)를 활용하려면 스키마 확장을 반환하는 함수를 사용하세요.
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: ({ image }) => {        return z.object({          // 로컬 이미지로 확인되어야 하는 필드를 추가합니다.          cover: image(),        });      },    }),  }),};
```