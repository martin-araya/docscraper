---
title: Doğa Dostu Dokümanlar | Starlight
source_url: https://starlight.astro.build/tr/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:39.744514Z'
content_hash: ad6a377a16bb10c8dc50577c5d550ac8452dc8f75377c106e68656dd70a368bc
breadcrumbs: []
parent: null
order: 517
license: null
---

# Doğa Dostu Dokümanlar <a id="_top"></a>

Web endüstrisinin iklime etkisinin [%2](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) ila [%4 arasında küresel karbon emisyonu](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think)’na sahip olduğu tahmin ediliyor; kabaca havayolları endüstrisindeki emisyon oranında.
Bir websitesinin ekolojik etkisini hesaplamada çok fazla karmaşık etken var, ancak bu rehber dokümantasyon sitenizin çevresel ayakizini düşürmek için birkaç ipucu içerir.
İyi haber şu ki, Starlight’ı seçmek mükemmel bir başlangıç.
Bu site, Carbon Calculator web sitesine göre sayfa başına ziyarette 0.01 gr CO₂ üretimiyle [test edilmiş web sayfaları arasında %99 daha çevreci](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/).
## Sayfa Büyüklüğü <a id="sayfa-büyüklüğü"></a>

Bir web sayfası ne kadar veri transfer ederse, ihtiyaç duyacağı enerji o kadar yüksek olur.
Nisan 2023’te [HTTP Archive’daki veri](https://httparchive.org/reports/state-of-the-web)’ye göre orta büyüklükte web sayfası, kullanıcıdan 2,000 KB’tan daha fazla veri indirmeye ihtiyaç duydu.
Starlight, sayfaları mümkün olan en küçük boyutta oluşturur.
Örneğin, ilk ziyarette kullanıcı 50 KB’tan daha az sıkıştırılmış veriyi indirecektir - sadece HTTP Archive medyan değerinin %2.5’i kadar.
İyi bir ön belleğe alma stratejisi ile takip eden gezinmelerde 10 KB kadar küçük veri indirir.
### Görseller <a id="görseller"></a>

Starlight iyi bir temel sunmasına rağmen, dokümantasyon sayfalarına eklediğiniz görseller sayfa büyüklüğünü hızlıca artırabilir.
Starlight, Astro’nun [optimize edilmiş varlık desteği](https://docs.astro.build/en/guides/assets/) yardımıyla Markdown ve MDX dosyalarındaki yerel görselleri optimize etmek için kullanır.
### Arayüz Bileşenleri <a id="arayüz-bileşenleri"></a>

React ya da Vue gibi arayüz kütüphaneleri ile oluşturulmuş bileşenler, sayfaya büyük boyutta Javascript ekleyebilir.
[Astro Adaları](https://docs.astro.build/en/concepts/islands/) ile oluşturulmuş bileşenlerin **varsayılan olarak sıfır tarayıcı-tarafı Javascript** yüklemesi nedeniyle Starlight, Astro üzerine kurulmuştur.
### Ön Bellekleme <a id="ön-bellekleme"></a>

Ön bellekleme, halihazırda yüklenmiş verilerin tekrar kullanımı ve tarayıcının ne kadar süre bu veriyi tutacağını kontrol etmek için kullanılır.
İyi bir ön bellekleme stratejisi; kullanıcının yeni içeriği değiştikten sonra mümkün olan en kısa sürede almasını sağlar, fakat buna ek olarak içerik değişmediğinde tekrar tekrar aynı içeriği yüklemesini önler.
[`Cache-Control` HTTP header](https://csswizardry.com/2019/03/cache-control-for-civilians/), ön belleklemeyi yapılandırmanın sık kullanılan bir yoludur.
Starlight kullanarak, `/_astro/` dizini içindeki her şey için uzun ön bellekleme süresi ayarlayabilirsiniz.
Bu dizin CSS, Javascript ve diğer paketlenmiş dosyaları içerir ve güvenle sonsuza dek ön belleğe alınarak gereksiz indirmeleri azaltır:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

Ön belleklemenin nasıl yapılandırılacağı web sunucunuza bağlıdır. Örneğin; Vercel önbellekleme stratejisini herhangi bir yapılandırmaya gerek kalmadan uygularken, Netlify’da `public/_headers` altına [Netlify için özel header’lar](https://docs.netlify.com/routing/headers/) ile ayarlayabilirsiniz:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Güç tüketimi <a id="güç-tüketimi"></a>

Bir web sitesinin nasıl oluşturulduğu, web sitesinin kullanıcı cihazında ne kadar güç tüketeceğini etkiler.
En az Javascript kullanarak, Starlight kullanıcının telefon, tablet ve bilgisayarında yükleme ve sayfayı çizme sürecinde ihtiyaç duyulan enerjiyi düşürür.
Analitik takip scriptleri ya da gömülü video gibi ağır Javascript içeriklerini eklerken, bu özelliklerin sayfanızın güç tüketimini artıracağını aklınızda tutun.
Analitik takip script’ine ihtiyacınız varsa, [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/), ya da [Plausible](https://plausible.io/) gibi daha hafif seçenekleri göz önünde bulundurun.
Youtube ve Vimeo gibi gömülü videolar [kullanıcı etkileşimi ile videoyu yükleme](https://web.dev/iframe-lazy-loading/). yöntemiyle geliştirilebilir.
[`astro-embed`](https://www.npmjs.com/package/astro-embed) gibi paketler ortak hizmetler için yardımcı olabilir.
## Barındırma <a id="barındırma"></a>

Web sayfasının nerede barındırıldığı, dokümantasyon sitenizin ne kadar çevre dostu olduğu konusunda büyük etkisi vardır.
Veri merkezleri ve sunucu çiftlikleri büyük ekolojik etkiye sahip olabilir, yüksek elektrik tüketimi ve büyük oranda su kullanımı dahil.
Yenilenebilir enerji kullanan barındırma opsiyonunu seçmek, sitenizin daha az karbon emisyonuna neden olacağı anlamına gelir. [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) size bu konuda barındırma şirketleri bulmanıza yardımcı olacak bir araçtır.
## Karşılaştırmalar <a id="karşılaştırmalar"></a>

Diğer dokümantasyon çerçeveleri ile nasıl kıyaslandığını merak ediyor musun?
[Website Carbon Calculator](https://www.websitecarbon.com/) ile yapılan testlerle, farklı araçlarla oluşturulmuş benzer sayfaları karşılaştırın.
```mermaid
block-beta
columns 2
  h_0["<b>Çerçeve</b>"]
  h_1["<b>sayfa başına ziyarette CO₂</b>"]
  c_0_0["Starlight"]
  c_0_1["0.01gr"]
  c_1_0["VitePress"]
  c_1_1["0.05gr"]
  c_2_0["Docus"]
  c_2_1["0.05gr"]
  c_3_0["Sphinx"]
  c_3_1["0.07gr"]
  c_4_0["MkDocs"]
  c_4_1["0.10gr"]
  c_5_0["Nextra"]
  c_5_1["0.11gr"]
  c_6_0["docsify"]
  c_6_1["0.11gr"]
  c_7_0["Docusaurus"]
  c_7_1["0.24gr"]
  c_8_0["Read the Docs"]
  c_8_1["0.24gr"]
  c_9_0["GitBook"]
  c_9_1["0.71gr"]
```

| Çerçeve | sayfa başına ziyarette CO₂ |
|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0.01gr |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0.05gr |
| [Docus](https://www.websitecarbon.com/website/docus-dev-introduction-getting-started/) | 0.05gr |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0.07gr |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0.10gr |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0.11gr |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0.11gr |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0.24gr |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0.24gr |
| [GitBook](https://www.websitecarbon.com/website/docs-gitbook-com/) | 0.71gr |


14 Mayıs 2023 tarihli veriler. Güncel bilgileri görmek için linke tıkla.
## Diğer Kaynaklar <a id="diğer-kaynaklar"></a>

### Araçlar <a id="araçlar"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### Makaleler ve Konuşmalar <a id="makaleler-ve-konuşmalar"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg), Michelle Barker’ın konuşması
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), Michelle Barker’ın makalesi
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), Tom Greenwood’un konuşması
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), Benjamin Poulain and Simon Fraser’ın makalesi