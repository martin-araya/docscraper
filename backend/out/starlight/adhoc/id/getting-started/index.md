---
title: Memulai | Starlight
source_url: https://starlight.astro.build/id/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:20.202780Z'
content_hash: 6b6d9de1f5179938627e6e378b1f1309ba1201eddd7074e07588a054987e801b
breadcrumbs: []
parent: null
order: 255
license: null
---

# Memulai <a id="_top"></a>

Starlight adalah tema dokumentasi berfitur lengkap yang dibangun di atas *framework* [Astro](https://astro.build).
Panduan ini akan membantu Anda memulai proyek baru.
Lihat [petunjuk penyiapan manual](/id/manual-setup/) untuk menambahkan Starlight ke proyek Astro yang sudah ada.
## Mulai Cepat <a id="mulai-cepat"></a>

### Membuat proyek baru <a id="membuat-proyek-baru"></a>

Buat proyek Astro + Starlight baru dengan menjalankan perintah berikut di terminal Anda:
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

Perintah tersebut akan membuat [direktori proyek](/id/guides/project-structure/) baru berisikan seluruh file dan konfigurasi yang diperlukan untuk website Anda.
### Mulai server pengembangan <a id="mulai-server-pengembangan"></a>

Ketika bekerja secara lokal, [server pengembangan Astro](https://docs.astro.build/en/reference/cli-reference/#astro-dev) memungkinkan Anda melihat pratinjau pekerjaan Anda dan secara otomatis me-*refresh* peramban ketika Anda membuat perubahan.
Di dalam direktori proyek Anda, jalankan perintah berikut untuk memulai server pengembangan:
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

Ini akan mencatat pesan ke terminal Anda dengan URL pratinjau lokal Anda.
Buka URL tersebut untuk mulai menjelajahi situs Anda.
### Tambahkan konten <a id="tambahkan-konten"></a>

Starlight siap untuk ditambahkan konten baru, atau pindahkan konten Anda yang sudah ada!
Tambahkan halaman baru ke website anda dengan membuat file Markdown di direktori `src/content/docs/`.
Baca selengkapnya tentang perutean berbasis file serta dukungan untuk MDX dan Markdoc di panduan [“Halaman”](/id/guides/pages/).
### Langkah selanjutnya <a id="langkah-selanjutnya"></a>

- **Mengkonfigurasi:** Pelajari tentang opsi umum dalam [“Menyesuaikan Starlight”](/id/guides/customization/).
- **Navigasi:** Siapkan sidebar Anda dengan panduan [“Navigasi Sidebar”](/id/guides/sidebar/).
- **Komponen:** Temukan kartu, tab dan bawaan lainnya di dalam panduan [“Komponen”](/id/components/using-components/).
- **Sebarkan:** Publikasikan karya Anda dengan panduan [“*Deploy* situs Anda”](https://docs.astro.build/en/guides/deploy/) di dokumentasi Astro.

## Memperbarui Starlight <a id="memperbarui-starlight"></a>

Starlight adalah integrasi Astro, dan diperbarui seperti integrasi `@astrojs/*` lainnya:
<!-- tab: npm -->

```sh
npm install @astrojs/starlight@latest
```
<!-- tab: pnpm -->

```sh
pnpm upgrade @astrojs/starlight --latest
```
<!-- tab: Yarn -->

```sh
yarn upgrade @astrojs/starlight --latest
```

Lihat [*changelog* Starlight](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md) untuk daftar lengkap perubahan yang dibuat dalam setiap rilis.
## Troubleshooting Starlight <a id="troubleshooting-starlight"></a>

Gunakan [konfigurasi proyek](/id/reference/configuration/) dan halaman referensi [konfigurasi *frontmatter* halaman individual](/id/reference/frontmatter/) untuk memastikan bahwa situs Starlight Anda telah dikonfigurasi dan berfungsi dengan baik.
Lihat panduan di *sidebar* untuk bantuan menambahkan konten dan menyesuaikan situs Starlight Anda.
Jika jawaban Anda tidak dapat ditemukan dalam dokumentasi ini, silakan kunjungi [Dokumentasi Astro](https://docs.astro.build) untuk dokumentasi lengkap Astro.
Pertanyaan Anda mungkin terjawab dengan memahami cara kerja Astro secara umum, di bawah tema Starlight ini.
Anda juga dapat memeriksa masalah Starlight yang diketahui di [GitHub](https://github.com/withastro/starlight/issues), dan dapatkan bantuan di [Astro Discord](https://astro.build/chat/) dari komunitas kami yang aktif dan ramah! Kirimkan pertanyaan di forum `#support` kami dengan tag “starlight”, atau kunjungi kanal `#starlight` khusus kami untuk mendiskusikan perkembangan terkini dan banyak lagi!