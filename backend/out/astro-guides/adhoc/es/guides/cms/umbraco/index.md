---
title: Umbraco y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/umbraco
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.838770Z'
content_hash: dfd464086ca97266dd680c32638c0056e17240a9f265556c3526148e3a1c52e9
breadcrumbs: []
parent: null
order: 58
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.838770+00:00'
---

# Umbraco y Astro <a id="_top"></a>

[Umbraco CMS](https://umbraco.com/) es un CMS de código abierto basado en ASP.NET Core. Por defecto, Umbraco utiliza páginas Razor para su front-end, pero puede usarse como un CMS headless.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

En esta sección usarás la [API de Entrega de Contenido](https://docs.umbraco.com/umbraco-cms/reference/content-delivery-api) nativa de Umbraco para proporcionar contenido a tu proyecto Astro.
### Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para empezar, necesitarás tener lo siguiente:
1. **Un proyecto Astro** - Si aún no tienes un proyecto Astro, nuestra [guía de instalación](/es/install-and-setup/) te ayudará a comenzar en poco tiempo.
2. **Un proyecto Umbraco (v12+)** - Si aún no tienes un proyecto Umbraco, consulta esta [guía de instalación](https://docs.umbraco.com/umbraco-cms/fundamentals/setup/install/).

### Configuración de la API de Entrega de Contenido <a id="configuración-de-la-api-de-entrega-de-contenido"></a>
[Sección titulada «Configuración de la API de Entrega de Contenido»](#configuración-de-la-api-de-entrega-de-contenido)

Para habilitar la API de Entrega de Contenido, actualiza el archivo `appsettings.json` de tu proyecto Umbraco:
*appsettings.json*

```json
{  "Umbraco": {    "CMS": {      "DeliveryApi": {        "Enabled": true,        "PublicAccess": true      }    }  }}
```

Puedes configurar opciones adicionales según sea necesario, como acceso público, claves API, tipos de contenido permitidos, autorización de membresía y más. Consulta la [documentación de la API de Entrega de Contenido de Umbraco](https://docs.umbraco.com/umbraco-cms/reference/content-delivery-api) para más información.
### Obtención de Datos <a id="obtención-de-datos"></a>
[Sección titulada «Obtención de Datos»](#obtención-de-datos)

Usa una llamada `fetch()` a la API de Entrega de Contenido para acceder a tu contenido y hacerlo disponible para tus componentes Astro.
El siguiente ejemplo muestra una lista de artículos obtenidos, incluyendo propiedades como la fecha del artículo y el contenido.
*src/pages/index.astro*

```text
---const res = await fetch('http://localhost/umbraco/delivery/api/v2/content?filter=contentType:article');const articles = await res.json();---<h1>Astro + Umbraco 🚀</h1>{  articles.items.map((article: any) => (      <h1>{article.name}</h1>      <p>{article.properties.articleDate}</p>      <div set:html={article.properties.content?.markup}></div>  ))}
```
Lee más sobre [obtención de datos en Astro](/es/guides/data-fetching/).

## Creación de un blog con Umbraco y Astro <a id="creación-de-un-blog-con-umbraco-y-astro"></a>
[Sección titulada «Creación de un blog con Umbraco y Astro»](#creación-de-un-blog-con-umbraco-y-astro)

### Prerrequisitos <a id="prerrequisitos-1"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos-1)

- **Un proyecto Astro** - Si aún no tienes un proyecto Astro, nuestra [guía de instalación](/es/install-and-setup/) te ayudará a comenzar en poco tiempo.
- **Un proyecto Umbraco (v12+)** con la API de Entrega de Contenido habilitada - Sigue esta [guía de instalación](https://docs.umbraco.com/umbraco-cms/fundamentals/setup/install/) para crear un nuevo proyecto.

### Creación de entradas de blog en Umbraco <a id="creación-de-entradas-de-blog-en-umbraco"></a>
[Sección titulada «Creación de entradas de blog en Umbraco»](#creación-de-entradas-de-blog-en-umbraco)

Desde el [backoffice de Umbraco](https://docs.umbraco.com/umbraco-cms/fundamentals/backoffice), crea un Tipo de Documento para un artículo de blog simple llamado ‘Article’.
1. Configura tu Tipo de Documento ‘Article’ con las siguientes propiedades:

  - Title (Tipo de Datos: Textstring)
  - Article Date (Tipo de Datos: Date Picker)
  - Content (Tipo de Datos: Richtext Editor)
2. Activa “Allow as root” a `true` en el tipo de documento ‘Article’.
3. Desde la sección “Content” en el backoffice de Umbraco, [crea y publica tu primera entrada de blog](https://docs.umbraco.com/umbraco-cms/fundamentals/data/defining-content). Repite el proceso tantas veces como quieras.

Para más información, mira una [guía en video sobre cómo crear Tipos de Documento](https://www.youtube.com/watch?v=otRuIkN80qM).
### Mostrar una lista de entradas de blog en Astro <a id="mostrar-una-lista-de-entradas-de-blog-en-astro"></a>
[Sección titulada «Mostrar una lista de entradas de blog en Astro»](#mostrar-una-lista-de-entradas-de-blog-en-astro)

Crea una carpeta `src/layouts/`, luego añade un nuevo archivo `Layout.astro` con el siguiente código:
*src/layouts/Layout.astro*

```text
------<!DOCTYPE html><html lang="es"><head>    <meta charset="utf-8">    <title>Mi Blog con Astro y Umbraco</title></head><body>    <main>        <slot />    </main></body></html>
```

Tu proyecto ahora debería contener los siguientes archivos:
- 

> **Directoriosrc/**

  - 

> **Directorio**layouts/****

    - **Layout.astro**
  - 

> **Directoriopages/**

    - index.astro

Para crear una lista de entradas de blog, primero usa `fetch` para llamar al endpoint `content` de la API de Entrega de Contenido y filtrar por contentType ‘article’. Los objetos de artículo incluirán las propiedades y el contenido establecidos en el CMS. Luego puedes recorrer los artículos y mostrar cada título con un enlace a su artículo.
Reemplaza el contenido predeterminado de `index.astro` con el siguiente código:
*src/pages/index.astro*

```text
---import Layout from '../layouts/Layout.astro';const res = await fetch('http://localhost/umbraco/delivery/api/v2/content?filter=contentType:article');const articles = await res.json();---<Layout>  <h2>Artículos del Blog</h2>  {        articles.items.map((article: any) => (            <div>                <h3>{article.properties.title}</h3>                <p>{article.properties.articleDate}</p>                <a href={article.route.path}>Leer más</a>            </div>        ))    }</Layout>
```

### Generación de entradas de blog individuales <a id="generación-de-entradas-de-blog-individuales"></a>
[Sección titulada «Generación de entradas de blog individuales»](#generación-de-entradas-de-blog-individuales)

Crea el archivo `[...slug].astro` en la raíz del directorio `/pages/`. Este archivo se utilizará para [generar las páginas de blog individuales dinámicamente](/es/guides/routing/#rutas-din%C3%A1micas).
Ten en cuenta que la propiedad `params`, que genera la ruta URL de la página, contiene `article.route.path` de la obtención de la API. De manera similar, la propiedad `props` debe incluir el `article` completo para que puedas acceder a toda la información en tu entrada del CMS.
Añade el siguiente código a `[...slug].astro` que creará tus páginas de entradas de blog individuales:
*src/pages/\[...slug\].astro*

```text
---import Layout from '../layouts/Layout.astro';
export async function getStaticPaths() {    let data = await fetch("http://localhost/umbraco/delivery/api/v2/content?filter=contentType:article");    let articles = await data.json();
    return articles.items.map((article: any) => ({        params: { slug: article.route.path },        props: { article: article },    }));}
const { article } = Astro.props;---
<Layout>  <h1>{article.properties.title}</h1>  <p>{article.properties.articleDate}</p>  <div set:html={article.properties.content?.markup}></div></Layout>
```

Tu proyecto ahora debería contener los siguientes archivos:
- 

> **Directoriosrc/**

  - 

> **Directoriolayouts/**

    - Layout.astro
  - 

> **Directoriopages/**

    - index.astro
    - **\[…slug\].astro**

Con el servidor de desarrollo en ejecución, ahora deberías poder ver tu contenido creado en Umbraco en la vista previa de tu navegador de tu proyecto Astro. ¡Felicidades! 🚀
## Publicación de tu sitio <a id="publicación-de-tu-sitio"></a>
[Sección titulada «Publicación de tu sitio»](#publicación-de-tu-sitio)

Para desplegar tu sitio, visita nuestras [guías de despliegue](/es/guides/deploy/) y sigue las instrucciones para tu proveedor de alojamiento preferido.
## Desarrollo local, HTTPS y certificados SSL autofirmados <a id="desarrollo-local-https-y-certificados-ssl-autofirmados"></a>
[Sección titulada «Desarrollo local, HTTPS y certificados SSL autofirmados»](#desarrollo-local-https-y-certificados-ssl-autofirmados)

Si estás utilizando el endpoint HTTPS de Umbraco localmente, cualquier consulta `fetch` resultará en `` fetch failed `` con el código `DEPTH_ZERO_SELF_SIGNED_CERT`. Esto se debe a que Node (sobre el cual está construido Astro) no aceptará certificados autofirmados por defecto. Para evitar esto, usa el endpoint HTTP de Umbraco para desarrollo local.
Alternativamente, puedes establecer `NODE_TLS_REJECT_UNAUTHORIZED=0` en un archivo `env.development` y actualizar `astro.config.js` como se muestra:
*.env.development*

```ini
NODE_TLS_REJECT_UNAUTHORIZED=0
```

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { loadEnv } from "vite";
const { NODE_TLS_REJECT_UNAUTHORIZED } = loadEnv(process.env.NODE_ENV, process.cwd(), "");process.env.NODE_TLS_REJECT_UNAUTHORIZED = NODE_TLS_REJECT_UNAUTHORIZED;// https://astro.build/configexport default defineConfig({});
```

Este método se describe con más detalle en esta [publicación de blog que muestra cómo configurar tu proyecto para certificados autofirmados](https://kjac.dev/posts/jamstack-for-free-with-azure-and-cloudflare/), con un [repositorio adjunto](https://github.com/kjac/UmbracoAzureCloudflare).
## Documentación Oficial <a id="documentación-oficial"></a>
[Sección titulada «Documentación Oficial»](#documentación-oficial)

- [API de Entrega de Contenido - Documentación de Umbraco](https://docs.umbraco.com/umbraco-cms/reference/content-delivery-api)

## Recursos de la Comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la Comunidad»](#recursos-de-la-comunidad)

- [Sitios web Astro-nómicamente Eficientes usando la API de Entrega de Contenido - Louis Richardson](https://24days.in/umbraco-cms/2023/sustainable-performant/astronomically-performant/)
- [Generando un cliente OpenAPI TypeScript desde la API de Entrega de Contenido de Umbraco - Rick Butterfield](https://rickbutterfield.dev/blog/typescript-openapi-umbraco-content-delivery/)
- [Jamstack Gratis Con Azure Y CloudFlare - Kenn Jacobsen](https://kjac.dev/posts/jamstack-for-free-with-azure-and-cloudflare/)
- [Blog rápido y sencillo con Astro y Umbraco - Kenn Jacobsen](https://kjac.dev/posts/quick-n-dirty-blog-with-astro-and-umbraco/)
- [Charla: Hornear, No Freír - Astro y La API de Entrega de Contenido - Adam Prendergast](https://www.youtube.com/watch?v=zNxqI25dtx4)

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