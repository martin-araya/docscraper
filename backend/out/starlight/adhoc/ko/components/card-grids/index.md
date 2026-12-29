---
title: 카드 그리드 | Starlight
source_url: https://starlight.astro.build/ko/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:35.376354Z'
content_hash: ce281713720acccba0d1cec62c7bf3dbea7212242691495bebfc7443a400ed00
breadcrumbs: []
parent: null
order: 352
license: null
---

# 카드 그리드 <a id="_top"></a>

여러 개의 [`<Card>`](/ko/components/cards/) 또는 [`<LinkCard>`](/ko/components/link-cards/) 컴포넌트를 그리드에 래핑하려면 `<CardGrid>` 컴포넌트를 사용합니다.
*미리보기*

별
시리우스, 베가, 베텔게우스
달
이오, 유로파, 가니메데
## 가져오기 <a id="가져오기"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## 사용 <a id="사용"></a>

### 카드 그룹화 <a id="카드-그룹화"></a>

충분한 공간이 있을 때 여러 개의 [`<Card>`](/ko/components/cards/) 컴포넌트를 `<CardGrid>` 컴포넌트로 그룹화하여 나란히 표시합니다.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="확인하세요" icon="open-book">    강조하고 싶은 흥미로운 콘텐츠.  </Card>  <Card title="기타 기능" icon="information">    공유하고 싶은 추가 정보.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="확인하세요" icon="open-book" %}강조하고 싶은 흥미로운 콘텐츠.{% /card %}
{% card title="기타 기능" icon="information" %}공유하고 싶은 추가 정보.{% /card %}{% /cardgrid %}
```
*미리보기*

확인하세요
강조하고 싶은 흥미로운 콘텐츠.
기타 기능
공유하고 싶은 추가 정보.
### 링크 카드 그룹화 <a id="링크-카드-그룹화"></a>

충분한 공간이 있을 때 여러 개의 [`<LinkCard>`](/ko/components/link-cards/) 컴포넌트를 `<CardGrid>` 컴포넌트를 사용하여 그룹화하여 나란히 표시합니다.
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard    title="Markdown으로 콘텐츠 작성"    href="/ko/guides/authoring-content/"  />  <LinkCard title="컴포넌트" href="/ko/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard title="Markdown으로 콘텐츠 작성" href="/ko/guides/authoring-content/" /%}
{% linkcard title="컴포넌트" href="/ko/components/using-components/" /%}{% /cardgrid %}
```
*미리보기*
[Markdown으로 콘텐츠 작성](/ko/guides/authoring-content/)
[컴포넌트](/ko/components/using-components/)

### 카드를 엇갈리게 배치 <a id="카드를-엇갈리게-배치"></a>

그리드의 두 번째 열을 수직으로 이동하여 시각적 흥미를 더하려면 `<CardGrid>` 컴포넌트에 [`stagger`](#stagger) 속성을 추가합니다.
이 속성은 홈 페이지에서 프로젝트의 주요 기능을 표시하는 데 유용합니다.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="확인하세요" icon="open-book">    강조하고 싶은 흥미로운 콘텐츠.  </Card>  <Card title="기타 기능" icon="information">    공유하고 싶은 추가 정보.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="확인하세요" icon="open-book" %}강조하고 싶은 흥미로운 콘텐츠.{% /card %}
{% card title="기타 기능" icon="information" %}공유하고 싶은 추가 정보.{% /card %}{% /cardgrid %}
```
*미리보기*

확인하세요
강조하고 싶은 흥미로운 콘텐츠.
기타 기능
공유하고 싶은 추가 정보.
## `<CardGrid>` 속성 <a id="cardgrid-속성"></a>

**구현:** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
`<CardGrid>` 컴포넌트는 다음과 같은 속성을 허용합니다:
### `stagger` <a id="stagger"></a>

**타입:** `boolean`
그리드에 카드를 엇갈리게 배치할지 여부를 정의합니다.