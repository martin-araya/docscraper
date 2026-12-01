---
title: Flotiq y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/flotiq
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.836279Z'
content_hash: 7d631ed58d586c6a269cb8e0b95187e14d4366bf1f1aef687288d7e2d9b34c37
breadcrumbs: []
parent: null
order: 32
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.836279+00:00'
---

# Flotiq y Astro <a id="_top"></a>

[Flotiq](https://flotiq.com?utm_campaign=flotiq_at_astro_headless_cms&utm_medium=referral&utm_source=astro) es un CMS headless diseñado para varios frontends, como sitios estáticos, aplicaciones móviles y web. Desarrolladores y creadores de contenido gestionan y entregan contenido a través de APIs basadas en REST y GraphQL.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

Esta guía utilizará la API del CMS headless Flotiq con un proyecto Astro para mostrar contenido en tu sitio web.
### Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para comenzar, necesitarás:
1. **Un proyecto Astro** - Puedes crear un nuevo proyecto usando el comando `` npm create astro@latest ``.
2. **Una cuenta de Flotiq** - Si no tienes una cuenta, .
3. **Clave API de solo lectura de Flotiq** - Averigua [cómo obtener tu clave](https://flotiq.com/docs/API/?utm_campaign=flotiq_at_astro_headless_cms&utm_medium=referral&utm_source=astro).

### Configuración de las variables de entorno <a id="configuración-de-las-variables-de-entorno"></a>
[Sección titulada «Configuración de las variables de entorno»](#configuración-de-las-variables-de-entorno)

Agrega la clave API de solo lectura de tu cuenta de Flotiq al archivo `.env` en la raíz de tu proyecto Astro:
*.env*

```ini
FLOTIQ_API_KEY=__TU_CLAVE_API_DE_FLOTIQ__
```

### Definición de un Tipo de Contenido en Flotiq <a id="definición-de-un-tipo-de-contenido-en-flotiq"></a>
[Sección titulada «Definición de un Tipo de Contenido en Flotiq»](#definición-de-un-tipo-de-contenido-en-flotiq)

Primero, necesitas definir un ejemplo de [Definición de Tipo de Contenido](https://flotiq.com/docs/panel/content-types/?utm_campaign=flotiq_at_astro_headless_cms&utm_medium=referral&utm_source=astro) en Flotiq para almacenar datos.
Inicia sesión en tu cuenta de Flotiq y crea una Definición de Tipo de Contenido personalizada con la siguiente configuración de ejemplo de `` Publicación de Blog ``:
- **Etiqueta**: Publicación de Blog
- **Nombre de API**: blogpost
- **Campos**:

  - **Título**: texto, requerido
  - **Slug**: texto, requerido
  - **Contenido**: texto enriquecido, requerido

Luego, crea uno o más ejemplos de [Objetos de Contenido](https://flotiq.com/docs/panel/ContentObjects/?utm_campaign=flotiq_at_astro_headless_cms&utm_medium=referral&utm_source=astro) utilizando este tipo `` Publicación de Blog ``.
### Instalación del SDK de TypeScript de Flotiq <a id="instalación-del-sdk-de-typescript-de-flotiq"></a>
[Sección titulada «Instalación del SDK de TypeScript de Flotiq»](#instalación-del-sdk-de-typescript-de-flotiq)

Para conectar tu proyecto con Flotiq, instala el [SDK de Flotiq](https://github.com/flotiq/flotiq-api-ts) utilizando el administrador de paquetes de tu elección:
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
						

*Ventana de terminal*

```sh
npm install flotiq-api-ts
```

*Ventana de terminal*

```sh
pnpm add flotiq-api-ts
```

*Ventana de terminal*

```sh
yarn add flotiq-api-ts
```

A continuación, configura el SDK utilizando tus credenciales. Crea un nuevo archivo llamado `flotiq.ts` dentro del directorio `src/lib` de tu proyecto:
*src/lib/flotiq.ts*

```ts
import { FlotiqApi } from "flotiq-api-ts";
export const flotiq = new FlotiqApi(import.meta.env.FLOTIQ_API_KEY);
```

Esta configuración ahora se puede utilizar en todo tu proyecto.
### Obtención y visualización de datos de Flotiq <a id="obtención-y-visualización-de-datos-de-flotiq"></a>
[Sección titulada «Obtención y visualización de datos de Flotiq»](#obtención-y-visualización-de-datos-de-flotiq)

1. Obtén los datos de `` Publicación de Blog `` en una página Astro usando la API personalizada de tu contenido `BlogpostAPI`:

*src/pages/index.astro*

```text
---import { flotiq } from "../lib/flotiq";
const posts = await flotiq.BlogpostAPI.list();---
```
2. Muestra el contenido en tu plantilla Astro. Tendrás acceso al `title`, `slug` y `content` de tus publicaciones, así como a otros datos de publicación `internal`:

*src/pages/index.astro*

```text
---import { flotiq } from "../lib/flotiq";
const posts = await flotiq.BlogpostAPI.list();---
<html lang="en">  <head>    <title>Astro</title>  </head>  <body>    {      posts.data?.map((post) => (        <section>          <a href={`/posts/${post.slug}`}>            <h2>{post.title}</h2>          </a>          <div>{post.internal?.createdAt}</div>          <div set:html={post.content} />        </section>      ))    }  </body></html>
```
3. Inicia el servidor de desarrollo y visita la vista previa de tu página en `http://localhost:4321` para ver la lista de tus publicaciones de blog. Cada publicación se vinculará a una página que aún no existe. Estas se crearán en el siguiente paso.

### Generación de páginas individuales <a id="generación-de-páginas-individuales"></a>
[Sección titulada «Generación de páginas individuales»](#generación-de-páginas-individuales)

Astro admite la pre-renderización de todas tus páginas por adelantado o la creación de rutas bajo demanda cuando se solicitan. Sigue las instrucciones para la [generación de sitios estáticos](#generaci%C3%B3n-de-sitios-est%C3%A1ticos) o el [renderizado bajo demanda](#renderizado-bajo-demanda) para construir las rutas de página para tus publicaciones de blog.
#### Generación de sitios estáticos <a id="generación-de-sitios-estáticos"></a>
[Sección titulada «Generación de sitios estáticos»](#generación-de-sitios-estáticos)

En el modo de generación de sitios estáticos (SSG), utiliza el método `getStaticPaths()` para obtener todas las rutas de publicación de blog posibles desde Flotiq.
1. Crea un nuevo archivo `[slug].astro` en el directorio `/src/pages/posts/`. Obtén todas las publicaciones de blog y devuélvelas dentro del método `getStaticPaths()`:

*src/pages/posts/\[slug\].astro*

```text
---import type { Blogpost } from "flotiq-api-ts";import { flotiq } from "../../lib/flotiq";
export async function getStaticPaths() {  const posts = await flotiq.BlogpostAPI.list();  return (    posts.data?.map((post) => ({      params: { slug: post.slug },      props: post,    })) || []  );}---
```
2. Agrega la plantilla para mostrar una publicación individual:

*src/pages/posts/\[slug\].astro*

```text
---import type { Blogpost } from "flotiq-api-ts";import { flotiq } from "../../lib/flotiq";
export async function getStaticPaths() {  const posts = await flotiq.BlogpostAPI.list();  return (    posts.data?.map((post) => ({      params: { slug: post.slug },      props: post,    })) || []  );}const post: Blogpost = Astro.props;---
<html lang="en">  <title>{post.title}</title>  <body>    <h1>{post.title}</h1>    <div set:html={post.content} />  </body></html>
```
3. Visita `http://localhost:4321` y haz clic en una publicación de blog vinculada en tu lista. Ahora podrás navegar a la página de la publicación individual.

#### Renderizado bajo demanda <a id="renderizado-bajo-demanda"></a>
[Sección titulada «Renderizado bajo demanda»](#renderizado-bajo-demanda)

Si estás utilizando el modo [SSR](/es/guides/on-demand-rendering/), necesitarás obtener una sola publicación basada en su `slug`.
1. Crea un nuevo archivo `[slug].astro` en el directorio `/src/pages/posts/`. Obtén la publicación por su campo `slug`, incluyendo la lógica para mostrar una página 404 cuando no se encuentra la ruta:

*src/pages/posts/\[slug\].astro*

```text
---import type { Blogpost } from "flotiq-api-ts";import { flotiq } from "../../lib/flotiq";
const { slug } = Astro.params;let post: Blogpost;
const blogpostList = await flotiq.BlogpostAPI.list({  filters: JSON.stringify({    slug: {      type: "equals",      filter: slug,    },  }),  limit: 1,});
if (blogpostList.data?.[0]) {  post = blogpostList.data[0];} else {  return Astro.redirect("/404");}---
```
2. Agrega la plantilla para mostrar una publicación individual:

*src/pages/posts/\[slug\].astro*

```text
---import type { Blogpost } from "flotiq-api-ts";import { flotiq } from "../../lib/flotiq";
const { slug } = Astro.params;let post: Blogpost;
const blogpostList = await flotiq.BlogpostAPI.list({  filters: JSON.stringify({    slug: {      type: "equals",      filter: slug,    },  }),  limit: 1,});
if (blogpostList.data?.[0]) {  post = blogpostList.data[0];} else {  return Astro.redirect("/404");}---
<html lang="en">  <title>{post.title}</title>  <body>    <h1>{post.title}</h1>    <div set:html={post.content} />  </body></html>
```
3. Visita `http://localhost:4321` y haz clic en una publicación de blog vinculada en tu lista. Ahora podrás navegar a la página de la publicación individual.

### Actualización del SDK después de cambios en el tipo de contenido <a id="actualización-del-sdk-después-de-cambios-en-el-tipo-de-contenido"></a>
[Sección titulada «Actualización del SDK después de cambios en el tipo de contenido»](#actualización-del-sdk-después-de-cambios-en-el-tipo-de-contenido)

Cuando se utiliza el SDK de TypeScript de Flotiq (`flotiq-api-ts`), todos tus tipos de datos se asignan con precisión al proyecto Astro.
Si realizas cambios en la estructura de tus tipos de contenido (como agregar un nuevo campo o modificar uno existente), deberás actualizar el SDK para asegurarte de que tu proyecto refleje las últimas actualizaciones del modelo.
Para hacer esto, ejecuta el comando de reconstrucción para tu administrador de paquetes:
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

```sh
npm rebuild flotiq-api-ts
```

*Ventana de terminal*

```sh
pnpm rebuild flotiq-api-ts
```

*Ventana de terminal*

```sh
yarn rebuild flotiq-api-ts// para yarn v1 (Classic):// yarn add flotiq-api-ts
```

Esto actualizará el SDK, alineando los tipos de objetos, los campos y los métodos de la API con tu modelo de datos actual.
## Publicación de tu sitio <a id="publicación-de-tu-sitio"></a>
[Sección titulada «Publicación de tu sitio»](#publicación-de-tu-sitio)

Para desplegar tu sitio web, visita las [guías de despliegue](/es/guides/deploy/) de Astro y sigue las instrucciones para tu proveedor de alojamiento preferido.
### Volver a desplegar en cambios de Flotiq <a id="volver-a-desplegar-en-cambios-de-flotiq"></a>
[Sección titulada «Volver a desplegar en cambios de Flotiq»](#volver-a-desplegar-en-cambios-de-flotiq)

Para actualizar tu sitio publicado, configura Flotiq para enviar un webhook a tu proveedor de alojamiento para activar una reconstrucción cada vez que cambie tu contenido.
En Flotiq, puedes definir en qué tipo de contenido y eventos debe activarse, y configurarlo en consecuencia. Consulta la [documentación de Webhooks de Flotiq](https://flotiq.com/docs/panel/webhooks/async-co-webhook/?utm_campaign=flotiq_at_astro_headless_cms&utm_medium=referral&utm_source=astro) para obtener más detalles.
## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- [Documentación de Flotiq](https://flotiq.com/docs/?utm_campaign=flotiq_at_astro_headless_cms&utm_medium=referral&utm_source=astro)

## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

- [Flotiq x Astro](https://maciekpalmowski.dev/blog/flotiq-cms-astro/) por Maciek Palmowski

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