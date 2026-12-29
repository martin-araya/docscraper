---
title: 环保文档 | Starlight
source_url: https://starlight.astro.build/zh-cn/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:39.050277Z'
content_hash: aa7046b3371750dd7a2d691de41b14ae1ed48b75fd45395bce0a07060f1aa12a
breadcrumbs: []
parent: null
order: 589
license: null
---

# 环保文档 <a id="_top"></a>

网络行业对气候影响的估计范围从[2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/)到[全球碳排放量的4%](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think)，大致相当于航空业的排放量。
计算网站生态影响的因素很多，但本指南包含了一些减少文档站点环境足迹的技巧。
好消息是，选择 Starlight 是一个很好的开始。
根据网站碳计算器的数据，本站点[比 98% 的网页更环保](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/)，每个页面访问产生 0.01g 的 CO₂。
## 页面大小 <a id="页面大小"></a>

网页传输的数据越多，它所需的能源资源就越多。
根据[来自 HTTP 存档的数据](https://httparchive.org/reports/state-of-the-web)，2023 年 4 月，中位数网页需要用户下载超过 2,000 KB。
Starlight 构建的页面尽可能轻量。
例如，在第一次访问时，用户将下载少于 50 KB 的压缩数据，仅为 HTTP 存档中位数的 2.5%。
通过良好的缓存策略，后续导航可以下载少至 10 KB。
### 图片 <a id="图片"></a>

虽然 Starlight 提供了一个很好的基线，但是你添加到文档页面的图片可能会快速增加页面的大小。
Starlight 使用 Astro 的 [优化的资源支持](https://docs.astro.build/zh-cn/guides/images/) 来优化 Markdown 和 MDX 文件中的本地图片。
### UI 组件 <a id="ui-组件"></a>

使用 React 或 Vue 等 UI 框架构建的组件可以轻松地向页面添加大量 JavaScript。
因为 Starlight 是基于 Astro 构建的，所以这样的组件默认情况下不会加载**任何客户端 JavaScript**，这要归功于 [Astro 岛屿](https://docs.astro.build/zh-cn/concepts/islands/)。
### 缓存 <a id="缓存"></a>

缓存用于控制浏览器存储和重用已下载数据的时间。
良好的缓存策略确保用户在内容更改时尽快获得新内容，但也避免了在内容未更改时反复下载相同的内容。
最常见的配置缓存的方法是使用 [`Cache-Control` HTTP header](https://csswizardry.com/2019/03/cache-control-for-civilians/)。
使用 Starlight 时，你可以为 `/_astro/` 目录中的所有内容设置长时间缓存。
该目录包含可以安全永久缓存的 CSS、JavaScript 和其他捆绑的资源，从而减少不必要的下载：
```plaintext
Cache-Control: public, max-age=604800, immutable
```

如何配置缓存取决于你的 Web 主机。例如，Vercel 会自动为你应用这种缓存策略，而 Netlify 可以通过在项目中添加 `public/_headers` 文件来[为 Netlify 设置自定义 headers](https://docs.netlify.com/routing/headers/)：
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## 功耗 <a id="功耗"></a>

网页的制作方式会影响其在用户设备上的运行功率。
通过使用最少的 JavaScript，Starlight 减少了用户手机、平板电脑或电脑加载和呈现网页所需的处理能力。
当添加诸如分析跟踪脚本或 JavaScript 重型内容（如视频嵌入）之类的功能时，请注意这些功能会增加页面的功耗。
如果你需要分析，请考虑选择像 [Cabin](https://withcabin.com/)、[Fathom](https://usefathom.com/) 或 [Plausible](https://plausible.io/) 这样的轻量级选项。
等待[用户交互时加载视频](https://web.dev/iframe-lazy-loading/)可以改善 YouTube 和 Vimeo 视频等嵌入。
[`astro-embed`](https://www.npmjs.com/package/astro-embed) 等包可以帮助常见的服务。
## 托管 <a id="托管"></a>

网页托管在哪里会对你的文档站点的环保程度产生很大的影响。
数据中心和服务器农场可能会对环境产生很大的影响，包括高耗电量和大量使用水资源。
选择使用可再生能源的主机将意味着你的站点的碳排放量更低。[绿色网络目录](https://www.thegreenwebfoundation.org/directory/)是一个可以帮助你找到主机公司的工具。
## 比较 <a id="比较"></a>

好奇和其他文档框架相比如何？
这些使用 [Website Carbon Calculator](https://www.websitecarbon.com/) 进行的测试比较了使用不同工具构建的类似页面。
```mermaid
block-beta
columns 3
  h_0["<b>框架</b>"]
  h_1["<b>每页访问量产生的 CO₂</b>"]
  h_2["<b>评级</b>"]
  c_0_0["Starlight"]
  c_0_1["0.01g"]
  c_0_2["A+"]
  c_1_0["VitePress"]
  c_1_1["0.04g"]
  c_1_2["A+"]
  c_2_0["Read the Docs"]
  c_2_1["0.04g"]
  c_2_2["A"]
  c_3_0["docsify"]
  c_3_1["0.04g"]
  c_3_2["A"]
  c_4_0["Sphinx"]
  c_4_1["0.04g"]
  c_4_2["A"]
  c_5_0["mdBook"]
  c_5_1["0.05g"]
  c_5_2["A"]
  c_6_0["Vocs"]
  c_6_1["0.05g"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0.08g"]
  c_7_2["A"]
  c_8_0["Fumadocs"]
  c_8_1["0.09g"]
  c_8_2["B"]
  c_9_0["Docusaurus"]
  c_9_1["0.09g"]
  c_9_2["B"]
  c_10_0["Nextra"]
  c_10_1["0.10g"]
  c_10_2["B"]
  c_11_0["Docus"]
  c_11_1["0.11g"]
  c_11_2["B"]
  c_12_0["GitBook"]
  c_12_1["0.44g"]
  c_12_2["F"]
  c_13_0["Mintlify"]
  c_13_1["0.73g"]
  c_13_2["F"]
```

| 框架 | 每页访问量产生的 CO₂ | 评级 |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0.01g | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0.04g | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0.04g | A |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0.04g | A |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0.04g | A |
| [mdBook](https://www.websitecarbon.com/website/rust-lang-github-io-mdbook/) | 0.05g | A |
| [Vocs](https://www.websitecarbon.com/website/vocs-dev-docs/) | 0.05g | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0.08g | A |
| [Fumadocs](https://www.websitecarbon.com/website/fumadocs-dev-docs-ui/) | 0.09g | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0.09g | B |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0.10g | B |
| [Docus](https://www.websitecarbon.com/website/docus-dev-en-getting-started-project-structure/) | 0.11g | B |
| [GitBook](https://www.websitecarbon.com/website/gitbook-com-docs/) | 0.44g | F |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 0.73g | F |


数据收集于 2026年4月21日。点击链接查看最新数据。
## 更多资源 <a id="更多资源"></a>

### 工具 <a id="工具"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### 文章和演讲 <a id="文章和演讲"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg)，Michelle Barker 的演讲
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/)，Michelle Barker 的文章
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/)，Tom Greenwood 的演讲
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/)，Benjamin Poulain 和 Simon Fraser 的文章