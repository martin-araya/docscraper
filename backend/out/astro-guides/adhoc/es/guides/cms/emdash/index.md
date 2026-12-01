---
title: EmDash & Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/emdash
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:40.626261Z'
content_hash: 62b3aa3ba01ffa3febd3d69f8bafa739a006aa47629062ce95c7015b3cbe9bc9
breadcrumbs: []
parent: null
order: 31
license: null
source_type: file
extracted_at: '2026-11-30T21:39:40.626261+00:00'
---

# EmDash & Astro <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
[EmDash](https://emdashcms.com/) is an open-source, full-stack CMS built specifically for Astro, adding database-backed content, an admin UI, a media library, menus, and taxonomies to your site.
## Integrating with Astro <a id="integrating-with-astro"></a>
[Section titled “Integrating with Astro”](#integrating-with-astro)

EmDash runs within your Astro project and relies on a database. You can access the admin interface at `/_emdash/admin` to edit content. Your pages will display it by querying the database using [live content collections](/en/guides/content-collections/#live-content-collections).
This guide uses the [Node.js adapter](/en/guides/integrations-guide/node/) and a local SQLite database. See the [EmDash docs for a list of supported databases](https://docs.emdashcms.com/deployment/database/).
## Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

- An existing Astro project (Astro 6 or later) configured [with an adapter](/en/guides/on-demand-rendering/) and [`` output: "server" ``](/en/reference/configuration-reference/#output).
- Node.js v22.16.0 or higher.

## Installing dependencies <a id="installing-dependencies"></a>
[Section titled “Installing dependencies”](#installing-dependencies)

React powers the EmDash admin interface and is a required dependency. If your project does not use React, install it using the `` astro add `` command for your package manager:
- 
							[
								
								npm
							](#tab-panel-1-0)
						
- 
							[
								
								pnpm
							](#tab-panel-1-1)
						
- 
							[
								
								Yarn
							](#tab-panel-1-2)
						

*Terminal window*

```shell
npx astro add react
```

*Terminal window*

```shell
pnpm astro add react
```

*Terminal window*

```shell
yarn astro add react
```

You also need to install the EmDash package:
- 
							[
								
								npm
							](#tab-panel-2-0)
						
- 
							[
								
								pnpm
							](#tab-panel-2-1)
						
- 
							[
								
								Yarn
							](#tab-panel-2-2)
						

*Terminal window*

```shell
npm install emdash
```

*Terminal window*

```shell
pnpm add emdash
```

*Terminal window*

```shell
yarn add emdash
```

## Adding the integration <a id="adding-the-integration"></a>
[Section titled “Adding the integration”](#adding-the-integration)

Add the `emdash()` integration to your Astro config file, and configure a database and a media storage backend:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import node from "@astrojs/node";import react from "@astrojs/react";import emdash, { local } from "emdash/astro";import { sqlite } from "emdash/db";
export default defineConfig({  output: "server",  adapter: node({ mode: "standalone" }),  integrations: [    react(),    emdash({      database: sqlite({ url: "file:./data.db" }),      storage: local({        directory: "./uploads",        baseUrl: "/_emdash/api/media/file",      }),    }),  ],});
```

## Adding the live collections loader <a id="adding-the-live-collections-loader"></a>
[Section titled “Adding the live collections loader”](#adding-the-live-collections-loader)

Create a `src/live.config.ts` file so that Astro’s content layer can resolve EmDash content:
*src/live.config.ts*

```ts
import { defineLiveCollection } from "astro:content";import { emdashLoader } from "emdash/runtime";
export const collections = {  _emdash: defineLiveCollection({ loader: emdashLoader() }),};
```

The `_emdash` collection internally routes to your content types (e.g. posts and pages). Any existing file-based collections in `src/content.config.ts` keep working alongside it.
## Running EmDash locally <a id="running-emdash-locally"></a>
[Section titled “Running EmDash locally”](#running-emdash-locally)

EmDash requires you to complete the setup wizard before testing your own pages. Until the setup is complete, there is no published content and queries return empty results.
1. Start Astro’s dev server to initialize the database and launch the admin UI:




	
				
					
							[
								
								npm
							](#tab-panel-3-0)
						
							[
								
								pnpm
							](#tab-panel-3-1)
						
							[
								
								Yarn
							](#tab-panel-3-2)
						
				
			
	
	
	
		Terminal window`` npm run dev ``
	

	
	
		Terminal window`` pnpm run dev ``
	

	
	
		Terminal window`` yarn run dev ``
	


	





On first run, EmDash creates `data.db` with its schema and two default collections, `pages` and `posts`.
2. Visit `http://localhost:4321/_emdash/admin` in the browser. EmDash redirects you to the setup wizard.
3. In the **Site** step, enter a site title and an optional tagline.
4. In the **Account** step, enter your email address and name. This creates the administrator account.
5. In the **Sign In** step, secure your account. Choose **Create Passkey** to register a passkey with your device’s biometric authentication, security key, or PIN.
6. Sign in with your new passkey to reach the dashboard.

## Creating your first post <a id="creating-your-first-post"></a>
[Section titled “Creating your first post”](#creating-your-first-post)

1. In the dashboard, click the **+ Post** button.
2. Add a title and some content. EmDash stores rich text as [Portable Text](https://github.com/portabletext/portabletext), edited in a block editor. A URL slug is generated from the title and can be edited in the sidebar.
3. Click **Save**, then **Publish**. Only published posts are visible to site visitors.

## Rendering EmDash content <a id="rendering-emdash-content"></a>
[Section titled “Rendering EmDash content”](#rendering-emdash-content)

Query your content with `getEmDashCollection()` and `getEmDashEntry()`. Both follow the live collections pattern and return results at request time, so published changes appear without a rebuild.
### Displaying a list of posts <a id="displaying-a-list-of-posts"></a>
[Section titled “Displaying a list of posts”](#displaying-a-list-of-posts)

The following example displays a list of all published post titles, each linking to an individual post page:
*src/pages/blog.astro*

```text
---import { getEmDashCollection } from "emdash";
const { entries: posts } = await getEmDashCollection("posts", {  status: "published",});---<ul>  {posts.map((post) => (    <li>      <a href={`/posts/${post.data.slug}`}>{post.data.title}</a>    </li>  ))}</ul>
```

### Displaying a single post <a id="displaying-a-single-post"></a>
[Section titled “Displaying a single post”](#displaying-a-single-post)

To display content from an individual post, fetch it by its slug and render the Portable Text content with the `` <PortableText /> `` component:
*src/pages/posts/\[...slug\].astro*

```text
---import { getEmDashEntry } from "emdash";import { PortableText } from "emdash/ui";
const { slug } = Astro.params;const { entry: post } = await getEmDashEntry("posts", slug);
if (!post) {  return Astro.redirect("/404");}---<article>  <h1>{post.data.title}</h1>  <PortableText value={post.data.content} /></article>
```

See the [EmDash querying guide](https://docs.emdashcms.com/guides/querying-content/) for more information on filtering, pagination, previewing drafts, and visual editing.
## Deploying EmDash + Astro <a id="deploying-emdash--astro"></a>
[Section titled “Deploying EmDash + Astro”](#deploying-emdash--astro)

EmDash deploys together with your site as a single Astro project. Choose a host that supports your adapter, and provision a production database and media storage.
See the [EmDash deployment guide for Node.js](https://docs.emdashcms.com/deployment/nodejs/) and the [EmDash deployment guide for Cloudflare](https://docs.emdashcms.com/deployment/cloudflare/) for specific instructions. You can also visit Astro’s [deployment guides](/en/guides/deploy/) and follow the instructions to deploy with your preferred hosting provider.
## Official Resources <a id="official-resources"></a>
[Section titled “Official Resources”](#official-resources)

- [EmDash Documentation for Astro Developers](https://docs.emdashcms.com/coming-from/astro/)
- [EmDash on GitHub](https://github.com/emdash-cms/emdash)

## Más guías de CMS

### Socios de CMS destacados

- 
- 
	
			![](/logos/cloudcannon.svg)

### [
				CloudCannon
			](/es/guides/cms/cloudcannon/)

- Git-based CMS built for speed, security, and zero headaches.
### Todas las guías de CMS

- 
- 
	
			![](/logos/apostrophecms.svg)

### [
				ApostropheCMS
			](/es/guides/cms/apostrophecms/)
- 
- 
		
	
			![](/logos/builderio.svg)

### [
				Builder.io
			](/es/guides/cms/builderio/)
- 
- 
		
	
			![](/logos/buttercms.svg)

### [
				ButterCMS
			](/es/guides/cms/buttercms/)
- 
- 
		
	
			![](/logos/caisy.svg)

### [
				Caisy
			](/es/guides/cms/caisy/)
- 
- 
		
	
			![](/logos/cloudcannon.svg)

### [
				CloudCannon
			](/es/guides/cms/cloudcannon/)
- 
- 
		
	
			![](/logos/contentful.svg)

### [
				Contentful
			](/es/guides/cms/contentful/)
- 
- 
		
	
			![](/logos/cosmic.svg)

### [
				Cosmic
			](/es/guides/cms/cosmic/)
- 
- 
		
	
			![](/logos/craft-cms.svg)

### [
				Craft CMS
			](/es/guides/cms/craft-cms/)
- 
- 
		
	
			![](/logos/craft-cross-cms.svg)

### [
				Craft Cross CMS
			](/es/guides/cms/craft-cross-cms/)
- 
- 
		
	
			![](/logos/crystallize.svg)

### [
				Crystallize
			](/es/guides/cms/crystallize/)
- 
- 
		
	
			![](/logos/datocms.svg)

### [
				DatoCMS
			](/es/guides/cms/datocms/)
- 
- 
		
	
			![](/logos/decap-cms.svg)

### [
				Decap CMS
			](/es/guides/cms/decap-cms/)
- 
- 
		
	
			![](/logos/directus.svg)

### [
				Directus
			](/es/guides/cms/directus/)
- 
- 
		
	
			![](/logos/drupal.svg)

### [
				Drupal
			](/es/guides/cms/drupal/)
- 
- 
		
	
			![](/logos/emdash.svg)

### [
				EmDash
			](/es/guides/cms/emdash/)
- 
- 
		
	
			![](/logos/flotiq.svg)

### [
				Flotiq
			](/es/guides/cms/flotiq/)
- 
- 
		
	
			![](/logos/frontmatter-cms.svg)

### [
				Front Matter CMS
			](/es/guides/cms/frontmatter-cms/)
- 
- 
		
	
			![](/logos/ghost.png)

### [
				Ghost
			](/es/guides/cms/ghost/)
- 
- 
		
	
			![](/logos/gitcms.svg)

### [
				GitCMS
			](/es/guides/cms/gitcms/)
- 
- 
		
	
			![](/logos/hackmd.svg)

### [
				HackMD
			](/es/guides/cms/hackmd/)
- 
- 
		
	
			![](/logos/hashnode.png)

### [
				Hashnode
			](/es/guides/cms/hashnode/)
- 
- 
		
	
			![](/logos/hygraph.svg)

### [
				Hygraph
			](/es/guides/cms/hygraph/)
- 
- 
		
	
			![](/logos/jekyllpad.svg)

### [
				JekyllPad
			](/es/guides/cms/jekyllpad/)
