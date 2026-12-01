---
title: Migrating from Gridsome | Docs
source_url: https://docs.astro.build/es/guides/migrate-to-astro/from-gridsome
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.489067Z'
content_hash: 858e53a2b127ea243388df6e5a1ff19a666e15b228eae9519e66177f69f92816
breadcrumbs: []
parent: null
order: 142
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.489067+00:00'
---

# Migrating from Gridsome <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
[Gridsome](https://gridsome.org) is an open-source static site generator built on Vue and GraphQL.
## Key Similarities between Gridsome and Astro <a id="key-similarities-between-gridsome-and-astro"></a>
[Section titled “Key Similarities between Gridsome and Astro”](#key-similarities-between-gridsome-and-astro)

Gridsome and Astro share some similarities that will help you migrate your project:
- Both Gridsome and Astro are modern JavaScript static-site generators with similar [project file structures](/en/basics/project-structure/#directories-and-files).
- Both Gridsome and Astro use a `src/` folder for your project files and a [special `src/pages/` folder for file-based routing](/en/basics/astro-pages/). Creating and managing pages for your site should feel familiar.
- Astro has [an official integration for using Vue components](/en/guides/integrations-guide/vue/) and supports [installing NPM packages](/en/guides/imports/#npm-packages), including several for Vue. You will be able to write Vue UI components, and may be able to keep some or all of your existing Gridsome Vue components and dependencies.
- Astro and Gridsome both allow you to use a [headless CMS, APIs or Markdown files for data](/en/guides/data-fetching/). You can continue to use your preferred content authoring system, and will be able to keep your existing content.

## Key Differences between Gridsome and Astro <a id="key-differences-between-gridsome-and-astro"></a>
[Section titled “Key Differences between Gridsome and Astro”](#key-differences-between-gridsome-and-astro)

When you rebuild your Gridsome site in Astro, you will notice some important differences:
- Gridsome is a Vue-based single-page application (SPA). Astro sites are multi-page apps built using [`.astro` components](/en/basics/astro-components/), but can also support [React, Preact, Vue.js, Svelte, SolidJS, AlpineJS](/en/guides/framework-components/) and raw HTML templating.
- As an SPA, Gridsome uses `vue-router` for SPA routing, and `vue-meta` for managing `<head>`. In Astro, you will create separate HTML pages and control your page `<head>` directly, or in a [layout component](/en/basics/layouts/).
- [Local file data](/en/guides/imports/): Gridsome uses GraphQL to retrieve data from your project files. Astro uses ESM imports and [`import.meta.glob()`](/en/guides/imports/#importmetaglob) to import data from local project files. Remote resources can be loaded using the standard `fetch()` API. GraphQL may be optionally added to your project, but is not included by default.

## Switch from Gridsome to Astro <a id="switch-from-gridsome-to-astro"></a>
[Section titled “Switch from Gridsome to Astro”](#switch-from-gridsome-to-astro)

To convert a Gridsome blog to Astro, start with our blog theme starter template, or explore more community blog themes in our [theme showcase](https://astro.build/themes/).
You can pass a `--template` argument to the `` create astro `` command to start a new Astro project with one of our official starters. Or, you can [start a new project from any existing Astro repository on GitHub](/en/install-and-setup/#install-from-the-cli-wizard).
- 
							[
								
								npm
							](#tab-panel-0-0)
						
- 
							[
								
								pnpm
							](#tab-panel-0-1)
						
- 
							[
								
								Yarn
							](#tab-panel-0-2)
						

*Terminal window*

```shell
npm create astro@latest -- --template blog
```

*Terminal window*

```shell
pnpm create astro@latest --template blog
```

*Terminal window*

```shell
yarn create astro --template blog
```

Bring your existing Markdown (or MDX, with our optional integration) files as content to [create Markdown or MDX pages](/en/guides/markdown-content/).
Since Gridsome’s project structure is similar to Astro’s, you may be able to copy several existing files from your project into the same location in your new Astro project. However, the two project structures are not identical. You may want to examine [Astro’s project structure](/en/basics/project-structure/) to see what the differences are.
Since Astro queries and imports your local files differently than Gridsome, you may want to read about how to load files using [`import.meta.glob()`](/en/guides/imports/#importmetaglob) to understand how to work with your local files.
To convert other types of sites, such as a portfolio or documentation site, see more official starter templates on [astro.new](https://astro.new). You’ll find a link to each project’s GitHub repository, as well as one-click links to open a working project in StackBlitz and CodeSandbox online development environments.
## Community Resources <a id="community-resources"></a>
[Section titled “Community Resources”](#community-resources)

		[
			Migration from Gridsome to Astro
		](https://fyodor.io/migration-from-gridsome-to-astro/)
		
	

		[
			Hello Astro!
		](https://thamas.hu/astro-hello)
		
	

## Más guías de migración

- 
- 
	
			![](/logos/create-react-app.svg)

### [
				Create React App
			](/es/guides/migrate-to-astro/from-create-react-app/)
- 
- 
		
	
			![](/logos/docusaurus.svg)

### [
				Docusaurus
			](/es/guides/migrate-to-astro/from-docusaurus/)
- 
- 
		
	
			![](/logos/eleventy.svg)

### [
				Eleventy
			](/es/guides/migrate-to-astro/from-eleventy/)
- 
- 
		
	
			![](/logos/gatsby.svg)

### [
				Gatsby
			](/es/guides/migrate-to-astro/from-gatsby/)
- 
- 
		
	
			![](/logos/gitbook.svg)

### [
				GitBook
			](/es/guides/migrate-to-astro/from-gitbook/)
- 
- 
		
	
			![](/logos/gridsome.svg)

### [
				Gridsome
			](/es/guides/migrate-to-astro/from-gridsome/)
- 
- 
		
	
			![](/logos/hugo.svg)

### [
				Hugo
			](/es/guides/migrate-to-astro/from-hugo/)
- 
- 
		
	
			![](/logos/jekyll.png)

### [
				Jekyll
			](/es/guides/migrate-to-astro/from-jekyll/)
- 
- 
		
	
			![](/logos/nextjs.svg)

### [
				Next.js
			](/es/guides/migrate-to-astro/from-nextjs/)
- 
- 
		
	
			![](/logos/nuxtjs.svg)

### [
				NuxtJS
			](/es/guides/migrate-to-astro/from-nuxtjs/)
- 
- 
		
	
			![](/logos/pelican.svg)

### [
				Pelican
			](/es/guides/migrate-to-astro/from-pelican/)
- 
- 
		
	
			![](/logos/sveltekit.svg)

### [
				SvelteKit
			](/es/guides/migrate-to-astro/from-sveltekit/)
- 
- 
		
	
			![](/logos/vuepress.png)

### [
				VuePress
			](/es/guides/migrate-to-astro/from-vuepress/)
- 
- 
		
	
			![](/logos/wordpress.svg)

### [
				WordPress
			](/es/guides/migrate-to-astro/from-wordpress/)
Recipes
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)