---
title: Ghost y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/ghost
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.683713Z'
content_hash: 638370baf72c068faf2d07c40bca7f09f818db2496f8bb0b65e1d097d79b83f9
breadcrumbs: []
parent: null
order: 34
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.683713+00:00'
---

# Ghost y Astro <a id="_top"></a>

[Ghost](https://github.com/TryGhost/Ghost) es un sistema de gestión de contenido de código abierto, headless y construido en Node.js.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

En esta sección, usaremos la [API de contenido de Ghost](https://ghost.org/docs/content-api/) para traer tus datos a tu proyecto Astro.
### Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para comenzar, necesitarás lo siguiente:
1. **Un proyecto Astro** - Si aún no tienes un proyecto Astro, nuestra [guía de instalación](/es/install-and-setup/) te ayudará a comenzar en cuestión de minutos.
2. **Un sitio Ghost** - Se supone que tienes un sitio configurado con Ghost. Si no, puedes configurar uno en un [entorno local.](https://ghost.org/docs/install/local/)
3. **Llave API de contenido** - Puedes crear una integración en la sección `` Configuración > Integraciones `` de tu sitio. Desde allí puedes encontrar tu `` Llave API de contenido ``.

### Configuración de credenciales <a id="configuración-de-credenciales"></a>
[Sección titulada «Configuración de credenciales»](#configuración-de-credenciales)

Para agregar las credenciales de tu sitio a Astro, crea un archivo `.env` en la raíz de tu proyecto con la siguiente variable:
*.env*

```ini
CONTENT_API_KEY=TU_LLAVE_API
```

Ahora, deberías poder usar esta variable de entorno en tu proyecto.
Si quisieras tener IntelliSense para tu variable de entorno, puedes crear un archivo `env.d.ts` en el directorio `src/` y configurar `ImportMetaEnv` de la siguiente manera:
*src/env.d.ts*

```ts
interface ImportMetaEnv {  readonly CONTENT_API_KEY: string;}
```

Tu directorio raíz ahora debería incluir estos nuevos archivos:
- 

> **Directoriosrc/**

  - **env.d.ts**
- **.env**
- astro.config.mjs
- package.json

### Instalación de dependencias <a id="instalación-de-dependencias"></a>
[Sección titulada «Instalación de dependencias»](#instalación-de-dependencias)

Para conectar con Ghost, instala el `wrapper` oficial de la API de contenido [`@tryghost/content-api`](https://www.npmjs.com/package/@tryghost/content-api) usando el siguiente comando para tu gestor de paquetes preferido y opcionalmente un paquete útil que contiene definiciones de tipo si estás usando TypeScript:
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

```shell
npm install @tryghost/content-apinpm install --save @types/tryghost__content-api
```

*Ventana de terminal*

```shell
pnpm add @tryghost/content-apipnpm add --save-dev @types/tryghost__content-api
```

*Ventana de terminal*

```shell
yarn add @tryghost/content-apiyarn add --dev @types/tryghost__content-api
```

## Creando un blog con Astro y Ghost <a id="creando-un-blog-con-astro-y-ghost"></a>
[Sección titulada «Creando un blog con Astro y Ghost»](#creando-un-blog-con-astro-y-ghost)

Con la configuración anterior, ahora puedes crear un blog que use Ghost como CMS.
### Prerrequisitos <a id="prerrequisitos-1"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos-1)

1. Un blog Ghost
2. Un proyecto Astro integrado con la [API de contenido de Ghost](https://www.npmjs.com/package/@tryghost/content-api) - Consulta [integración con Astro](/es/guides/cms/ghost/#integraci%C3%B3n-con-astro) para obtener más detalles sobre cómo configurar un proyecto Astro con Ghost.

Este ejemplo creará una página de índice que enumere las publicaciones con enlaces a páginas de publicaciones individuales generadas dinámicamente.
### Obteniendo datos <a id="obteniendo-datos"></a>
[Sección titulada «Obteniendo datos»](#obteniendo-datos)

Puedes obtener los datos de tu sitio con el paquete de la API de contenido de Ghost.
Primero, crea un archivo `ghost.ts` dentro de un directorio `lib`.
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - **ghost.ts**
  - 

> **Directoriopages/**

    - index.astro
- astro.config.mjs
- package.json

Inicializa una instancia de API con la API de Ghost usando la llave API de la página de Integraciones del panel de control de Ghost.
*src/lib/ghost.ts*

```ts
import GhostContentAPI from '@tryghost/content-api';
// Crea una instancia de API con las credenciales del sitioexport const ghostClient = new GhostContentAPI({    url: 'http://127.0.0.1:2368', // Esto es la URL predeterminada si tu sitio se está ejecutando en un entorno local    key: import.meta.env.CONTENT_API_KEY,    version: 'v5.0',});
```

### Mostrando una lista de publicaciones <a id="mostrando-una-lista-de-publicaciones"></a>
[Sección titulada «Mostrando una lista de publicaciones»](#mostrando-una-lista-de-publicaciones)

La página `src/pages/index.astro` mostrará una lista de publicaciones, cada una con una descripción y un enlace a su propia página.
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - ghost.ts
  - 

> **Directoriopages/**

    - **index.astro**
- astro.config.mjs
- package.json

Importa `ghostClient()` en el frontmatter de Astro para usar el método `posts.browse()` para acceder a las publicaciones del blog de Ghost. Establece `` limit: all `` para recuperar todas las publicaciones.
*src/pages/index.astro*

```text
---import { ghostClient } from '../lib/ghost';const posts = await ghostClient.posts    .browse({        limit: 'all',    })    .catch((err) => {        console.error(err);    });---
```

Obteniendo los datos a través de la API de contenido devuelve un arreglo de objetos que contiene las [propiedades de cada publicación](https://ghost.org/docs/content-api/#posts) como:
- `title` - el título de la publicación
- `html` - la representación HTML del contenido de la publicación
- `feature_image` - la URL de origen de la imagen destacada de la publicación
- `slug` - el slug de la publicación

Usa el arreglo `posts` devuelto de la petición para mostrar una lista de publicaciones en la página.
*src/pages/index.astro*

```text
---import { ghostClient } from '../lib/ghost';const posts = await ghostClient.posts    .browse({        limit: 'all',    })    .catch((err) => {        console.error(err);    });---
<html lang="es">    <head>        <title>Astro + Ghost 👻</title>    </head>    <body>
        {            posts?.map((post) => (                <a href={`/post/${post.slug}`}>                    <h1> {post.title} </h1>                </a>            ))        }    </body></html>
```

### Generando páginas <a id="generando-páginas"></a>
[Sección titulada «Generando páginas»](#generando-páginas)

La página `src/pages/post/[slug].astro` [genera dinámicamente una página](/es/guides/routing/#rutas-din%C3%A1micas) para cada publicación.
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - ghost.ts
  - 

> **Directoriopages/**

    - index.astro
    - 

> **Directoriopost/**

      - **\[slug\].astro**
- astro.config.mjs
- package.json

Importa `ghostClient()` para acceder a las publicaciones del blog usando `posts.browse()` y devuelve una publicación como props a cada una de tus rutas dinámicas.
*src/pages/post/\[slug\].astro*

```text
---import { ghostClient } from '../../lib/ghost';
export async function getStaticPaths() {    const posts = await ghostClient.posts        .browse({            limit: 'all',        })        .catch((err) => {            console.error(err);        });
    return posts?.map((post) => {        return {            params: {                slug: post.slug,            },            props: {                post: post,            },        };    });}
const { post } = Astro.props;---
```

Crea la plantilla para cada página usando las propiedades de cada objeto `post`.
*src/pages/post/\[slug\].astro*

```text
---import { ghostClient } from '../../lib/ghost';export async function getStaticPaths() {    const posts = await ghostClient.posts        .browse({            limit: 'all',        })        .catch((err) => {            console.error(err);        });    return posts?.map((post) => {        return {            params: {                slug: post.slug,            },            props: {                post: post,            },        };    });}const { post } = Astro.props;---<!DOCTYPE html><html lang="es">    <head>        <title>{post.title}</title>    </head>    <body>        <img src={post.feature_image} alt={post.title} />
        <h1>{post.title}</h1>        <p>{post.reading_time} min read</p>
        <Fragment set:html={post.html} />    </body></html>
```

### Publicando tu sitio <a id="publicando-tu-sitio"></a>
[Sección titulada «Publicando tu sitio»](#publicando-tu-sitio)

Para desplegar tu sitio visita nuestra [guía de despliegue](/es/guides/deploy/) y sigue las instrucciones de tu proveedor de hosting preferido.
## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

		[
			Astro + Ghost + Tailwind CSS
		](https://andr.ec/posts/astro-ghost-blog/)
		
	

		[
			Building a Corporate site with Astro and Ghost
		](https://artabric.com/post/building-a-corporate-site-with-astro-and-ghost/)
		
	

		[
			astro-starter-ghost
		](https://github.com/PhilDL/astro-starter-ghost)
		
	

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