- 
- 
		
	
			![](/logos/keystatic.svg)

### [
				Keystatic
			](/es/guides/cms/keystatic/)
- 
- 
		
	
			![](/logos/keystonejs.svg)

### [
				KeystoneJS
			](/es/guides/cms/keystonejs/)
- 
- 
		
	
			![](/logos/kontent-ai.svg)

### [
				Kontent.ai
			](/es/guides/cms/kontent-ai/)
- 
- 
		
	
			![](/logos/microcms.svg)

### [
				microCMS
			](/es/guides/cms/microcms/)
- 
- 
		
	
			![](/logos/optimizely.svg)

### [
				Optimizely CMS
			](/es/guides/cms/optimizely/)
- 
- 
		
	
			![](/logos/pages-cms.svg)

### [
				Pages CMS
			](/es/guides/cms/pages-cms/)
- 
- 
		
	
			![](/logos/payload.svg)

### [
				Payload CMS
			](/es/guides/cms/payload/)
- 
- 
		
	
			![](/logos/preprcms.svg)

### [
				Prepr CMS
			](/es/guides/cms/preprcms/)
- 
- 
		
	
			![](/logos/prismic.svg)

### [
				Prismic
			](/es/guides/cms/prismic/)
- 
- 
		
	
			![](/logos/sanity.svg)

