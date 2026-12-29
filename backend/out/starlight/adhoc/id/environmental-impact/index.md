---
title: Dokumentasi yang ramah lingkungan | Starlight
source_url: https://starlight.astro.build/id/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:18.162171Z'
content_hash: 02a4d46b878227cdd1ca97d89a1c42cb105d92a225b3dd2edbb8bd3538778347
breadcrumbs: []
parent: null
order: 254
license: null
---

# Dokumentasi yang ramah lingkungan <a id="_top"></a>

Estimasi dampak dari industri web terhadap iklim berkisar antara [2%](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/) hingga [4% dari emisi karbon global ](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think), kira-kira setara dengan emisi industri penerbangan. Ada banyak faktor kompleks dalam menghitung dampak ekologis sebuah website, namun panduan ini mencakup beberapa tips untuk mengurangi jejak lingkungan dari website dokumentasi Anda.
Berita baiknya adalah, memilih Starlight adalah awal yang baik. Menurut Website Carbon Calculator, website ini [lebih bersih daripada 99% website-website yang telah diuji](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/), menghasilkan 0,01g CO₂ per kunjungan halaman.
## Berat halaman <a id="berat-halaman"></a>

Semakin banyak data yang ditransfer oleh sebuah halaman web, semakin banyak sumber daya energi yang diperlukan.
Pada bulan April 2023, nilai median dari banyaknya data yang harus di-*download* user ketika mengakses sebuah halaman website adalah lebih dari 2.000 KB berdasarkan [data dari HTTP Archive](https://httparchive.org/reports/state-of-the-web).
Starlight membangun halaman-halaman yang seringan mungkin. Sebagai contoh, pada kunjungan pertama, pengguna hanya perlu mengunduh kurang dari 50 KB data yang telah dikompresi — hanya 2,5% dari nilai median HTTP Archive. Dengan strategi caching yang baik, kunjungan selanjutnya dapat mengunduh hanya sekitar 10 KB.
### Gambar <a id="gambar"></a>

Meskipun Starlight memberikan basis yang baik, gambar yang Anda tambahkan ke halaman dokumentasi Anda dapat dengan cepat meningkatkan berat halaman Anda.
Starlight menggunakan [dukungan aset yang dioptimalkan](https://docs.astro.build/en/guides/assets/) dari Astro untuk mengoptimalkan gambar lokal dalam file Markdown dan MDX Anda.
### Komponen UI <a id="komponen-ui"></a>

Komponen yang dibangun dengan *UI frameworks* seperti React atau Vue dapat dengan mudah menambahkan banyak JavaScript ke halaman.
Karena Starlight dibangun di atas Astro, komponen seperti ini secara default tidak memuat JavaScript di sisi klien berkat [Astro Islands](https://docs.astro.build/en/concepts/islands/).
### Caching <a id="caching"></a>

*Caching* digunakan untuk mengontrol berapa lama browser menyimpan dan menggunakan kembali data yang telah diunduh sebelumnya.
Strategi caching yang baik memastikan bahwa pengguna mendapatkan konten baru sesegera mungkin ketika ada perubahan, tetapi juga menghindari pengunduhan yang tidak perlu dari konten yang sama berulang kali ketika konten tersebut tidak mengalami perubahan.
Cara paling umum untuk mengonfigurasi caching adalah dengan menggunakan [`Cache-Control` HTTP header](https://csswizardry.com/2019/03/cache-control-for-civilians/).
Ketika menggunakan Starlight, Anda dapat mengatur waktu *cache* yang lama untuk semua yang ada di direktori /\_astro/.
Direktori ini berisi CSS, JavaScript, dan aset lainnya yang dapat di-cache secara permanen, mengurangi pengunduhan yang tidak perlu:
```plaintext
Cache-Control: public, max-age=604800, immutable
```

Cara mengkonfigurasi caching tergantung pada penyedia hosting website Anda. Misalnya, Vercel menerapkan strategi caching ini untuk Anda tanpa ada konfigurasi yang diperlukan, sementara Anda dapat mengatur [header kustom untuk Netlify](https://docs.netlify.com/routing/headers/) dengan menambahkan file `public/_headers` ke proyek Anda:
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## Konsumsi daya <a id="konsumsi-daya"></a>

Cara sebuah halaman web dibangun dapat mempengaruhi besarnya daya yang dibutuhkan untuk menjalankannya di perangkat pengguna.
Dengan menggunakan JavaScript yang minimal, Starlight mengurangi jumlah daya pemrosesan yang dibutuhkan oleh telepon, tablet, atau komputer pengguna untuk memuat dan merender halaman.
Perhatikan saat menambahkan fitur seperti skrip pelacakan analitik atau konten yang kaya akan JavaScript seperti video yang disematkan, karena hal ini dapat meningkatkan penggunaan daya halaman.
Jika Anda memerlukan analitik, pertimbangkan untuk memilih opsi yang lebih ringan seperti [Cabin](https://withcabin.com/), [Fathom](https://usefathom.com/), atau [Plausible](https://plausible.io/).
Penyisipan video seperti YouTube dan Vimeo dapat ditingkatkan dengan menunggu [pemuatan video saat ada interaksi pengguna](https://web.dev/iframe-lazy-loading/).
*Package* seperti [astro-embed](https://www.npmjs.com/package/astro-embed) dapat membantu untuk layanan umum.
## Hosting <a id="hosting"></a>

Dimana website di-*hosting* dapat memiliki dampak besar terhadap seberapa ramah lingkungan website dokumentasi Anda.
Pusat data dan rumah server dapat memiliki dampak ekologis yang besar, termasuk konsumsi listrik yang tinggi dan penggunaan air yang intensif.
Memilih penyedia hosting yang menggunakan energi terbarukan berarti emisi karbon yang lebih rendah untuk website Anda. [Green Web Directory](https://www.thegreenwebfoundation.org/directory/) adalah salah satu alat yang dapat membantu Anda menemukan perusahaan hosting yang ramah lingkungan.
## Perbandingan <a id="perbandingan"></a>

Tertarik bagaimana perbandingannya dengan *framework* dokumentasi lainnya? Tes ini dengan [Website Carbon Calculator](https://www.websitecarbon.com/) membandingkan halaman-halaman serupa yang dibangun dengan *tool* yang berbeda.
```mermaid
block-beta
columns 3
  h_0["<b>Framework</b>"]
  h_1["<b>CO₂ per kunjungan halaman</b>"]
  h_2["<b>Peringkat</b>"]
  c_0_0["Starlight"]
  c_0_1["0.01g"]
  c_0_2["A+"]
  c_1_0["Read the Docs"]
  c_1_1["0.05g"]
  c_1_2["A+"]
  c_2_0["Sphinx"]
  c_2_1["0.06g"]
  c_2_2["A+"]
  c_3_0["VitePress"]
  c_3_1["0.07g"]
  c_3_2["A+"]
  c_4_0["Docus"]
  c_4_1["0.09g"]
  c_4_2["A+"]
  c_5_0["docsify"]
  c_5_1["0.10g"]
  c_5_2["A"]
  c_6_0["Nextra"]
  c_6_1["0.11g"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0.19g"]
  c_7_2["B"]
  c_8_0["Docusaurus"]
  c_8_1["0.21g"]
  c_8_2["B"]
  c_9_0["GitBook"]
  c_9_1["0.43g"]
  c_9_2["C"]
  c_10_0["Mintlify"]
  c_10_1["1.22g"]
  c_10_2["F"]
```

| Framework | CO₂ per kunjungan halaman | Peringkat |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0.01g | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0.05g | A+ |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0.06g | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0.07g | A+ |
| [Docus](https://www.websitecarbon.com/website/docus-dev-introduction-getting-started/) | 0.09g | A+ |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0.10g | A |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0.11g | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0.19g | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0.21g | B |
| [GitBook](https://www.websitecarbon.com/website/docs-gitbook-com/) | 0.43g | C |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 1.22g | F |


Data dikumpulkan pada 22 Juli 2024. Klik link untuk melihat angka terkini.
## Sumber Tambahan <a id="sumber-tambahan"></a>

### Tools <a id="tools"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### Articles and presentasi <a id="articles-and-presentasi"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg), talk by Michelle Barker
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/), article by Michelle Barker
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/), talk by Tom Greenwood
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/), article by Benjamin Poulain and Simon Fraser