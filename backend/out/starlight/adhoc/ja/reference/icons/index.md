---
title: アイコン | Starlight
source_url: https://starlight.astro.build/ja/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:03.103729Z'
content_hash: c753464ee20a4512ae1937e952c55cb75b3889be28eaf7dfa29de8ad93cf0b36
breadcrumbs: []
parent: null
order: 341
license: null
---

# アイコン <a id="_top"></a>

Starlightには、`<Icon>`コンポーネントを使用してコンテンツに表示できる、組み込みのアイコンセットが用意されています。
## アイコンの使用 <a id="アイコンの使用"></a>

アイコンは[`<Icon>`](/ja/components/icons/)コンポーネントを使用して表示できます。また、[カード](/ja/components/cards/)や[ヒーローアクション](/ja/reference/frontmatter/#hero)の設定など、他のコンポーネントでもよく使用されます。
## `StarlightIcon` 型 <a id="starlighticon-型"></a>

TypeScriptの`StarlightIcon`型を使用して、[Starlightの組み込みアイコン](#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前を参照できます。
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## すべてのアイコン <a id="すべてのアイコン"></a>

利用可能なすべてのアイコンとその関連名が以下にリストされています。アイコンをクリックすると、その名前がクリップボードにコピーされます。