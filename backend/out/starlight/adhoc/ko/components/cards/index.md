---
title: 카드 | Starlight
source_url: https://starlight.astro.build/ko/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:35.489858Z'
content_hash: 586161d1740ed4d0b2a8b8316a577db744c5d4b0e3f57eed29c009a53e2ec7d9
breadcrumbs: []
parent: null
order: 353
license: null
---

# 카드 <a id="_top"></a>

Starlight의 스타일과 일치하는 상자에 콘텐츠를 표시하려면 `<Card>` 컴포넌트를 사용합니다.
*미리보기*

달
이오, 유로파, 가니메데
## 가져오기 <a id="가져오기"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## 사용 <a id="사용"></a>

`<Card>` 컴포넌트를 사용하여 카드를 표시하고 카드의 [`title`](#title)을 입력합니다.
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="확인하세요">강조하고 싶은 흥미로운 콘텐츠.</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="확인하세요" %}강조하고 싶은 흥미로운 콘텐츠.{% /card %}
```
*미리보기*

확인하세요
강조하고 싶은 흥미로운 콘텐츠.
### 카드에 아이콘 추가 <a id="카드에-아이콘-추가"></a>

[Starlight 내장 아이콘 중 하나](/ko/reference/icons/#%EB%AA%A8%EB%93%A0-%EC%95%84%EC%9D%B4%EC%BD%98)의 이름으로 설정된 [`icon`](#icon) 속성을 사용하여 카드에 아이콘을 포함하세요.
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="별" icon="star">  시리우스, 베가, 베텔게우스</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="별" icon="star" %}시리우스, 베가, 베텔게우스{% /card %}
```
*미리보기*

별
시리우스, 베가, 베텔게우스
### 카드 그룹화 <a id="카드-그룹화"></a>

[`<CardGrid>`](/ko/components/card-grids/) 컴포넌트를 사용해 카드를 그룹화하여 공간이 충분할 때 여러 카드를 나란히 표시합니다.
예시는 [“카드 그룹화”](/ko/components/card-grids/#%EC%B9%B4%EB%93%9C-%EA%B7%B8%EB%A3%B9%ED%99%94) 가이드를 참조하세요.
## `<Card>` 속성 <a id="card-속성"></a>

**구현:** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
`<Card>` 컴포넌트는 다음과 같은 속성을 허용합니다:
### `title` <a id="title"></a>

**필수**  

**타입:** `string`
표시할 카드의 제목입니다.
### `icon` <a id="icon"></a>

**타입:** `string`
카드에는 [Starlight 내장 아이콘 중 하나](/ko/reference/icons/#%EB%AA%A8%EB%93%A0-%EC%95%84%EC%9D%B4%EC%BD%98)의 이름으로 설정된 `icon` 속성을 포함할 수 있습니다.