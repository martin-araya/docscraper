---
title: Hashnode & Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/hashnode
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:38.175568Z'
content_hash: e671acd8fa6bf550018dfe5ccaabd696d86d1f3a1b779fd35a9cfed04b004f3c
breadcrumbs: []
parent: null
order: 37
license: null
source_type: file
extracted_at: '2026-11-30T21:39:38.175568+00:00'
---

# Hashnode & Astro <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
[Hashnode](https://hashnode.com/) is a hosted CMS that allows you to create a blog or publication.
## Integrating with Astro <a id="integrating-with-astro"></a>
[Section titled “Integrating with Astro”](#integrating-with-astro)

The [Hashnode Public API](https://apidocs.hashnode.com/) is a GraphQL API that allows you to interact with Hashnode. This guide uses [`graphql-request`](https://github.com/jasonkuhrt/graphql-request), a minimal GraphQL client that works well with Astro, to bring your Hashnode data into your Astro project.
### Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

To get started you will need to have the following:
1. **An Astro project** - If you don’t have an Astro project yet, our [Installation guide](/en/install-and-setup/) will get you up and running in no time.
2. **A Hashnode site** - You can create free personal site by visiting [Hashnode](https://hashnode.com/).

### Installing dependencies <a id="installing-dependencies"></a>
[Section titled “Installing dependencies”](#installing-dependencies)

Install the `graphql-request` package using the package manager of your choice:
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
npm install graphql-request
```

*Terminal window*

```shell
pnpm add graphql-request
```

*Terminal window*

```shell
yarn add graphql-request
```

## Making a blog with Astro and Hashnode <a id="making-a-blog-with-astro-and-hashnode"></a>
[Section titled “Making a blog with Astro and Hashnode”](#making-a-blog-with-astro-and-hashnode)

This guide uses [`graphql-request`](https://github.com/jasonkuhrt/graphql-request), a minimal GraphQL client that works well with Astro, to bring your Hashnode data into your Astro project.
### Prerequisites <a id="prerequisites-1"></a>
[Section titled “Prerequisites”](#prerequisites-1)

1. A Hashnode Blog
2. An Astro project integrated with the [graphql-request](https://github.com/jasonkuhrt/graphql-request) package installed.

This example will create an index page that lists posts with links to dynamically-generated individual post pages.
### Fetching Data <a id="fetching-data"></a>
[Section titled “Fetching Data”](#fetching-data)

1. To fetch your site’s data with the `graphql-request` package, make a `src/lib` directory and create two new files `client.ts` & `schema.ts`:
Directoriosrc/
Directoriolib/
**client.ts****schema.ts**Directoriopages/
index.astroastro.config.mjspackage.json
2. Initialize an API instance with the GraphQLClient using the URL from your Hashnode Website.

*src/lib/client.ts*

```ts
import { gql, GraphQLClient } from "graphql-request";import type { AllPostsData, PostData } from "./schema";
export const getClient = () => {  return new GraphQLClient("https://gql.hashnode.com")}
const myHashnodeURL = "astroplayground.hashnode.dev";
export const getAllPosts = async () => {  const client = getClient();
  const allPosts = await client.request<AllPostsData>(    gql`      query allPosts {        publication(host: "${myHashnodeURL}") {          id          title          posts(first: 20) {            pageInfo{              hasNextPage              endCursor            }            edges {              node {                id                author{                  name                  profilePicture                }                title                subtitle                brief                slug                coverImage {                  url                }                tags {                  name                  slug                }                publishedAt                readTimeInMinutes              }            }          }        }      }    `  );
  return allPosts;};

export const getPost = async (slug: string) => {  const client = getClient();
  const data = await client.request<PostData>(    gql`      query postDetails($slug: String!) {        publication(host: "${myHashnodeURL}") {          id          post(slug: $slug) {            id            author{              name              profilePicture            }            publishedAt            title            subtitle            readTimeInMinutes            content{              html            }            tags {              name              slug            }            coverImage {              url            }          }        }      }    `,    { slug: slug }  );
  return data.publication.post;};
```
3. Configure `schema.ts` to define the shape of the data returned from the Hashnode API.

*src/lib/schema.ts*

```ts
import { z } from "astro/zod";
export const PostSchema = z.object({    id: z.string(),    author: z.object({        name: z.string(),        profilePicture: z.string(),        }),    publishedAt: z.string(),    title: z.string(),    subtitle: z.string(),    brief: z.string(),    slug: z.string(),    readTimeInMinutes: z.number(),    content: z.object({        html: z.string(),    }),    tags: z.array(z.object({        name: z.string(),        slug: z.string(),    })),    coverImage: z.object({        url: z.string(),    }),})
export const AllPostsDataSchema = z.object({    id: z.string(),    publication: z.object({        title: z.string(),        posts: z.object({            pageInfo: z.object({                hasNextPage: z.boolean(),                endCursor: z.string(),            }),            edges: z.array(z.object({                node: PostSchema,            })),        }),    }),})
export const PostDataSchema = z.object({    id: z.string(),    publication: z.object({        title: z.string(),        post: PostSchema,    }),})
export type Post = z.infer<typeof PostSchema>export type AllPostsData = z.infer<typeof AllPostsDataSchema>export type PostData = z.infer<typeof PostDataSchema>
```

### Displaying a list of posts <a id="displaying-a-list-of-posts"></a>
[Section titled “Displaying a list of posts”](#displaying-a-list-of-posts)

Fetching via `getAllPosts()` returns an array of objects containing the properties for each post such as:
- `title` - the title of the post
- `brief` - the HTML rendering of the content of the post
- `coverImage.url` - the source URL of the featured image of the post
- `slug` - the slug of the post

Use the `posts` array returned from the fetch to display a list of blog posts on the page.
*src/pages/index.astro*

```text
---import { getAllPosts } from '../lib/client';
const data = await getAllPosts();const allPosts = data.publication.posts.edges;
---
<html lang="en">    <head>        <title>Astro + Hashnode</title>    </head>    <body>
        {            allPosts.map((post) => (                <div>                    <h2>{post.node.title}</h2>                    <p>{post.node.brief}</p>                    <img src={post.node.coverImage.url} alt={post.node.title} />                    <a href={`/post/${post.node.slug}`}>Read more</a>                </div>            ))        }    </body></html>
```

### Generating pages <a id="generating-pages"></a>
[Section titled “Generating pages”](#generating-pages)

1. Create the page `src/pages/post/[slug].astro` to [dynamically generate a page](/en/guides/routing/#dynamic-routes) for each post.
Directoriosrc/
Directoriolib/
client.tsschema.tsDirectoriopages/
index.astroDirectoriopost/
**\[slug\].astro**astro.config.mjspackage.json
2. Import and use `getAllPosts()` and `getPost()` to fetch the data from Hashnode and generate individual page routes for each post.

*src/pages/post/\[slug\].astro*

```text
---import { getAllPosts, getPost } from '../../lib/client';

export async function getStaticPaths() {  const data = await getAllPosts();  const allPosts = data.publication.posts.edges;  return allPosts.map((post) => {    return {      params: { slug: post.node.slug },    }  })}const { slug } = Astro.params;const post = await getPost(slug);
---
```
3. Create the template for each page using the properties of each `post` object. The example below shows the post title and reading time, then the full post content:

*src/pages/post/\[slug\].astro*

```text
---import { getAllPosts, getPost } from '../../lib/client';

export async function getStaticPaths() {  const data = await getAllPosts();  const allPosts = data.publication.posts.edges;  return allPosts.map((post) => {    return {      params: { slug: post.node.slug },    }  })}const { slug } = Astro.params;const post = await getPost(slug);
---<!DOCTYPE html><html lang="en">    <head>        <title>{post.title}</title>    </head>    <body>        <img src={post.coverImage.url} alt={post.title} />
        <h1>{post.title}</h1>        <p>{post.readTimeInMinutes} min read</p>
        <Fragment set:html={post.content.html} />    </body></html>
```

### Publishing your site <a id="publishing-your-site"></a>
[Section titled “Publishing your site”](#publishing-your-site)

To deploy your site visit our [deployment guide](/en/guides/deploy/) and follow the instructions for your preferred hosting provider.
## Community Resources <a id="community-resources"></a>
[Section titled “Community Resources”](#community-resources)

- [`astro-hashnode`](https://github.com/matthiesenxyz/astro-hashnode) on GitHub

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