### [
				Sanity
			](/es/guides/cms/sanity/)
- 
- 
		
	
			![](/logos/sitecore.svg)

### [
				Sitecore XM
			](/es/guides/cms/sitecore/)
- 
- 
		
	
			![](/logos/sitepins.svg)

### [
				Sitepins
			](/es/guides/cms/sitepins/)
- 
- 
		
	
			![](/logos/spinal.svg)

### [
				Spinal
			](/es/guides/cms/spinal/)
- 
- 
		
	
			![](/logos/statamic.svg)

### [
				Statamic
			](/es/guides/cms/statamic/)
- 
- 
		
	
			![](/logos/storyblok.svg)

### [
				Storyblok
			](/es/guides/cms/storyblok/)
- 
- 
		
	
			![](/logos/strapi.svg)

### [
				Strapi
			](/es/guides/cms/strapi/)
- 
- 
		
	
			![](/logos/studiocms.svg)

### [
				StudioCMS
			](/es/guides/cms/studiocms/)
- 
- 
		
	
			![](/logos/tina-cms.svg)

### [
				TinaCMS
			](/es/guides/cms/tina-cms/)
- 
- 
		
	
			![](/logos/umbraco.svg)

### [
				Umbraco
			](/es/guides/cms/umbraco/)
- 
- 
		
	
			![](/logos/vault-cms.svg)

### [
				Vault CMS
			](/es/guides/cms/vault-cms/)
- 
- 
		
	
			![](/logos/wordpress.svg)

### [
				WordPress
			](/es/guides/cms/wordpress/)
- 
- 
		
	
			![](/logos/zero.svg)

### [
				Zero
			](/es/guides/cms/zero/)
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