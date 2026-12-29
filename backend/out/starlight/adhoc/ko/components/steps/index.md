---
title: 단계 | Starlight
source_url: https://starlight.astro.build/ko/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:25.559003Z'
content_hash: b3301f877a693386d87f4282768e97b6d78b3f2321fe9038cdbd20e1c001624b
breadcrumbs: []
parent: null
order: 359
license: null
---

# 단계 <a id="_top"></a>

번호가 매겨진 작업 목록에 스타일을 지정하여 단계별 가이드를 만들려면 `<Steps>` 컴포넌트를 사용하세요.
*미리보기*

1. 새 Starlight 프로젝트를 만듭니다:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. 첫 번째 문서 페이지를 작성합니다.

## 가져오기 <a id="가져오기"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## 사용 <a id="사용"></a>

`<Steps>` 컴포넌트를 사용하여 번호가 매겨진 작업 목록의 스타일을 지정합니다.
이는 각 단계를 명확하게 강조해야 하는 보다 복잡한 단계별 가이드에 유용합니다.
표준 Markdown 정렬 목록을 `<Steps>`로 묶습니다.
모든 일반적인 Markdown 구문은 `<Steps>` 내에서 적용 가능합니다.
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. 컴포넌트를 MDX 파일로 가져옵니다.
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. 순서가 매겨진 목록 항목을 `<Steps>`로 묶습니다.
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. 컴포넌트를 MDX 파일로 가져옵니다.
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. 순서가 매겨진 목록 항목을 `<Steps>`로 묶습니다.
{% /steps %}
```
*미리보기*

1. 컴포넌트를 MDX 파일로 가져옵니다.

```js
import { Steps } from '@astrojs/starlight/components';
```
2. 순서가 매겨진 목록 항목을 `<Steps>`로 묶습니다.

## `<Steps>` 속성 <a id="steps-속성"></a>

**구현:** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
`<Steps>` 컴포넌트는 어떤 속성도 허용하지 않습니다.