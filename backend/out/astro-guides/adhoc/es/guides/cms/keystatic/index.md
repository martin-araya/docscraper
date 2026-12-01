---
title: Keystatic y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/keystatic
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.449655Z'
content_hash: 42b409e786c57282cd8429341a48fa5bd619195c0e15a984312e9a8b422b3105
breadcrumbs: []
parent: null
order: 40
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.449655+00:00'
---

# Keystatic y Astro <a id="_top"></a>

[Keystatic](https://keystatic.com/) es un sistema de gestión de contenidos headless de código abierto que te permite estructurar tu contenido y sincronizarlo con GitHub.
## Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

- Un proyecto de Astro existente [con un adaptador configurado](/es/guides/on-demand-rendering/).

## Instalación de dependencias <a id="instalación-de-dependencias"></a>
[Sección titulada «Instalación de dependencias»](#instalación-de-dependencias)

Añade las integraciones de Markdoc (para entradas de contenido) y React (para el panel de administración de Keystatic) a tu proyecto de Astro, utilizando el comando `` astro add `` para tu gestor de paquetes.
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
						

*Ventana de terminal*

```shell
npx astro add react markdoc
```

*Ventana de terminal*

```shell
pnpm astro add react markdoc
```

*Ventana de terminal*

```shell
yarn astro add react markdoc
```

También necesitarás dos paquetes de Keystatic:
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
						

*Ventana de terminal*

```shell
npm install @keystatic/core @keystatic/astro
```

*Ventana de terminal*

```shell
pnpm add @keystatic/core @keystatic/astro
```

*Ventana de terminal*

```shell
yarn add @keystatic/core @keystatic/astro
```

## Añadiendo la integración de Astro <a id="añadiendo-la-integración-de-astro"></a>
[Sección titulada «Añadiendo la integración de Astro»](#añadiendo-la-integración-de-astro)

Añade la integración de Astro desde `@keystatic/astro` en tu archivo de configuración de Astro:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config'
import react from '@astrojs/react'import markdoc from '@astrojs/markdoc'import keystatic from '@keystatic/astro'
// https://astro.build/configexport default defineConfig({  integrations: [react(), markdoc(), keystatic()],  output: 'static',})
```

## Creando un archivo de configuración de Keystatic <a id="creando-un-archivo-de-configuración-de-keystatic"></a>
[Sección titulada «Creando un archivo de configuración de Keystatic»](#creando-un-archivo-de-configuración-de-keystatic)

Se requiere un archivo de configuración de Keystatic para definir tu esquema de contenido. Este archivo también te permitirá conectar un proyecto a un repositorio de GitHub específico (si decides hacerlo).
Crea un archivo llamado `keystatic.config.ts` en la raíz del proyecto y añade el siguiente código para definir tanto tu tipo de almacenamiento (`local`) como una única colección de contenido (`posts`):
*keystatic.config.ts*

```ts
import { config, fields, collection } from '@keystatic/core';
export default config({  storage: {    kind: 'local',  },
  collections: {    posts: collection({      label: 'Posts',      slugField: 'title',      path: 'src/content/posts/*',      format: { contentField: 'content' },      schema: {        title: fields.slug({ name: { label: 'Title' } }),        content: fields.markdoc({          label: 'Content',        }),      },    }),  },});
```

Keystatic ahora está configurado para gestionar tu contenido según tu esquema.
## Ejecutando Keystatic localmente <a id="ejecutando-keystatic-localmente"></a>
[Sección titulada «Ejecutando Keystatic localmente»](#ejecutando-keystatic-localmente)

Para abrir el panel de administración de Keystatic, inicia el servidor de desarrollo de Astro:
*Ventana de terminal*

```bash
npm run dev
```

Visita `http://127.0.0.1:4321/keystatic` en el navegador para ver la interfaz de administración de Keystatic en funcionamiento.
## Creando una nueva publicación <a id="creando-una-nueva-publicación"></a>
[Sección titulada «Creando una nueva publicación»](#creando-una-nueva-publicación)

1. En el panel de administración de Keystatic, haz clic en la colección “Posts”.
2. Usa el botón para crear una nueva publicación. Añade el título “My First Post” y algo de contenido, luego guarda la publicación.
3. Esta publicación ahora debería ser visible desde tu colección “Posts”. Puedes ver y editar tus publicaciones individuales desde esta página del panel de control.
4. Regresa para ver los archivos de tu proyecto de Astro. Ahora encontrarás un nuevo archivo `.mdoc` dentro del directorio `src/content/posts` para esta nueva publicación:
Directoriosrc/
Directoriocontent/
Directorioposts/
**my-first-post.mdoc**
5. Navega a ese archivo en tu editor de código y verifica que puedes ver el contenido Markdown que ingresaste. Por ejemplo:

*src/content/posts/my-first-post.mdoc*

```markdown
---title: My First Post---
This is my very first post. I am **super** excited!
```

## Renderizando contenido de Keystatic <a id="renderizando-contenido-de-keystatic"></a>
[Sección titulada «Renderizando contenido de Keystatic»](#renderizando-contenido-de-keystatic)

[Consulta y muestra tus publicaciones y colecciones (EN)](/es/guides/content-collections/#querying-build-time-collections), tal como lo harías en cualquier proyecto de Astro.
### Mostrando una lista de colecciones <a id="mostrando-una-lista-de-colecciones"></a>
[Sección titulada «Mostrando una lista de colecciones»](#mostrando-una-lista-de-colecciones)

El siguiente ejemplo muestra una lista de cada título de publicación, con un enlace a la página de la publicación individual.
*src/pages/posts/index.astro*

```text
---import { getCollection } from 'astro:content'
const posts = await getCollection('posts')---<ul>  {posts.map(post => (    <li>      <a href={`/posts/${post.id}`}>{post.data.title}</a>    </li>  ))}</ul>
```

### Mostrando una sola entrada <a id="mostrando-una-sola-entrada"></a>
[Sección titulada «Mostrando una sola entrada»](#mostrando-una-sola-entrada)

Para mostrar contenido de una publicación individual, puedes [renderizar tu contenido a HTML (EN)](/es/guides/content-collections/#rendering-body-content) usando el componente `` <Content /> ``:
*src/pages/posts/my-first-post.astro*

```text
---import { getEntry, render } from "astro:content";
const post = await getEntry("posts", "my-first-post");if (!post) {  throw new Error("Post not found");}const { Content } = await render(post);---
<main>  <h1>{post.data.title}</h1>  <Content /></main>
```

Para obtener más información sobre cómo consultar, filtrar y mostrar el contenido de tus colecciones, y más, consulta la [documentación completa sobre colecciones de contenido (EN)](/es/guides/content-collections/).
## Desplegando Keystatic + Astro <a id="desplegando-keystatic--astro"></a>
[Sección titulada «Desplegando Keystatic + Astro»](#desplegando-keystatic--astro)

Para desplegar tu sitio web, visita nuestras [guías de despliegue](/es/guides/deploy/) y sigue las instrucciones de tu proveedor de alojamiento preferido.
También es probable que desees [conectar Keystatic a GitHub](https://keystatic.com/docs/connect-to-github) para poder gestionar el contenido en la instancia desplegada del proyecto.
## Recursos Oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos Oficiales»](#recursos-oficiales)

- Consulta [la guía oficial de Keystatic](https://keystatic.com/docs/installation-astro)
- [Plantilla de inicio de Keystatic](https://github.com/Thinkmill/keystatic/tree/main/templates/astro)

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