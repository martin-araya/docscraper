---
title: 아이콘 참조 | Starlight
source_url: https://starlight.astro.build/ko/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:36.361230Z'
content_hash: c25f3a5f4e6f1702bb37dd567a66da7c0ef6a4fbae5fa1865c1417c95fc3b511
breadcrumbs: []
parent: null
order: 377
license: null
---

# 아이콘 참조 <a id="_top"></a>

Starlight는 `<Icon>` 컴포넌트를 사용하여 콘텐츠에 표시할 수 있는 내장 아이콘 세트를 제공합니다.
## 아이콘 사용 <a id="아이콘-사용"></a>

아이콘은 [`<Icon>`](/ko/components/icons/) 컴포넌트를 사용하여 표시할 수 있습니다.
또한 [카드](/ko/components/cards/)와 같은 다른 컴포넌트나 [히어로 액션](/ko/reference/frontmatter/#hero)과 같은 설정에서도 자주 사용됩니다.
## `StarlightIcon` 타입 <a id="starlighticon-타입"></a>

`StarlightIcon` TypeScript 타입을 사용하여 [Starlight의 기본 제공 아이콘](#%EB%AA%A8%EB%93%A0-%EC%95%84%EC%9D%B4%EC%BD%98)의 이름을 참조할 수 있습니다.
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## 모든 아이콘 <a id="모든-아이콘"></a>

사용 가능한 모든 아이콘의 목록과 관련 이름이 아래에 나와 있습니다. 아이콘을 클릭하면 해당 이름을 클립보드에 복사할 수 있습니다.