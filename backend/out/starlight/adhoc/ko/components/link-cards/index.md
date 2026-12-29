---
title: 링크 카드 | Starlight
source_url: https://starlight.astro.build/ko/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:13.947412Z'
content_hash: f78e0240754685a3ab987f1deb4672ee3c1237f155ebfb27f5f5864b59e4440d
breadcrumbs: []
parent: null
order: 358
license: null
---

# 링크 카드 <a id="_top"></a>

다른 페이지로 연결되는 링크를 눈에 잘 띄게 표시하려면 `<LinkCard>` 컴포넌트를 사용하세요.
*미리보기*
[Starlight 사용자 정의](/ko/guides/customization/)사용자 정의 스타일, 글꼴 등을 사용하여 스타라이트 사이트를 나만의 사이트로 만드는 방법을 알아보세요.

## 가져오기 <a id="가져오기"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## 사용 <a id="사용"></a>

`<LinkCard>` 컴포넌트를 사용하여 링크를 눈에 잘 띄게 표시합니다.
각 `<LinkCard>`에는 [`title`](#title) 및 [`href`](#href) 속성이 필요합니다.
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Markdown으로 콘텐츠 작성"  href="/ko/guides/authoring-content/"/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard title="Markdown으로 콘텐츠 작성" href="/ko/guides/authoring-content/" /%}
```
*미리보기*
[Markdown으로 콘텐츠 작성](/ko/guides/authoring-content/)

### 링크 설명 추가 <a id="링크-설명-추가"></a>

[`description`](#description) 속성을 사용하여 링크 카드에 간단한 설명을 추가합니다.
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="국제화"  href="/ko/guides/i18n/"  description="여러 언어를 지원하도록 Starlight를 구성합니다."/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="국제화"   href="/ko/guides/i18n/"   description="여러 언어를 지원하도록 Starlight를 구성합니다." /%}
```
*미리보기*
[국제화](/ko/guides/i18n/)여러 언어를 지원하도록 Starlight를 구성합니다.

### 링크 카드 그룹화 <a id="링크-카드-그룹화"></a>

[`<CardGrid>`](/ko/components/card-grids/) 컴포넌트를 사용해 여러 개의 링크 카드를 그룹화하여 충분한 공간이 있을 때 나란히 표시합니다.
예시는 [“링크 카드 그룹화”](/ko/components/card-grids/#%EB%A7%81%ED%81%AC-%EC%B9%B4%EB%93%9C-%EA%B7%B8%EB%A3%B9%ED%99%94) 가이드를 참조하세요.
## `<LinkCard>` 속성 <a id="linkcard-속성"></a>

**구현:** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
`<LinkCard>` 컴포넌트는 다음 속성과 기타 [`<a>` 요소의 속성](https://developer.mozilla.org/ko/docs/Web/HTML/Element/a)도 허용합니다:
### `title` <a id="title"></a>

**필수**  

**타입:** `string`
표시할 링크 카드의 제목입니다.
### `href` <a id="href"></a>

**필수**  

**타입:** `string`
카드와 상호 작용할 때 연결할 URL입니다.
### `description` <a id="description"></a>

**타입:** `string`
제목 아래에 표시할 설명 (선택 사항)입니다.