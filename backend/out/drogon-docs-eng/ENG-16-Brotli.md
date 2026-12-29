---
title: Brotli Info
source_url: https://drogonframework.github.io/drogon-docs/#/ENG/ENG-16-Brotli
tech: drogon
version: eng
scraped_at: '2026-12-07T16:03:17.845089Z'
content_hash: 8009c7b618216a3088b10e5be763df96c4ee9d25ca97b50563feae36bac07ba6
breadcrumbs: []
parent: null
order: 24
license: null
---

## Brotli Info <a id="brotli-info"></a>

Drogon supports out of the box brotli statically compressed files if it finds next to asset the corresponding brotli compressed asset.
So for instance, Drogon will search `/path/to/asset.js.br` for the request `/path/to/asset.js`.
It does so by setting `br_static` to `true` by default in `config.json` file.
if you want to dynamically compress with brotli you'll have to set `use_brotli` to `true` in `config.json`.
Users who don't intend to use brotli static, might want to get rid of brotli extra 'sibling check'
by setting `br_static` to `false` in `config.json`.
# Next: [Coroutines](#/ENG/ENG-17-Coroutines) <a id="next-coroutines"></a>

![](/drogon-docs/ENG/images/drogon-white17.jpg)
