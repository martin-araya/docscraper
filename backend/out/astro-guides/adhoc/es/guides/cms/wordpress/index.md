---
title: Headless WordPress & Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/wordpress
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.731605Z'
content_hash: 3cabe51cb200d3487d143f399af8507fdc075a11ec3e98922ce67d218b4a17bf
breadcrumbs: []
parent: null
order: 60
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.731605+00:00'
---

# Headless WordPress & Astro <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
[WordPress](https://wordpress.org/) is a content management system that includes its own frontend, but can also be used as a headless CMS to provide content to your Astro project.
## Integrating with Astro <a id="integrating-with-astro"></a>
[Section titled “Integrating with Astro”](#integrating-with-astro)

WordPress comes with a built-in [WordPress REST API](https://developer.wordpress.org/rest-api/) to connect your WordPress data to Astro. You can optionally install [WPGraphQL](https://wordpress.org/plugins/wp-graphql/) or [Gato GraphQL](https://wordpress.org/plugins/gatographql/) on your site to use GraphQL.
### Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

To get started, you will need to have the following:
1. **An Astro project** - If you don’t have an Astro project yet, our [Installation guide](/en/install-and-setup/) will get you up and running in no time.
2. **A WordPress site** - Your site’s REST API is `[YOUR_SITE]/wp-json/wp/v2/` and is available by default with any WordPress site. It is also possible to [set up WordPress on a local environment](https://wordpress.org/support/article/installing-wordpress-on-your-own-computer/).

### Setting up Credentials <a id="setting-up-credentials"></a>
[Section titled “Setting up Credentials”](#setting-up-credentials)

Your WordPress REST API is available to external requests for data fetching without authentication by default. This does not allow users to modify your data or site settings and allows you to use your data in your Astro project without any credentials.
You may choose to [require authentication](https://developer.wordpress.org/rest-api/frequently-asked-questions/#require-authentication-for-all-requests) if necessary.
### Fetching Data <a id="fetching-data"></a>
[Section titled “Fetching Data”](#fetching-data)

Fetch your WordPress data through your site’s unique REST API URL and the route for your content. (For a blog, this will commonly be `posts`.) Then, you can render your data properties using Astro’s `set:html={}` directive.
For example, to display a list of post titles and their content:
*src/pages/index.astro*

```text
---const res = await fetch("https://[YOUR-SITE]/wp-json/wp/v2/posts");const posts = await res.json();---<h1>Astro + WordPress 🚀</h1>{  posts.map((post: any) => (      <h2 set:html={post.title.rendered} />      <p set:html={post.content.rendered} />  ))}
```

The WordPress REST API includes [global parameters](https://developer.wordpress.org/rest-api/using-the-rest-api/global-parameters/) such as `_fields` and `_embed`.
A large quantity of data is available to you via this API, so you may wish to only fetch certain fields. You can restrict your response by adding the [`_fields`](https://developer.wordpress.org/rest-api/using-the-rest-api/global-parameters/#_fields) parameter to the API URL, for example: `[YOUR-SITE]/wp/v2/posts?_fields=author,id,excerpt,title,link`
The API can also return content related to your post, such as a link to the parent post, or to comments on the post. You can add the [`_embed`](https://developer.wordpress.org/rest-api/using-the-rest-api/global-parameters/#_embed) parameter to the API URL (e.g. `[YOUR-SITE]/wp/v2/posts?_embed`) to indicate to the server that the response should include these embedded resources.
## Building a blog with WordPress and Astro <a id="building-a-blog-with-wordpress-and-astro"></a>
[Section titled “Building a blog with WordPress and Astro”](#building-a-blog-with-wordpress-and-astro)

This example fetches data from the public WordPress API of [https://norian.studio/dinosaurs/](https://norian.studio/dinosaurs/). This WordPress site stores information about individual dinosaurs under the `dinos` route, just as a blog would store individual blog posts under the `posts` route.
This example shows how to reproduce this site structure in Astro: an index page that lists dinosaurs with links to dynamically-generated individual dinosaur pages.
### Displaying a list of WordPress posts <a id="displaying-a-list-of-wordpress-posts"></a>
[Section titled “Displaying a list of WordPress posts”](#displaying-a-list-of-wordpress-posts)

The page `src/pages/index.astro` lists each dinosaur, with a description and link to its own page.
- 

> **Directoriosrc/**

  - 

> **Directoriopages/**

    - **index.astro**
    - 

> **Directoriodinos/**

      - \[slug\].astro
- astro.config.mjs
- package.json

Fetching via the API returns an object that includes the properties:
- `title.rendered` - Contains the HTML rendering of the title of the post.
- `content.rendered` - Contains the HTML rendering of the content of the post.
- `slug` - Contains the slug of the post. (This provides the link to the dynamically-generated individual dinosaur pages.)

*/src/pages/index.astro*

```text
---import Layout from "../layouts/Layout.astro";
let res = await fetch("https://norian.studio/wp-json/wp/v2/dinos");let posts = await res.json();---
<Layout title="Dinos!">  <section>    <h1>List of Dinosaurs</h1>    {      posts.map((post: any) => (        <article>          <h2>            <a href={`/dinos/${post.slug}/`} set:html={post.title.rendered} />          </h2>          <Fragment set:html={post.content.rendered} />        </article>      ))    }  </section></Layout>
```

### Using the WordPress API to generate pages <a id="using-the-wordpress-api-to-generate-pages"></a>
[Section titled “Using the WordPress API to generate pages”](#using-the-wordpress-api-to-generate-pages)

The page `src/pages/dinos/[slug].astro` [dynamically generates a page](/en/guides/routing/#dynamic-routes) for each dinosaur.
*/src/pages/dinos/\[slug\].astro*

```text
---import Layout from "../../layouts/Layout.astro";
const { slug } = Astro.params;
let res = await fetch(`https://norian.studio/wp-json/wp/v2/dinos?slug=${slug}`);let [post] = await res.json();
// The getStaticPaths() is required for static Astro sites.// If using SSR, you will not need this function.export async function getStaticPaths() {  let data = await fetch("https://norian.studio/wp-json/wp/v2/dinos");  let posts = await data.json();
  return posts.map((post: any) => ({    params: { slug: post.slug },    props: { post: post },  }));}---
<Layout title={post.title.rendered}>  <article>    <h1 set:html={post.title.rendered} />    <Fragment set:html={post.content.rendered} />  </article></Layout>
```

### Returning embedded resources <a id="returning-embedded-resources"></a>
[Section titled “Returning embedded resources”](#returning-embedded-resources)

The `_embed` query parameter instructs the server to return related (embedded) resources.
*src/pages/dinos/\[slug\].astro*

```text
---const { slug } = Astro.params;
let res = await fetch(`https://norian.studio/wp-json/wp/v2/dinos?slug=${slug}&_embed`);let [post] = await res.json();---
```

The `_embedded['wp:featuredmedia']['0'].media_details.sizes.medium.source_url` property is returned, and can be used to display the featured image on each dinosaur page. (Replace `medium` with your desired image size.)
*/src/pages/dinos/\[slug\].astro*

```text
<Layout title={post.title.rendered}>  <article>    <img src={post._embedded['wp:featuredmedia']['0'].media_details.sizes.medium.source_url} />    <h1 set:html={post.title.rendered} />    <Fragment set:html={post.content.rendered} />  </article></Layout>
```

### Publishing your site <a id="publishing-your-site"></a>
[Section titled “Publishing your site”](#publishing-your-site)

To deploy your site visit our [deployment guides](/en/guides/deploy/) and follow the instructions for your preferred hosting provider.
## Community Resources <a id="community-resources"></a>
[Section titled “Community Resources”](#community-resources)

		[
			Introduction to Astro + WordPress
		](https://dev.to/bngmnn/leveraging-wordpress-as-a-headless-cms-for-your-astro-website-a-comprehensive-guide-a4d)
		
	

		[
			Astro + WPGraphQL for more secure WordPress sites
		](https://www.youtube.com/watch?v=fWxn-r83ygQ)
		
	

		[
			Shattering Headless WordPress Build Times with Astro's Content Layer API
		](https://andrewkepson.com/blog/headless-wordpress/build-time-astro-content-layer-api/)
		
	

		[
			How to Set Up a Headless WordPress Site with Astro
		](https://dev.to/mathiasahlgren/how-to-set-up-a-headless-wordpress-site-with-astro-3a2h)
		
	

		[
			Build a static site with WordPress and Astro
		](https://kinsta.com/blog/wordpress-astro/)
		
	

		[
			Going Headless WordPress with Astro
		](https://www.youtube.com/watch?v=MP2TR6Z_YTc)
		
	

		[
			Leveraging WordPress as a Headless CMS for Your Astro Website: API Configuration & Data Fetching
		](https://medium.com/@bangemann.dev/configure-wordpress-rest-api-setup-data-fetching-4af5161095f6)
		
	

		[
			WordPress Headless with Astro - Installing Astro and Fetching posts with WP-GraphQL
		](https://www.youtube.com/watch?v=2PSqABrME28)
		
	

		[
			Make a Headless WordPress Site with Astro
		](https://www.youtube.com/watch?v=54U7dVmhyxE)
		
	

		[
			WPEngine Astro Headless WordPress Starter Demo
		](https://www.youtube.com/watch?v=BcoxZZIfESI)
		
	

		[
			Headless WordPress with Astro – Build a Simple Blog from Scratch with Tailwind CSS
		](https://fullstackdigital.io/blog/headless-wordpress-with-astro-build-a-simple-blog/)
		
	

		[
			Building an E-commerce Website with Headless WordPress and Astro
		](https://shaxadd.medium.com/building-an-e-commerce-website-with-headless-wordpress-and-astro-2712d8c8b735)
		
	

		[
			Building an Astro Website with WordPress as a Headless CMS
		](https://blog.openreplay.com/building-an-astro-website-with-wordpress-as-a-headless-cms/)
		
	

		[
			Your client clicks Publish. Then what? Automatic rebuilds for headless WordPress and Astro
		](https://cms.blue/rebuilds/)
		
	

		[
			Building with Astro x WordPress
		](https://www.youtube.com/watch?v=Jstqgklvfnc)
		
	

		[
			Astro and WordPress as an API
		](https://darko.io/posts/wp-as-an-api/)
		
	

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