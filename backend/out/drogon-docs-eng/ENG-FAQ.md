---
title: FAQ
source_url: https://drogonframework.github.io/drogon-docs/#/ENG/ENG-FAQ
tech: drogon
version: eng
scraped_at: '2026-12-07T16:03:17.977748Z'
content_hash: ed6120dbd6ccc27a893a1e8beefcf72612327cdd3d1567c22146f07a0f9bf524
breadcrumbs: []
parent: null
order: 28
license: null
---

# FAQ <a id="faq"></a>

This is a list of commonly asked questions and the answers, with some extended explanation.
## What's drogon's threading model and best practices? <a id="what39s-drogon39s-threading-model-and-best-practices"></a>

Drogon runs on a thread pool where the HTTP server threads as well as DB threads are created when `app().run()` is called. It is a sequential task based system. Thus it is recommended to always use the asynchronous APIs or coroutines when possible. See [Understanding drogon's threading model](#/ENG/ENG-FAQ-1-Understanding-drogon-threading-model) for detail.
![](/drogon-docs/ENG/images/drogon-white17.jpg)
