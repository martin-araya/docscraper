---
title: 친환경 문서 | Starlight
source_url: https://starlight.astro.build/ko/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:40.525611Z'
content_hash: f4e8bddd228091de2f38a633838dcc0a0eeda19d376b0ed7ee1bdaf88b5768df
breadcrumbs: []
parent: null
order: 362
license: null
---

# 친환경 문서 <a id="_top"></a>

웹 산업이 기후에 미치는 영향에 대한 추정치는 전 세계 탄소 배출량의 [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) ~ [4%](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think) 범위이며, 이는 항공 산업의 배출량과 비슷합니다.
웹 사이트의 생태학적 영향을 계산하기 위한 여러 복잡한 요소가 존재하지만, 이 가이드는 문서 사이트의 환경적 영향을 줄이기 위한 몇 가지 팁을 포함합니다.
좋은 소식은 Starlight를 선택하는 것이 좋은 시작이라는 것입니다.
Website Carbon Calculator에 따르면 이 사이트는 [테스트된 웹페이지의 98%보다 깨끗하며](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) 페이지 방문당 0.01g의 CO₂를 배출합니다.
## 페이지 크기 <a id="페이지-크기"></a>

웹페이지가 전송하는 데이터가 많을수록 더 많은 에너지 자원이 필요합니다.
2023년 4월, [HTTP Archive의 데이터](https://httparchive.org/reports/state-of-the-web)에 따르면 웹페이지 중앙값은 2,000KB 이상을 다운로드해야 했습니다.
Starlight는 최대한 가벼운 페이지를 구축합니다.
예를 들어, 사용자는 첫 방문 시 50KB 미만의 압축 데이터를 다운로드하게 됩니다. 이는 HTTP Archive 중앙값의 2.5%에 불과합니다.
좋은 캐싱 전략을 사용하면 후속 탐색에서 10KB 정도만 다운로드할 수 있습니다.
### 이미지 <a id="이미지"></a>

Starlight는 좋은 기준을 제공하지만 문서 페이지에 이미지를 추가하면 페이지의 크기가 빠르게 증가할 수 있습니다.
Starlight는 Astro의 [최적화된 자산 지원](https://docs.astro.build/ko/guides/images/)을 사용하여 Markdown 및 MDX 파일에서 추가한 로컬 이미지를 최적화합니다.
### UI 컴포넌트 <a id="ui-컴포넌트"></a>

React 또는 Vue와 같은 UI 프레임워크로 구축된 컴포넌트는 페이지에 많은 양의 JavaScript를 추가합니다.
Starlight는 Astro 기반으로 구축되었고, Astro 자체 컴포넌트는 [Astro 아일랜드](https://docs.astro.build/ko/concepts/islands/) 덕분에 **기본적으로 클라이언트 측 JavaScript가 전혀 로드되지 않습니다**.
### 캐싱 <a id="캐싱"></a>

캐싱은 브라우저가 이미 다운로드한 데이터를 저장하고 재사용하는 기간을 제어하는 ​​데 사용됩니다.
좋은 캐싱 전략은 콘텐츠가 변경될 때 새 콘텐츠를 최대한 빨리 얻을 수 있도록 하며, 변경되지 않은 동일한 콘텐츠를 무의미하게 반복해서 다운로드하는 것을 방지합니다.
캐싱을 구성하는 가장 일반적인 방법은 [`Cache-Control` HTTP 헤더](https://csswizardry.com/2019/03/cache-control-for-civilians/)를 사용하는 것입니다.
Starlight를 사용할 때 `/_astro/` 디렉터리의 모든 항목에 대해 긴 캐시 시간을 설정할 수 있습니다.
이 디렉터리에는 불필요한 다운로드를 줄여 영원히 안전하게 캐시할 수 있는 CSS, JavaScript 및 기타 번들 자산이 포함되어 있습니다.
```plaintext
Cache-Control: public, max-age=604800, immutable
```

캐싱을 구성하는 방법은 웹 호스트에 따라 다릅니다. 예를 들어 Vercel은 구성 없이 이 캐싱 전략을 적용하는 반면, 프로젝트에 `public/_headers` 파일을 추가하여 [Netlify용 사용자 정의 헤더](https://docs.netlify.com/routing/headers/)를 설정할 수 있습니다.
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## 전력 소비 <a id="전력-소비"></a>

웹 페이지가 구축되는 방식은 사용자 장치를 실행하는 데 필요한 전력에 영향을 미칠 수 있습니다. Starlight는 최소한의 JavaScript를 사용하여 사용자의 휴대폰, 태블릿 또는 컴퓨터가 페이지를 로드하고 렌더링하는 데 필요한 전력을 감소시킵니다.
분석 추적 스크립트나 동영상 삽입과 같은 JavaScript 중심 콘텐츠를 추가할 때 페이지의 전력 사용량이 증가할 수 있으므로 주의하세요.
분석이 필요한 경우 [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/) 또는 [Plausible](https://plausible.io/)과 같은 가벼운 옵션을 선택하는 것이 좋습니다.
YouTube 및 Vimeo와 같은 동영상 삽입은 [상호 작용 시 동영상 로드](https://web.dev/iframe-lazy-loading/)를 통해 개선될 수 있습니다.
[`astro-embed`](https://www.npmjs.com/package/astro-embed)와 같은 패키지는 일반적인 서비스에 도움이 될 수 있습니다.
## 호스팅 <a id="호스팅"></a>

웹 페이지가 호스팅되는 위치는 문서 사이트가 얼마나 친환경적인지에 큰 영향을 미칠 수 있습니다.
데이터 센터와 서버 팜은 높은 전력 소비와 물의 집중적 사용 등으로 인해 생태학적으로 큰 영향을 미칠 수 있습니다.
재생 가능 에너지를 사용하는 호스트를 선택하면 사이트의 탄소 배출량이 줄어듭니다. [Green Web Directory](https://www.thegreenwebfoundation.org/directory/)는 호스팅 회사를 찾는 데 도움이 되는 도구 중 하나입니다.
## 비교 <a id="비교"></a>

다른 문서 프레임워크와 어떻게 비교되는지 궁금하십니까?
[Website Carbon Calculator](https://www.websitecarbon.com/)를 사용한 이러한 테스트는 서로 다른 도구로 작성된 유사한 페이지를 비교합니다.
```mermaid
block-beta
columns 3
  h_0["<b>프레임워크</b>"]
  h_1["<b>페이지 방문당 CO₂</b>"]
  h_2["<b>등급</b>"]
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

| 프레임워크 | 페이지 방문당 CO₂ | 등급 |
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


2026년 4월 21일에 수집된 데이터입니다. 최신 수치를 보려면 링크를 클릭하세요.
## 더 많은 자료 <a id="더-많은-자료"></a>

### 도구 <a id="도구"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### 기사 및 강연 <a id="기사-및-강연"></a>

- [“더 친환경적인 웹 구축”](https://youtu.be/EfPoOt7T5lg), Michelle Barker의 강연
- [“조직 내의 지속 가능한 웹 개발 전략”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), Michelle Barker의 기사
- [“모두를 위한 지속 가능한 웹”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), Tom Greenwood의 강연
- [“웹 콘텐츠가 전력 사용량에 미치는 영향”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), Benjamin Poulain 및 Simon Fraser의 기사