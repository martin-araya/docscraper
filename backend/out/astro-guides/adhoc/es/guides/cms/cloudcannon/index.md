---
title: CloudCannon & Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/cloudcannon
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.057329Z'
content_hash: c627163e3a744dba8d89ba46f07e5fd66ac99c137d2710571e42451852d7eb94
breadcrumbs: []
parent: null
order: 21
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.057329+00:00'
---

# CloudCannon & Astro <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
[CloudCannon](https://cloudcannon.com) is a Git-based headless content management system that provides a visual editor for your content and UI components, providing a rich, live editing experience.
## Integrating with Astro <a id="integrating-with-astro"></a>
[Section titled “Integrating with Astro”](#integrating-with-astro)

This guide will describe the process of configuring CloudCannon as a CMS for Astro using the CloudCannon Site Dashboard.
The Site Dashboard provides you with an organized view of your Astro files and the ability to edit them using:
- A  for an interactive preview of your site, allowing you to edit directly on the page.
- A  for WYSIWYG rich text editing in a minimal view.
- A  for managing structured data files and markup.

You can also configure role-based access to a minimal , an in-browser code editor for making minor changes to the source code of your files.
## Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

1. A CloudCannon account. If you don’t have an account, you can [sign up with CloudCannon](https://app.cloudcannon.com/register).
2. An existing Astro project stored locally, or on one of CloudCannon’s supported Git providers: GitHub, GitLab, or Bitbucket. If you do not have an existing project, you can start with CloudCannon’s [Astro Component Starter](https://astro-component-starter.cc).

## Configure a new CloudCannon Site <a id="configure-a-new-cloudcannon-site"></a>
[Section titled “Configure a new CloudCannon Site”](#configure-a-new-cloudcannon-site)

The following steps will configure a new CloudCannon Site from your dashboard. This Site will connect to an existing Astro repository and allow you to manage and edit your content with CloudCannon’s WYSIWYG text editor.
1. In your CloudCannon Organization Home page, create a new Site.
2. Authenticate your Git provider and select the Astro repository you want to connect to.
3. Choose a name for your Site, then CloudCannon will create the Site and start syncing your files.
4. Follow CloudCannon’s guided tasks in your Site dashboard for completing your Site setup, including creating a CloudCannon configuration file (`cloudcannon.config.yml`).
5. Configure how CloudCannon looks and behaves for editors by adding configuration to your CloudCannon config file. You can make edits using CloudCannon’s [Configuration Mode](https://cloudcannon.com/documentation/articles/what-is-configuration-mode/), or you can add config manually yourself in a code editor.
6. Turn off Configuration Mode to return to the editing interface for content creators. Your configuration file will be saved back to your repository with the rest of your files.

You can now explore your Site Dashboard to see your Astro site’s content files and edit them with the  (e.g. `.md`, `.mdx`),  (e.g. `.yml`, `.json`), and  (e.g. `.astro`) as appropriate.
You may also want to take advantage of some CloudCannon features, such as [organizing your files into collections](#cloudcannon-collections-and-schemas), [creating CloudCannon schemas](#create-a-cloudcannon-schema-for-a-collection), and setting up your project for .
For more detailed instructions, see [CloudCannon’s Getting Started Guide](https://cloudcannon.com/documentation/guides/getting-started-with-cloudcannon/).
## CloudCannon collections and schemas <a id="cloudcannon-collections-and-schemas"></a>
[Section titled “CloudCannon collections and schemas”](#cloudcannon-collections-and-schemas)

If you use [Astro’s content collections](/en/guides/content-collections/), then you will be familiar with CloudCannon’s concepts of collections (used for organization/navigation in your Site Dashboard) and schemas (used to define the format of new content entries).
Your CloudCannon Site Dashboard allows you to organize your Astro project’s pages and content into collections: groups of related files with a similar format. This allows you to see similar types of content together for ease of editing and makes your content files easy to navigate, sort, and filter.
### Create a CloudCannon schema for a collection <a id="create-a-cloudcannon-schema-for-a-collection"></a>
[Section titled “Create a CloudCannon schema for a collection”](#create-a-cloudcannon-schema-for-a-collection)

To ensure that the data properties of your CloudCannon entries match the Zod validation `schema` defined in your content collection, you can create a [CloudCannon schema](https://cloudcannon.com/documentation/articles/what-is-a-schema/) (a blank template document for creating a new entry). Creating a template schema can ensure that any new documents created in CloudCannon will have the properties required by your content collection and avoid type errors in your project. Your CloudCannon schema can also include default values to start new documents, such as an author name for a single-person blog.
The following example will create a CloudCannon schema based on an Astro content collection (`blog`) for blog posts written in Markdown. This schema will be available when [creating a new entry](#creating-a-new-entry) from the CloudCannon “Posts” collection:
1. Create a folder at `.cloudcannon/schemas/` if it does not already exist.
2. Add an existing blank file in this folder to be used as a default blog post template. The name is unimportant, but the file must have the same file extension as your Astro content collection entries (e.g. `post.md`).
3. Provide the necessary frontmatter fields required by your content collection’s schema. You do not need to provide any values for these, but any content you do include will be automatically included when a new entry is created. These are fields that will be available in the sidebar of your Content Editor.
The following example schema for a blog post has placeholders for the title, author, and date:

*.cloudcannon/schemas/post.md*

```markdown
---title:author:date:---
```
4. In your CloudCannon configuration file’s `collections_config` property, add the file path to your schema under the CloudCannon collection under the “Posts” collection.

*cloudcannon.config.yml*

```yml
collections_config:  posts:    path: content/blog    name: Posts    icon: post_add    schemas:      default:        path: .cloudcannon/schemas/post.md        name: Blog Post Entry
```

## Creating a new entry <a id="creating-a-new-entry"></a>
[Section titled “Creating a new entry”](#creating-a-new-entry)

In your CloudCannon Site Dashboard, you can create new content using the “Add” button. You will be able to select an entry type from the schemas you have defined in `cloudcannon.config.yml`, depending on which collection you are currently in.
You can also upload files to CloudCannon, or create new files directly in your Astro project. When you save your Site changes, new files created in either location will be synchronized and available in both CloudCannon and your Astro project.
The following example will create a new blog post from the CloudCannon Site Dashboard “Posts” collection using the `post.md` template schema created to satisfy the `blog` Astro content collection:
1. In the CloudCannon Site Dashboard, navigate to the collection representing the kind of content you want to add. For example, navigate to the “Posts” collection to add a new blog post.
2. Use the “Add” button to create a new post. If you have configured CloudCannon’s `post.md` schema, then you can choose the default blog post entry to create a new post.
3. Fill in the necessary fields in the sidebar of your Content Editor (e.g. `title`, `author`, `date`), and post content and save your post.
4. This post is saved locally in CloudCannon and should now be visible from your Site Dashboard in your “Posts” collection. You can view and edit all your individual posts from this dashboard page.
5. When you are ready to commit this new post back to your Astro repository, select “Save” in the Site navigation sidebar from your Site Dashboard. This will show you all unsaved changes made to your site since your last commit back to your repository and allow you to review and select which ones to save or discard.
6. Return to view your Astro project files and pull new changes from git. You will now find a new `.md` file inside the specified directory for this new post, for example:
Directoriosrc/
Directoriocontent/
Directorioblog/
**my-new-post.md**
7. Navigate to that file in your code editor and verify that you can see the Markdown content you entered. For example:

```markdown
---title: My New Postauthor: Sarahdate: 2025-11-12---
This is my very first post created in CloudCannon. I am **super** excited!
```

## Rendering CloudCannon content <a id="rendering-cloudcannon-content"></a>
[Section titled “Rendering CloudCannon content”](#rendering-cloudcannon-content)

Use Astro’s Content Collections API to [query and display your posts and collections](/en/guides/content-collections/#querying-build-time-collections), just as you would in any Astro project.
### Displaying a collection list <a id="displaying-a-collection-list"></a>
[Section titled “Displaying a collection list”](#displaying-a-collection-list)

The following example displays a list of each post title, with a link to an individual post page.
*src/pages/blog.astro*

```text
---import { getCollection } from 'astro:content';
const posts = await getCollection('blog');---<ul>  {posts.map(post => (    <li>      <a href={`/posts/${post.id}`}>{post.data.title}</a>    </li>  ))}</ul>
```

### Displaying a single entry <a id="displaying-a-single-entry"></a>
[Section titled “Displaying a single entry”](#displaying-a-single-entry)

To display content from an individual post, you can [`render()` your content to HTML](/en/guides/content-collections/#rendering-body-content) using the `` <Content /> `` component:
*src/pages/blog/my-first-post.astro*

```text
---import { getEntry, render } from 'astro:content';
const entry = await getEntry('blog', 'my-first-post');if (!entry) {  throw new Error('Blog post not found');}const { Content } = await render(entry);---
<main>  <h1>{entry.data.title}</h1>  <p>By: {entry.data.author}</p>  <Content /></main>
```

For more information on querying, filtering, displaying your collections content, and more, see the full content [collections documentation](/en/guides/content-collections/).
## Deploying CloudCannon + Astro <a id="deploying-cloudcannon--astro"></a>
[Section titled “Deploying CloudCannon + Astro”](#deploying-cloudcannon--astro)

[CloudCannon offers free web hosting](https://cloudcannon.com/documentation/articles/what-is-web-hosting/) as part of all of its plans, which uses Cloudflare under the hood. However, you can host with almost any hosting provider that can deploy from a Git repository.
To deploy your website, visit our [deployment guides](/en/guides/deploy/) and follow the instructions for your preferred hosting provider.
## Configure Visual Editing <a id="configure-visual-editing"></a>

CloudCannon’s  allows you to see and edit text, images, and other content in a live, interactive preview of your site. These updates can be made using editable regions, data panels, and the sidebar.
Follow  (also available in your Site Dashboard). This will show you how to define  of your live preview by setting HTML `data-` attributes on DOM elements, or by inserting web components.
For example, the following template creates an editable `author` value that can be updated in the live preview:
```html
<p>By: <editable-text data-prop="author">{author}</editable-text></p>
```

### Visual Editing with components <a id="visual-editing-with-components"></a>

CloudCannon allows you to  for live re-rendering of Astro components in the Visual Editor. This gives you the same interactive editing experience for your Astro components.
1. Install the  package.




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Terminal window`` npm install @cloudcannon/editable-regions ``
	

	
	
		Terminal window`` pnpm add @cloudcannon/editable-regions ``
	

	
	
		Terminal window`` yarn add @cloudcannon/editable-regions ``
2. Add the `editableRegions` integration to your Astro config:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import editableRegions from "@cloudcannon/editable-regions/astro-integration";
export default defineConfig({  // ...  integrations: [editableRegions()],  // ...});
```
3. Follow . This tells CloudCannon that those components should be bundled for client-side use in the Visual Editor.
4. Add the appropriate attributes to your components for visual editing. For example, the following `CTA.astro` component properties, such as description and button color, can be updated in CloudCannon’s Visual Editor:

*src/components/CTA.astro*

```text
---const { description, link, buttonText, buttonColor } = Astro.props;---
<p data-editable="text" data-prop="description">{description}</p><a href={link}>    <span data-editable="text" data-prop="buttonText" style={`background-color: ${buttonColor}`}>{buttonText}</span></a>
```

## Agent Skills for CloudCannon <a id="agent-skills-for-cloudcannon"></a>
[Section titled “Agent Skills for CloudCannon”](#agent-skills-for-cloudcannon)

CloudCannon has published an [open-source set of skills for AI coding agents](https://github.com/CloudCannon/agent-skills). They handle new Astro site migrations for you: auditing your content, writing the config, adding visual editing with editable regions, and verifying the build. The skills are composable, so you can choose to run a full migration or pull in just one piece, like adding visual editing to an Astro site that’s already on CloudCannon.
1. Run `` npx skills add CloudCannon/agent-skills --all `` in the root of your project
2. Open your project in your AI coding agent
3. Ask the agent to migrate your site to CloudCannon:

```plaintext
Migrate this site to CloudCannon using the migrating-to-cloudcannon skill. If the skill is not found, look in .agents/, otherwise do not continue.
```

## Official Resources <a id="official-resources"></a>
[Section titled “Official Resources”](#official-resources)

- [CloudCannon: The Astro CMS](https://cloudcannon.com/astro-cms/)
- [Astro Component Starter](https://astro-component-starter.cc/)
- [Astro Jetstream Template](https://cloudcannon.com/templates/jetstream/?ssg=astro)
- [Astro Sendit Template](https://cloudcannon.com/templates/sendit/?ssg=astro)
- [Agent Skills for Astro and CloudCannon](https://github.com/CloudCannon/agent-skills)
- Video: [Getting started with Astro and CloudCannon CMS: WYSIWYG blogging](https://www.youtube.com/watch?v=VCbZV-SCr20)
- Video: [Using CloudCannon’s configuration mode](https://www.youtube.com/watch?v=3OOyYcPD46Y)
- Video: [Visually edit your Astro site](https://www.youtube.com/watch?v=RMbPsyJ5Gms)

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