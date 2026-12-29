---
title: Causal profiling with Coz
source_url: https://drogonframework.github.io/drogon-docs/#/ENG/ENG-15-Coz
tech: drogon
version: eng
scraped_at: '2026-12-07T16:03:17.759087Z'
content_hash: 27de5c5525d63d8b65824c848ae12046b02596ad546a78cc36e09567c2e6726a
breadcrumbs: []
parent: null
order: 23
license: null
---

## Causal profiling with Coz <a id="causal-profiling-with-coz"></a>

With Coz you can profile two things:
- throughput
- latency

If you want to profile throughput of your application, you should switch on the `COZ_PROFILING` cmake option and include debug information in your executable with `Debug` or `RelWithDebInfo` release modes in cmake. Doing so will include coz progress points when serving a request. Profiling latency is currently not supported in whole application scope, but can still be done in user code.
When you're done compiling you application with progress points included. You need to run the executable with the coz profiler, for example `` coz run --- [path to your executable] ``.
Lastly, the application needs to be stressed, for best results you need to stress all code paths and run the profile for a good amount of time, 15+ min.
The final profile will be a `profile.coz` file created in the current working directory. To view results, open the profile in the official [viewer](https://plasma-umass.org/coz/), or you could run a local copy from the official [git repo](https://github.com/plasma-umass/coz).
Coz also supports scoping source files included for the profile with `` --source-scope <pattern> `` or `` -s <pattern> `` among other things, that should prove useful.
For more information checkout:
- `` coz run --help ``
- [Git repo](https://github.com/plasma-umass/coz)
- [Coz whitepaper](https://arxiv.org/pdf/1608.03676v1.pdf)

# Next: [Brotli compression](#/ENG/ENG-16-Brotli) <a id="next-brotli-compression"></a>

![](/drogon-docs/ENG/images/drogon-white17.jpg)
