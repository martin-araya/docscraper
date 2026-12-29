---
title: Internationalization (i18n) | Starlight
source_url: https://starlight.astro.build/it/guides/i18n
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:41.309743Z'
content_hash: 1f8d559beb71374fa29827f4d760564233b36c51f7936b94952bf551983dc1dd
breadcrumbs: []
parent: null
order: 295
license: null
---

# Internationalization (i18n) <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
Starlight provides built-in support for multilingual sites, including routing, fallback content, and full right-to-left (RTL) language support.
## Configure i18n <a id="configure-i18n"></a>

1. Tell Starlight about the languages you support by passing [`locales`](/reference/configuration/#locales) and [`defaultLocale`](/reference/configuration/#defaultlocale) to the Starlight integration:

Your `defaultLocale` will be used for fallback content and UI labels, so choose the language you are most likely to start writing content in, or already have content for.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      // Set English as the default language for this site.      defaultLocale: 'en',      locales: {        // English docs in `src/content/docs/en/`        en: {          label: 'English',        },        // Simplified Chinese docs in `src/content/docs/zh-cn/`        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },        // Arabic docs in `src/content/docs/ar/`        ar: {          label: 'العربية',          dir: 'rtl',        },      },    }),  ],});
```
2. Create a directory for each language in `src/content/docs/`.
For example, for the configuration shown above, create the following folders:
src/
content/
docs/
ar/…en/…zh-cn/…
3. You can now add content files in your language directories. Use the same file name to associate pages across languages and take advantage of Starlight’s full set of i18n features, including fallback content, translation notices, and more.
For example, create `ar/index.md` and `en/index.md` to represent the homepage for Arabic and English respectively.

For more advanced i18n scenarios, Starlight also supports configuring internationalization using the [Astro’s `i18n` config](https://docs.astro.build/en/guides/internationalization/#configure-i18n-routing) option.
### Use a root locale <a id="use-a-root-locale"></a>

You can use a “root” locale to serve a language without any i18n prefix in its path. For example, if English is your root locale, an English page path would look like `/about` instead of `/en/about`.
To set a root locale, use the `root` key in your `locales` config. If the root locale is also the default locale for your content, remove `defaultLocale` or set it to `'root'`.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      defaultLocale: 'root', // optional      locales: {        root: {          label: 'English',          lang: 'en', // lang is required for root locales        },        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

When using a `root` locale, keep pages for that language directly in `src/content/docs/` instead of in a dedicated language folder. For example, here are the home page files for English and Chinese when using the config above:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **index.md**
      - 

> **zh-cn/**

        - **index.md**

#### Monolingual sites <a id="monolingual-sites"></a>

By default, Starlight is a monolingual (English) site. To create a single language site in another language, set it as the `root` in your `locales` config:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      locales: {        root: {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

This allows you to override Starlight’s default language without enabling other internationalization features for multi-language sites, such as the language picker.
## Fallback content <a id="fallback-content"></a>

Starlight expects you to create equivalent pages in all your languages. For example, if you have an `en/about.md` file, create an `about.md` for each other language you support. This allows Starlight to provide automatic fallback content for pages that have not yet been translated.
If a translation is not yet available for a language, Starlight will show readers the content for that page in the default language (set via `defaultLocale`). For example, if you have not yet created a French version of your About page and your default language is English, visitors to `/fr/about` will see the English content from `/en/about` with a notice that this page has not yet been translated. This helps you add content in your default language and then progressively translate it when your translators have time.
## Translate the site title <a id="translate-the-site-title"></a>

By default, Starlight will use the same site title for all languages.
If you need to customize the title for each locale, you can pass an object to [`title`](/reference/configuration/#title-required) in Starlight’s options:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      title: {        en: 'My Docs',        'zh-CN': '我的文档',      },      defaultLocale: 'en',      locales: {        en: { label: 'English' },        'zh-cn': { label: '简体中文', lang: 'zh-CN' },      },    }),  ],});
```

## Translate Starlight’s UI <a id="translate-starlights-ui"></a>

In addition to hosting translated content files, Starlight allows you to translate the default UI strings (e.g. the “On this page” heading in the table of contents) so that your readers can experience your site entirely in the selected language.
Arabic, Catalan, Chinese, Chinese (Taiwan), Czech, Danish, Dutch, English, Finnish, French, Galician, German, Greek, Hebrew, Hindi, Hungarian, Icelandic, Indonesian, Italian, Japanese, Korean, Latvian, Macedonian, Norwegian Bokmål, Persian, Polish, Portuguese, Romanian, Russian, Slovak, Spanish, Swedish, Tajik, Thai, Turkish, Ukrainian, and Vietnamese translated UI strings are provided out of the
box, and we welcome [contributions to add more default
languages](https://github.com/withastro/starlight/blob/main/CONTRIBUTING.md).
You can provide translations for additional languages you support — or override our default labels — via the `i18n` data collection.
1. Configure the `i18n` data collection in `src/content.config.ts` if it isn’t configured already:

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),};
```
2. Create a JSON file in `src/content/i18n/` for each additional locale you want to provide UI translation strings for.
For example, this would add translation files for Arabic and Simplified Chinese:
src/
content/
i18n/
ar.jsonzh-CN.json
3. Add translations for the keys you want to translate to the JSON files. Translate only the values, leaving the keys in English (e.g. `"search.label": "Buscar"`).
These are the English defaults of the existing strings Starlight ships with:

Starlight’s code blocks are powered by the [Expressive Code](https://expressive-code.com/) library.
You can set translations for its UI strings in the same JSON file using `expressiveCode` keys:

Starlight’s search modal is powered by the [Pagefind](https://pagefind.app/) library.
You can set translations for Pagefind’s UI in the same JSON file using `pagefind` keys:

```json
{  "skipLink.label": "Skip to content",  "search.label": "Search",  "search.ctrlKey": "Ctrl",  "search.cancelLabel": "Cancel",  "search.devWarning": "Search is only available in production builds. \nTry building and previewing the site to test it out locally.",  "themeSelect.accessibleLabel": "Select theme",  "themeSelect.dark": "Dark",  "themeSelect.light": "Light",  "themeSelect.auto": "Auto",  "languageSelect.accessibleLabel": "Select language",  "menuButton.accessibleLabel": "Menu",  "sidebarNav.accessibleLabel": "Main",  "tableOfContents.onThisPage": "On this page",  "tableOfContents.overview": "Overview",  "i18n.untranslatedContent": "This content is not available in your language yet.",  "page.editLink": "Edit page",  "page.lastUpdated": "Last updated:",  "page.previousLink": "Previous",  "page.nextLink": "Next",  "page.draft": "This content is a draft and will not be included in production builds.",  "404.text": "Page not found. Check the URL or try using the search bar.",  "aside.note": "Note",  "aside.tip": "Tip",  "aside.caution": "Caution",  "aside.danger": "Danger",  "fileTree.directory": "Directory",  "builtWithStarlight.label": "Built with Starlight",  "heading.anchorLabel": "Section titled “{{title}}”"}
```

```json
{  "expressiveCode.copyButtonCopied": "Copied!",  "expressiveCode.copyButtonTooltip": "Copy to clipboard",  "expressiveCode.terminalWindowFallbackTitle": "Terminal window"}
```

```json
{  "pagefind.clear_search": "Clear",  "pagefind.load_more": "Load more results",  "pagefind.search_label": "Search this site",  "pagefind.filters_label": "Filters",  "pagefind.zero_results": "No results for [SEARCH_TERM]",  "pagefind.many_results": "[COUNT] results for [SEARCH_TERM]",  "pagefind.one_result": "[COUNT] result for [SEARCH_TERM]",  "pagefind.alt_search": "No results for [SEARCH_TERM]. Showing results for [DIFFERENT_TERM] instead",  "pagefind.search_suggestion": "No results for [SEARCH_TERM]. Try one of the following searches:",  "pagefind.searching": "Searching for [SEARCH_TERM]..."}
```

### Extend translation schema <a id="extend-translation-schema"></a>

Add custom keys to your site’s translation dictionaries by setting `extend` in the `i18nSchema()` options.
In the following example, a new, optional `custom.label` key is added to the default keys:
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({      extend: z.object({        'custom.label': z.string().optional(),      }),    }),  }),};
```

