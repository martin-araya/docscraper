---
title: Getting Started | Starlight
source_url: https://starlight.astro.build/da/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:13.604036Z'
content_hash: a49e4b4eb7ad82bee3761bcbac99fa10e888b1c8a1681b1b8bc95eda678bc59a
breadcrumbs: []
parent: null
order: 27
license: null
---

# Getting Started <a id="_top"></a>

Dette indhold er ikke tilgængeligt i dit sprog endnu.
Starlight is a full-featured documentation theme built on top of the [Astro](https://astro.build) framework.
This guide will help you get started with a new project.
See the [manual setup instructions](/manual-setup/) to add Starlight to an existing Astro project.
## Quick Start <a id="quick-start"></a>

### Create a new project <a id="create-a-new-project"></a>

Create a new Astro + Starlight project by running the following command in your terminal:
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

This will create a new [project directory](/guides/project-structure/) with all the necessary files and configurations for your site.
### Start the development server <a id="start-the-development-server"></a>

When working locally, [Astro’s development server](https://docs.astro.build/en/reference/cli-reference/#astro-dev) lets you preview your work and automatically refreshes your browser when you make changes.
Inside your project directory, run the following command to start the development server:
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

This will log a message to your terminal with the URL of your local preview.
Open this URL to start browsing your site.
### Add content <a id="add-content"></a>

Starlight is ready for you to add new content, or bring your existing files!
Add new pages to your site by creating Markdown files in the `src/content/docs/` directory.
Read more about file-based routing and support for MDX and Markdoc files in the [“Pages”](/guides/pages/) guide.
### Next steps <a id="next-steps"></a>

- **Configure:** Learn about common options in [“Customizing Starlight”](/guides/customization/).
- **Navigate:** Set up your sidebar with the [“Sidebar Navigation”](/guides/sidebar/) guide.
- **Components:** Discover built-in cards, tabs, and more in the [“Components”](/components/using-components/) guide.
- **Extend:** Explore community add-ons in our [“Plugins”](/resources/plugins/) and [“Themes”](/resources/themes/) catalogs.
- **Deploy:** Publish your work with the [“Deploy your site”](https://docs.astro.build/en/guides/deploy/) guide in the Astro docs.

## Updating Starlight <a id="updating-starlight"></a>

Starlight is an Astro integration. You can update it and other Astro packages by running the following command in your terminal:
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

See the [Starlight changelog](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md) for a full list of the changes made in each release.
## Troubleshooting Starlight <a id="troubleshooting-starlight"></a>

Use the [project configuration](/reference/configuration/) and [individual page frontmatter configuration](/reference/frontmatter/) reference pages to ensure that your Starlight site is configured and functioning properly.
See the guides in the sidebar for help adding content and customizing your Starlight site.
If your answer cannot be found in these docs, please visit the [full Astro Docs](https://docs.astro.build) for complete Astro documentation.
Your question may be answered by understanding how Astro works in general, underneath this Starlight theme.
You can also check for any known [Starlight issues on GitHub](https://github.com/withastro/starlight/issues), and get help in the [Astro Discord](https://astro.build/chat/) from our active, friendly community! Post questions in our `#support` forum with the “starlight” tag, or visit our dedicated `#starlight` channel to discuss current development and more!