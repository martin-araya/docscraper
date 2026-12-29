---
title: شروع کار | Starlight
source_url: https://starlight.astro.build/fa/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:04.194385Z'
content_hash: 7abd190dde924b22bbb833c0e098540c5e697329402ecc4f8f8fd9b2a6584b75
breadcrumbs: []
parent: null
order: 136
license: null
---

# شروع کار <a id="_top"></a>

Starlight یک قالب مستندسازی با امکانات کامل است که بر پایه فریم‌ورک [Astro](https://astro.build) ساخته شده است.
در این راهنما یک پروژه جدید با Starlight راه‌اندازی می‌کنیم.
اگر از قبل پروژه‌ای با Astro دارید، برای اضافه کردن Starlight به آن [راهنمای راه‌اندازی دستی](/fa/manual-setup/) را ببینید.
## شروع سریع <a id="شروع-سریع"></a>

### ساخت پروژه جدید <a id="ساخت-پروژه-جدید"></a>

برای ساخت یک پروژه جدید با Astro و Starlight، یکی از دستورهای زیر را در ترمینال اجرا کنید.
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

این دستور [پوشه پروژه](/fa/guides/project-structure/) را با همه فایل‌ها و تنظیمات لازم برای وب‌سایت شما می‌سازد.
### اجرای سرور توسعه <a id="اجرای-سرور-توسعه"></a>

وقتی به‌صورت محلی کار می‌کنید، با [سرور توسعه Astro](https://docs.astro.build/en/reference/cli-reference/#astro-dev) می‌توانید پیش‌نمایش وب‌سایت را ببینید. با هر تغییر، مرورگر صفحه را خودکار به‌روزرسانی می‌کند.
برای راه‌اندازی سرور توسعه، دستور مناسب را از بین گزینه‌های زیر در پوشه پروژه اجرا کنید.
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

بعد از اجرای دستور، ترمینال آدرس پیش‌نمایش محلی را نشان می‌دهد.
این آدرس را در مرورگر باز کنید تا وب‌سایت را ببینید.
### افزودن محتوا <a id="افزودن-محتوا"></a>

می‌توانید محتوای جدید ایجاد کنید یا فایل‌هایی را که از قبل دارید به Starlight اضافه کنید.
برای اضافه کردن صفحه‌های جدید، در پوشه `src/content/docs/` فایل مارک‌داون بسازید.
برای جزئیات بیشتر درباره مسیریابی مبتنی بر فایل و پشتیبانی از MDX و Markdoc، [راهنمای «صفحه‌ها»](/fa/guides/pages/) را ببینید.
### گام‌های بعدی <a id="گامهای-بعدی"></a>

- **پیکربندی** — گزینه‌های رایج را در راهنمای [«سفارشی‌سازی Starlight»](/fa/guides/customization/) ببینید.
- **ناوبری** — نوار کناری را با [راهنمای ناوبری نوار کناری](/fa/guides/sidebar/) تنظیم کنید.
- **کامپوننت‌ها** — کارت‌ها، تب‌ها و دیگر کامپوننت‌های داخلی را در [راهنمای کامپوننت‌ها](/fa/components/using-components/) ببینید.
- **گسترش** — در فهرست‌های [افزونه‌ها](/fa/resources/plugins/) و [قالب‌ها](/fa/resources/themes/) نمونه‌هایی را که کاربران Starlight ساخته‌اند پیدا کنید.
- **انتشار** — وقتی آماده انتشار وب‌سایت هستید، [راهنمای استقرار در مستندات Astro](https://docs.astro.build/en/guides/deploy/) را دنبال کنید.

## به‌روزرسانی Starlight <a id="بهروزرسانی-starlight"></a>

Starlight یک integration برای Astro است. برای به‌روزرسانی Starlight و بقیه بسته‌های Astro، دستور مناسب را در ترمینال اجرا کنید.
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

همه تغییرات هر نسخه در [فهرست تغییرات Starlight](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md) آمده است.
## رفع اشکال در Starlight <a id="رفع-اشکال-در-starlight"></a>

مرجع [پیکربندی پروژه](/fa/reference/configuration/) و [تنظیمات Frontmatter هر صفحه](/fa/reference/frontmatter/) را بررسی کنید تا از تنظیمات و عملکرد وب‌سایت خود مطمئن شوید.
راهنماهای نوار کناری هم روش اضافه کردن محتوا و سفارشی‌سازی وب‌سایت را توضیح می‌دهند.
اگر پاسخ پرسشتان را اینجا پیدا نکردید، [مستندات کامل Astro](https://docs.astro.build) را ببینید.
چون Starlight بر پایه Astro ساخته شده، آشنایی با نحوه کار Astro می‌تواند به حل مشکل کمک کند.
همچنین می‌توانید [مشکلات گزارش‌شده Starlight در GitHub](https://github.com/withastro/starlight/issues) را بررسی کنید یا در [دیسکورد Astro](https://astro.build/chat/) از جامعه کاربران کمک بگیرید. سؤال‌هایتان را با برچسب `starlight` در انجمن `#support` بپرسید. برای گفت‌وگو درباره توسعه Starlight و موضوعات دیگر هم به کانال `#starlight` سر بزنید.