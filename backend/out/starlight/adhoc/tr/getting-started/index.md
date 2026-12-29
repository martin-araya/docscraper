---
title: Başlarken | Starlight
source_url: https://starlight.astro.build/tr/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:38.056091Z'
content_hash: 6e3e3b4e790be2017d90ca0fa35a2d78fae9c42dfa0c6f0848513e6a4f5d52f4
breadcrumbs: []
parent: null
order: 518
license: null
---

# Başlarken <a id="_top"></a>

Starlight, [Astro](https://astro.build) çerçevesi üstüne kurulmuş çok özellikli bir dokümantasyon temasıdır.
Bu rehber, yeni projeye başlamanda yardımcı olacak.
Mevcut Astro projesine Starlight eklemek için [elle kurulum talimatlarını](/tr/manual-setup/) incele.
## Hızlı Başlangıç <a id="hızlı-başlangıç"></a>

### Yeni Proje Oluşturma <a id="yeni-proje-oluşturma"></a>

Aşağıdaki komutu terminalinde çalıştırarak yeni bir Astro + Starlight projesi oluştur:
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight
```

Bu, siten için yapılandırmalar ve tüm gerekli dosyalarla birlikte yeni bir [proje dizini](/tr/guides/project-structure/) oluşturacaktır.
### Geliştirme sunucusunu başlat <a id="geliştirme-sunucusunu-başlat"></a>

[Astro’nun geliştirme sunucusu](https://docs.astro.build/en/reference/cli-reference/#astro-dev) lokalinizde çalışırken, çalışmanızı önizlemeye ve otomatik olarak tarayıcınızın değişiklik yaptığınızda yenilenmesine olanak tanır.
Geliştirme sunucusunu başlatmak için aşağıdaki komutu proje dizininizde çalıştırın:
<!-- tab: npm -->

```sh
npm run dev
```
<!-- tab: pnpm -->

```sh
pnpm dev
```
<!-- tab: Yarn -->

```sh
yarn dev
```

Bu, terminalinizde lokal önizleme bağlantılı bir mesaj gösterecektir.
Sitenizi tarayıcıda görüntülemek için bu bağlantıyı açın.
### İçerik Ekle <a id="i̇çerik-ekle"></a>

Starlight, yeni bir içerik eklemen ya da var olan dosyalarını getirmen için hazır!
`src/content/docs/` dizini içerisinde yeni Markdown dosyaları oluşturarak yeni sayfalar ekleyin.
Dosya bazlı gezinim ve MDX ile Markdoc dosya desteği hakkında daha fazlası için [“Sayfalar”](/tr/guides/pages/) rehberini okuyun.
### Sonraki Adımlar <a id="sonraki-adımlar"></a>

- **Yapılandır:** [“Starlight’ı özelleştirmek”](/tr/guides/customization/) rehberinde ortak ayarlar hakkında öğren.
- **Gezinme:** [“Kenar Çubuğu Gezinimi”](/tr/guides/sidebar/) rehberi ile kenar çubuğunu ayarla.
- **Bileşenler:** [“Bileşenler”](/tr/components/using-components/) rehberinde hazır yapılmış kartlar, tablar ve daha fazlasını keşfet.
- **Yayına al:** Astro dokümantayonu içerisindeki [“Siteni yayına al”](https://docs.astro.build/en/guides/deploy/) rehberi ile çalışmanı yayınla.

## Starlight’ı Güncelleme <a id="starlightı-güncelleme"></a>

Starlight bir Astro entegrasyonudur. Bunu ve diğer Astro paketlerini, terminalinde aşağıdaki komutu çalıştırarak güncelleyebilirsin:
<!-- tab: npm -->

```sh
npx @astrojs/upgrade
```
<!-- tab: pnpm -->

```sh
pnpm dlx @astrojs/upgrade
```
<!-- tab: Yarn -->

```sh
yarn dlx @astrojs/upgrade
```

[Starlight Değişim Günlüğü](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md)’nde her yayın içindeki değişikliklerin tümünü listeleyebilirsin.
## Starlight’ta Sorun Giderme <a id="starlightta-sorun-giderme"></a>

Starlight [Proje Yapılandırması](/tr/reference/configuration/) ve [Benzersiz Sayfa Ön-bölüm Yapılandırması](/tr/reference/frontmatter/) bilgileri, bu sitenin referanslar bölümünde mevcuttur. Bu sayfalardan, Starlight siteni doğru yapılandırdığından ve sitenin düzgün çalıştığından emin olmak için kullanabilirsin.
İçerik eklemede ve Starlight siteni özelleştirmene yardımcı olmak için kenar çubuğundaki rehber listesine göz at.
Aradığın cevap dokümantasyonda yoksa, tüm Astro dokümantasyonu için lütfen [Astro Dokümantasyonu](https://docs.astro.build)’nu ziyaret et. Starlight teması altında Astro’nun genel olarak nasıl çalıştığıyla sorun yanıtlanmış olabilir.
Ayrıca, [GitHub üzerindeki Starlight sorunları](https://github.com/withastro/starlight/issues)’nı kontrol edebilir, aktif ve dost canlısı topluluğumuzdan [Astro Discord](https://astro.build/chat/) üzerinden yardım isteyebilirsin! Sorularını `#support` forumunda “starlight” etiketi ile sorabilir, ya da özel `#starlight` kanalımızı mevcut geliştirmeler ve daha fazlası için ziyaret edebilirsin!