Learn more about content collection schemas in [“Defining a collection schema”](https://docs.astro.build/en/guides/content-collections/#defining-the-collection-schema) in the Astro docs.
## Using UI translations <a id="using-ui-translations"></a>

You can access Starlight’s [built-in UI strings](/guides/i18n/#translate-starlights-ui) as well as [user-defined](/guides/i18n/#extend-translation-schema), and [plugin-provided](/reference/plugins/#injecttranslations) UI strings through a unified API powered by [i18next](https://www.i18next.com/).
This includes support for features like [interpolation](https://www.i18next.com/translation-function/interpolation) and [pluralization](https://www.i18next.com/translation-function/plurals).
In Astro components, this API is available as part of the [global `Astro` object](https://docs.astro.build/en/reference/api-reference/#locals) as `Astro.locals.t`:
*example.astro*

```text
<p dir={Astro.locals.t.dir()}>{Astro.locals.t('404.text')}</p>
```

You can also use the API in [endpoints](https://docs.astro.build/en/guides/endpoints/), where the `locals` object is available as part of the [endpoint context](https://docs.astro.build/en/reference/api-reference/#locals):
*src/pages/404.ts*

```ts
export const GET = (context) => {  return new Response(context.locals.t('404.text'));};
```

In the context of a Starlight plugin, you can use the [`useTranslations()`](/reference/plugins/#usetranslations) helper to access this API for a specific language.
See the [plugins reference](/reference/plugins/) for more information.
### Rendering a UI string <a id="rendering-a-ui-string"></a>

Render UI strings using the `locals.t()` function.
This is an instance of i18next’s `t()` function, which takes a UI string key as its first argument and returns the corresponding translation for the current language.
For example, given a custom translation file with the following content:
*src/content/i18n/en.json*

```json
{  "link.astro": "Astro documentation",  "link.astro.custom": "Astro documentation for {{feature}}"}
```

The first UI string can be rendered by passing `'link.astro'` to the `t()` function:
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/">{Astro.locals.t('link.astro')}</a><!-- Renders: <a href="...">Astro documentation</a> -->
```

The second UI string uses i18next’s [interpolation syntax](https://www.i18next.com/translation-function/interpolation) for the `{{feature}}` placeholder.
The value for `feature` must be set in an options object passed as the second argument to `t()`:
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/en/guides/actions/">  {Astro.locals.t('link.astro.custom', { feature: 'Astro Actions' })}</a><!-- Renders: <a href="...">Astro documentation for Astro Actions</a> -->
```

See the [i18next documentation](https://www.i18next.com/overview/api#t) for more information on how to use the `t()` function with interpolation, formatting, and more.
### Advanced APIs <a id="advanced-apis"></a>

#### `t.all()` <a id="tall"></a>

The `locals.t.all()` function returns an object containing all UI strings available for the current locale.
*src/components/Example.astro*

```text
---const allStrings = Astro.locals.t.all();//    ^//    {//      "skipLink.label": "Skip to content",//      "search.label": "Search",//      …//    }---
```

#### `t.exists()` <a id="texists"></a>

To check if a translation key exists, use the `locals.t.exists()` function with the translation key as first argument.
Pass an optional second argument if you need to check if a translation exists for a specific locale.
*src/components/Example.astro*

```text
---const keyExists = Astro.locals.t.exists('a.key');//    ^ trueconst keyExistsInFrench = Astro.locals.t.exists('other.key', { lngs: ['fr'] });//    ^ false---
```

See the [`exists()` reference in the i18next documentation](https://www.i18next.com/overview/api#exists) for more information.
#### `t.dir()` <a id="tdir"></a>

The `locals.t.dir()` function returns the text direction of the current or a specific locale.
*src/components/Example.astro*

```text
---const currentDirection = Astro.locals.t.dir();//    ^//    'ltr'const arabicDirection = Astro.locals.t.dir('ar');//    ^//    'rtl'---
```

See the [`dir()` reference in the i18next documentation](https://www.i18next.com/overview/api#dir) for more information.
## Accessing the current locale <a id="accessing-the-current-locale"></a>

You can use [`Astro.currentLocale`](https://docs.astro.build/en/reference/api-reference/#currentlocale) to read the current locale in `.astro` components.
The following example reads the current locale and uses it with the [`getRelativeLocaleUrl()`](https://docs.astro.build/en/reference/modules/astro-i18n/#getrelativelocaleurl) helper to generate a link to an about page in the current language:
*src/components/AboutLink.astro*

```text
---import { getRelativeLocaleUrl } from 'astro:i18n';---
<a href={getRelativeLocaleUrl(Astro.currentLocale ?? 'en', 'about')}>About</a>
```