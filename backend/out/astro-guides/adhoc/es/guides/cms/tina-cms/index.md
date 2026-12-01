---
title: TinaCMS y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/tina-cms
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:43.154595Z'
content_hash: d610d57a90135a8239f712ecfd39b25acc9b0e6edd6d269327f48cd79d465b70
breadcrumbs: []
parent: null
order: 57
license: null
source_type: file
extracted_at: '2026-11-30T21:39:43.154595+00:00'
---

# TinaCMS y Astro <a id="_top"></a>

[TinaCMS](https://tina.io/) es un sistema de gestión de contenidos headless basado en Git.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

Para comenzar, necesitarás un proyecto Astro existente.
1. Ejecuta el siguiente comando para instalar Tina en tu proyecto Astro.




	
				
					
							[
								
								npm
							](#tab-panel-0-0)
						
							[
								
								pnpm
							](#tab-panel-0-1)
						
							[
								
								Yarn
							](#tab-panel-0-2)
						
				
			
	
	
	
		Ventana de terminal`` npx @tinacms/cli@latest init ``
	

	
	
		Ventana de terminal`` pnpm dlx @tinacms/cli@latest init ``
	

	
	
		Ventana de terminal`` yarn dlx @tinacms/cli@latest init ``
	


	






Una vez que esto haya finalizado, ahora deberías tener una carpeta `.tina` en la raíz de tu proyecto y un archivo `hello-world.md` generado en `content/posts`.

  - Cuando se te pida un Cloud ID, presiona `Enter` para omitirlo. Generarás uno más tarde si deseas usar Tina Cloud.
  - Cuando se te pregunte “¿Qué framework estás usando?”, elige **Other**.
  - Cuando se te pregunte dónde se almacenan los assets públicos, presiona `Enter`.
2. Cambia el script `dev` en `package.json`:




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		package.json`` {    "scripts": {        "dev": "astro dev",        "dev": "tinacms dev -c \"astro dev\""    }} ``
	

	
	
		package.json`` {    "scripts": {        "dev": "astro dev",        "dev": "tinacms dev -c \"astro dev\""    }} ``
	

	
	
		package.json`` {    "scripts": {        "dev": "astro dev",        "dev": "tinacms dev -c \"astro dev\""    }} ``
3. TinaCMS ahora está configurado en modo local. Prueba esto ejecutando el script `dev` y luego navegando a `/admin/index.html#/collections/post`.
Editar la publicación “Hello, World!” actualizará el archivo `content/posts/hello-world.md` en el directorio de tu proyecto.
4. Configura tus colecciones de Tina editando la propiedad `schema.collections` en `tina/config.ts`.
Por ejemplo, puedes agregar una propiedad obligatoria de frontmatter de “fecha de publicación” a tus publicaciones:

Aprende más sobre las colecciones de Tina [en la documentación de Tina](https://tina.io/docs/reference/collections/).

*tina/config.ts*

```js
import { defineConfig } from "tinacms";
// Tu proveedor de hosting probablemente expone esto como una variable de entornoconst branch = process.env.HEAD || process.env.VERCEL_GIT_COMMIT_REF || "main";
export default defineConfig({  branch,  clientId: null, // Obtén esto de tina.io  token: null, // Obtén esto de tina.io  build: {    outputFolder: "admin",    publicFolder: "public",  },  media: {    tina: {      mediaRoot: "images",      publicFolder: "public",    },  },  schema: {    collections: [      {        name: "posts",        label: "Publicaciones",        path: "src/content/posts",        format: 'mdx',        fields: [          {            type: "string",            name: "title",            label: "Título",            isTitle: true,            required: true,          },          {            type: "datetime",            name: "posted",            label: "Fecha de publicación",            required: true,          },          {            type: "rich-text",            name: "body",            label: "Contenido",            isBody: true,          },        ],      },    ],  },});
```
5. En producción, TinaCMS puede hacer commits de los cambios directamente en tu repositorio de GitHub. Para configurar TinaCMS para producción, puedes elegir usar [Tina Cloud](https://tina.io/docs/tinacloud) o autoalojar el [Tina Data Layer](https://tina.io/docs/self-hosted/overview/). Puedes [leer más sobre cómo registrarte en Tina Cloud](https://app.tina.io/register) en la documentación de Tina.

## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- [Guía de integración de TinaCMS con Astro](https://tina.io/docs/frameworks/astro/).

## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- [Plantilla de inicio de Astro y Tina con edición visual](https://github.com/dawaltconley/tina-astro) por Jeff See + Dylan Awalt-Conley
- [Uso de la optimización de imágenes de Astro con Tina](https://joschua.io/posts/2023/08/16/how-to-use-astro-assets-with-tina-cms/)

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