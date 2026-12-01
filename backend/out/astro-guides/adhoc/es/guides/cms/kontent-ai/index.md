---
title: Kontent.ai & Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/kontent-ai
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.821844Z'
content_hash: 09a9a7c1b3038d7df6370fd7552245f0c14fde0a9b1f5b1e0af1d61d68cff8a4
breadcrumbs: []
parent: null
order: 42
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.821844+00:00'
---

# Kontent.ai & Astro <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
[Kontent.ai](https://www.kontent.ai/) is a headless CMS that allows you to manage content in a structured and modular way, supported by AI capabilities.
## Integrating with Astro <a id="integrating-with-astro"></a>
[Section titled “Integrating with Astro”](#integrating-with-astro)

In this section, you’ll use the [Kontent.ai TypeScript SDK](https://github.com/kontent-ai/delivery-sdk-js) to connect your Kontent.ai project to your Astro application.
### Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

To get started, you’ll need the following:
1. **Kontent.ai project** - If you don’t have a Kontent.ai account yet, [sign up for free](https://app.kontent.ai/sign-up) and create a new project.
2. **Delivery API keys** - You will need the Environment ID for published content and the Preview API key for fetching drafts (optional). Both keys are located in the **Environment Settings -\> API keys** tab in Kontent.ai.

### Setting up credentials <a id="setting-up-credentials"></a>
[Section titled “Setting up credentials”](#setting-up-credentials)

To add your Kontent.ai credentials to Astro, create a `.env` file in the root of your project with the following variables:
*.env*

```ini
KONTENT_ENVIRONMENT_ID=YOUR_ENVIRONMENT_IDKONTENT_PREVIEW_API_KEY=YOUR_PREVIEW_API_KEY
```

Now, these environment variables can be used in your Astro project.
If you would like to get [TypeScript IntelliSense for these environment variables](/en/guides/environment-variables/#intellisense-for-typescript), you can create a new `env.d.ts` file in the `src/` directory and configure `ImportMetaEnv` like this:
*src/env.d.ts*

```ts
interface ImportMetaEnv {  readonly KONTENT_ENVIRONMENT_ID: string;  readonly KONTENT_PREVIEW_API_KEY: string;}
```

Your root directory should now include these new files:
- 

> **Directoriosrc/**

  - **env.d.ts**
- **.env**
- astro.config.mjs
- package.json

### Installing dependencies <a id="installing-dependencies"></a>
[Section titled “Installing dependencies”](#installing-dependencies)

To connect Astro with your Kontent.ai project, install the [Kontent.ai TypeScript SDK](https://github.com/kontent-ai/delivery-sdk-js):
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
  npm install @kontent-ai/delivery-sdk
```

*Terminal window*

```shell
  pnpm add @kontent-ai/delivery-sdk
```

*Terminal window*

```shell
  yarn add @kontent-ai/delivery-sdk
```

Next, create a new file called `kontent.ts` in the `src/lib/` directory of your Astro project.
*src/lib/kontent.ts*

```ts
import { createDeliveryClient } from "@kontent-ai/delivery-sdk";
export const deliveryClient = createDeliveryClient({    environmentId: import.meta.env.KONTENT_ENVIRONMENT_ID,    previewApiKey: import.meta.env.KONTENT_PREVIEW_API_KEY,});
```

This implementation creates a new `DeliveryClient` object using credentials from the `.env` file.
Finally, the root directory of your Astro project should now include these new files:
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - **kontent.ts**
  - env.d.ts
- .env
- astro.config.mjs
- package.json

### Fetching data <a id="fetching-data"></a>
[Section titled “Fetching data”](#fetching-data)

The `DeliveryClient` is now available to all components. To fetch content, use the `DeliveryClient` and method chaining to define your desired items. This example shows a basic fetch of blog posts and renders their titles in a list:
*src/pages/index.astro*

```text
---import { deliveryClient } from "../lib/kontent";
const blogPosts = await deliveryClient    .items()    .type("blogPost")    .toPromise()---<html lang="en">  <head>    <meta charset="utf-8" />    <meta name="viewport" content="width=device-width" />    <title>Astro</title>  </head>  <body>        <ul>        {blogPosts.data.items.map(blogPost => (            <li>{blogPost.elements.title.value}</li>        ))}        </ul>    </body></html>
```

You can find more querying options in the [Kontent.ai documentation](https://kontent.ai/learn/develop/hello-world/get-content/javascript).
## Making a blog with Astro and Kontent.ai <a id="making-a-blog-with-astro-and-kontentai"></a>
[Section titled “Making a blog with Astro and Kontent.ai”](#making-a-blog-with-astro-and-kontentai)

With the setup above, you are now able to create a blog that uses Kontent.ai as the source of content.
### Prerequisites <a id="prerequisites-1"></a>
[Section titled “Prerequisites”](#prerequisites-1)

1. **Kontent.ai project** - For this tutorial, using a blank project is recommended. If you already have some content types in your content model, you may use them, but you will need to modify the code snippets to match your content model.
2. **Astro project configured for content fetching from Kontent.ai** - see above for more details on how to set up an Astro project with Kontent.ai

### Setting up content model <a id="setting-up-content-model"></a>
[Section titled “Setting up content model”](#setting-up-content-model)

In Kontent.ai, navigate to **Content model** and create a new content type with the following fields and values:
- **Name:** Blog Post
- Elements:

  - Text field

    - **Name:** Title
    - **Element Required:** yes
  - Rich text field

    - **Name:** Teaser
    - **Element Required:** yes
    - **Allowed in this element:** only check Text
  - Rich text field

    - **Name:** Content
    - **Element Required:** yes
  - Date & time field

    - **Name:** Date
  - URL slug field

    - **Name:** URL slug
    - **Element Required:** yes
    - **Auto-generate from:** select “Title”

Then, click on **Save Changes**.
### Creating content <a id="creating-content"></a>
[Section titled “Creating content”](#creating-content)

Now, navigate to **Content & assets** tab and create a new content item of type **Blog Post**. Fill the fields using these values:
- **Content item name:** Astro
- **Title:** Astro is amazing
- **Teaser:** Astro is an all-in-one framework for building fast websites faster.
- **Content:** You can use JavaScript to implement the website functionality, but no client bundle is necessary.
- **Date & time:** select today
- **URL slug:** astro-is-amazing

When you’re finished, publish the blog post using the **Publish** button at the top.
*Note: Feel free to create as many blog posts as you like before moving to the next step.*
### Generating content model in TypeScript <a id="generating-content-model-in-typescript"></a>
[Section titled “Generating content model in TypeScript”](#generating-content-model-in-typescript)

Next, you’ll generate TypeScript types out of your content model.
First, install the [Kontent.ai JS model generator](https://github.com/kontent-ai/model-generator-js), [ts-node](https://github.com/TypeStrong/ts-node), and [dotenv](https://github.com/motdotla/dotenv):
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
  npm install @kontent-ai/model-generator ts-node dotenv
```

*Terminal window*

```shell
  pnpm add @kontent-ai/model-generator ts-node dotenv
```

*Terminal window*

```shell
  yarn add @kontent-ai/model-generator ts-node dotenv
```

Then, add the following script to package.json:
*package.json*

```json
{    ...    "scripts": {        ...        "regenerate:models": "ts-node --esm ./generate-models.ts"    },}
```

Because the types require structural information about your project that is not available in the public API, you also need to add a Content Management API key to the `.env` file. You can generate the key under **Environment settings -\> API keys -\> Management API**.
*.env*

```ini
KONTENT_ENVIRONMENT_ID=YOUR_ENVIRONMENT_IDKONTENT_PREVIEW_API_KEY=YOUR_PREVIEW_API_KEYKONTENT_MANAGEMENT_API_KEY=YOUR_MANAGEMENT_API_KEY
```

Finally, add the script `generate-models.ts` that configures the model generator to generate the models:
*generate-models.ts*

```ts
import { generateModelsAsync, textHelper } from '@kontent-ai/model-generator'import { rmSync, mkdirSync } from 'fs'
import * as dotenv from 'dotenv'dotenv.config()
const runAsync = async () => {  rmSync('./src/models', { force: true, recursive: true })  mkdirSync('./src/models')
  // change working directory to models  process.chdir('./src/models')
  await generateModelsAsync({    sdkType: 'delivery',    apiKey: process.env.KONTENT_MANAGEMENT_API_KEY ?? '',    environmentId: process.env.KONTENT_ENVIRONMENT_ID ?? '',    addTimestamp: false,    isEnterpriseSubscription: false,  })}
// Self-invocation async function;(async () => {  await runAsync()})().catch(err => {  console.error(err)  throw err})
```

Now, execute it:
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
  npm run regenerate:models
```

*Terminal window*

```shell
  pnpm run regenerate:models
```

*Terminal window*

```shell
  yarn run regenerate:models
```

### Displaying a list of blog posts <a id="displaying-a-list-of-blog-posts"></a>
[Section titled “Displaying a list of blog posts”](#displaying-a-list-of-blog-posts)

Now you’re ready to fetch some content. Go to the Astro page where you want to display a list of all blog posts, for example, the homepage `index.astro` in `src/pages`.
Fetch all blog posts in the frontmatter of the Astro page:
*src/pages/index.astro*

```text
---import { deliveryClient } from '../lib/kontent';import type { BlogPost } from '../models';import { contentTypes } from '../models/project/contentTypes';
const blogPosts = await deliveryClient    .items<BlogPost>    .type(contentTypes.blog_post.codename)    .toPromise()---
```

If you skipped the model generation, you can also use an untyped object and string literal to define the type:
```ts
const blogPosts = await deliveryClient    .items()    .type("blogPost")    .toPromise()
```

The fetch call will return a `response` object which contains a list of all blog posts in `data.items`. In the HTML section of the Astro page, you can use the `map()` function to list the blog posts:
*src/pages/index.astro*

```text
---import { deliveryClient } from '../lib/kontent';import type { BlogPost } from '../models';import { contentTypes } from '../models/project/contentTypes';
const blogPosts = await deliveryClient    .items<BlogPost>    .type(contentTypes.blogPost.codename)    .toPromise()---<html lang="en">    <head>        <meta charset="utf-8" />        <meta name="viewport" content="width=device-width" />        <title>Astro</title>    </head>    <body>        <h1>Blog posts</h1>        <ul>            {blogPosts.data.items.map(blogPost => (                <li>                    <a href={`/blog/${blogPost.elements.url_slug.value}/`} title={blogPost.elements.title.value}>                        {blogPost.elements.title.value}                    </a>                </li>            ))}        </ul>    </body></html>
```

### Generating individual blog posts <a id="generating-individual-blog-posts"></a>
[Section titled “Generating individual blog posts”](#generating-individual-blog-posts)

The last step of the tutorial is to generate detailed blog post pages.
#### Static site generation <a id="static-site-generation"></a>
[Section titled “Static site generation”](#static-site-generation)

In this section, you’ll use the [Static (SSG) Mode](/en/guides/routing/#static-ssg-mode) with Astro.
First, create a file `[slug].astro` in `/src/pages/blog/` which needs to export a function `getStaticPaths` that collects all data from the CMS:
*src/pages/blog/\[slug\].astro*

```text
---import { deliveryClient } from '../../lib/kontent';import type { BlogPost } from '../../models';import { contentTypes } from '../../models/project/contentTypes';
export async function getStaticPaths() {    const blogPosts = await deliveryClient        .items<BlogPost>()        .type(contentTypes.blog_post.codename)        .toPromise()}---
```

So far, the function fetches all blog posts from Kontent.ai. The code snippet is exactly the same as what you used on the home page.
Next, the function must export paths and data for each blog post. You named the file `[slug].astro`, so the param which represents the URL slug is called `slug`:
*src/pages/blog/\[slug\].astro*

```text
---import { deliveryClient } from '../../lib/kontent';import type { BlogPost } from '../../models';import { contentTypes } from '../../models/project/contentTypes';
export async function getStaticPaths() {    const blogPosts = await deliveryClient        .items<BlogPost>()        .type(contentTypes.blog_post.codename)        .toPromise()
    return blogPosts.data.items.map(blogPost => ({        params: { slug: blogPost.elements.url_slug.value },        props: { blogPost }    }))}---
```

The last part is to provide the HTML template and display each blog post:
*src/pages/blog/\[slug\].astro*

```text
---import { deliveryClient } from '../../lib/kontent';import type { BlogPost } from '../../models';import { contentTypes } from '../../models/project/contentTypes';
export async function getStaticPaths() {    const blogPosts = await deliveryClient        .items<BlogPost>()        .type(contentTypes.blog_post.codename)        .toPromise()
    return blogPosts.data.items.map(blogPost => ({        params: { slug: blogPost.elements.url_slug.value },        props: { blogPost }    }))}
const blogPost: BlogPost = Astro.props.blogPost---<html lang="en">    <head>        <meta charset="utf-8" />        <meta name="viewport" content="width=device-width" />        <title>{blogPost.elements.title.value}</title>    </head>    <body>        <article>            <h1>{blogPost.elements.title.value}</h1>            <Fragment set:html={blogPost.elements.teaser.value} />            <Fragment set:html={blogPost.elements.content.value} />            <time>{new Date(blogPost.elements.date.value ?? "")}</time>        </article>    </body></html>
```

Navigate to your Astro preview ([http://localhost:4321/blog/astro-is-amazing/](http://localhost:4321/blog/astro-is-amazing/) by default) to see the rendered blog post.
#### On-demand rendering <a id="on-demand-rendering"></a>
[Section titled “On-demand rendering”](#on-demand-rendering)

If your routes are [rendered on demand](/en/guides/on-demand-rendering/), you will use dynamic routes to fetch the page data from Kontent.ai.
Create a new file `[slug].astro` in `/src/pages/blog/` and add the following code. The data fetching is very similar to previous use cases but adds an `equalsFilter` that lets us find the right blog post based on the used URL:
*src/pages/blog/\[slug\].astro*

```text
---import { deliveryClient } from '../../lib/kontent';import type { BlogPost } from '../../models';import { contentTypes } from '../../models/project/contentTypes';
const { slug } = Astro.paramslet blogPost: BlogPost;try {    const data = await deliveryClient        .items<BlogPost>()        .equalsFilter(contentTypes.blog_post.elements.url_slug.codename, slug ?? '')        .type(contentTypes.blog_post.codename)        .limitParameter(1)        .toPromise()    blogPost = data.data.items[0]} catch (error) {    return Astro.redirect('/404')}---
```

If you’re not using generated types, you can instead use string literals to define the content item type and the filtered element codename:
```ts
const data = await deliveryClient        .items()        .equalsFilter("url_slug", slug ?? '')        .type("blog_post")        .limitParameter(1)        .toPromise()
```

Lastly, add the HTML code to render the blog post. This part is the same as with static generation:
*src/pages/blog/\[slug\].astro*

```text
---import { deliveryClient } from '../../lib/kontent';import type { BlogPost } from '../../models';import { contentTypes } from '../../models/project/contentTypes';
const { slug } = Astro.paramslet blogPost: BlogPost;try {    const data = await deliveryClient        .items<BlogPost>()        .equalsFilter(contentTypes.blog_post.elements.url_slug.codename, slug ?? '')        .type(contentTypes.blog_post.codename)        .limitParameter(1)        .toPromise()    blogPost = data.data.items[0]} catch (error) {    return Astro.redirect('/404')}---<html lang="en">    <head>        <meta charset="utf-8" />        <meta name="viewport" content="width=device-width" />        <title>{blogPost.elements.title.value}</title>    </head>    <body>        <article>            <h1>{blogPost.elements.title.value}</h1>            <Fragment set:html={blogPost.elements.teaser.value} />            <Fragment set:html={blogPost.elements.content.value} />            <time>{new Date(blogPost.elements.date.value ?? '')}</time>        </article>    </body></html>
```

### Publishing your site <a id="publishing-your-site"></a>
[Section titled “Publishing your site”](#publishing-your-site)

To deploy your website, visit the [deployment guides](/en/guides/deploy/) and follow the instructions for your preferred hosting provider.
#### Rebuild on Kontent.ai changes <a id="rebuild-on-kontentai-changes"></a>
[Section titled “Rebuild on Kontent.ai changes”](#rebuild-on-kontentai-changes)

If your project is using Astro’s default static mode, you will need to set up a webhook to trigger a new build when your content changes. If you are using Netlify or Vercel as your hosting provider, you can use its webhook feature to trigger a new build from Kontent.ai events.
##### Netlify <a id="netlify"></a>
[Section titled “Netlify”](#netlify)

To set up a webhook in Netlify:
1. Go to your site dashboard and click on **Build & deploy**.
2. Under the **Continuous Deployment** tab, find the **Build hooks** section and click on **Add build hook**.
3. Provide a name for your webhook and select the branch you want to trigger the build on. Click on **Save** and copy the generated URL.

##### Vercel <a id="vercel"></a>
[Section titled “Vercel”](#vercel)

To set up a webhook in Vercel:
1. Go to your project dashboard and click on **Settings**.
2. Under the **Git** tab, find the **Deploy Hooks** section.
3. Provide a name for your webhook and the branch you want to trigger the build on. Click **Add** and copy the generated URL.

##### Adding a webhook to Kontent.ai <a id="adding-a-webhook-to-kontentai"></a>
[Section titled “Adding a webhook to Kontent.ai”](#adding-a-webhook-to-kontentai)

In the [Kontent.ai app](https://kontent.ai/learn/docs/webhooks/javascript), go to **Environment settings -\> Webhooks**. Click on **Create new webhook** and provide a name for your new webhook. Paste in the URL you copied from Netlify or Vercel and select which events should trigger the webhook. By default, for rebuilding your site when published content changes, you only need **Publish** and **Unpublish** events under **Delivery API triggers**. When you’re finished, click on Save.
Now, whenever you publish a new blog post in Kontent.ai, a new build will be triggered and your blog will be updated.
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