---
title: Prepr CMS y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/preprcms
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.513699Z'
content_hash: 7c9f2cd89932f048ea70bb23715d3598151d46fdccc3804b8aece965d09f1ba3
breadcrumbs: []
parent: null
order: 47
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.513699+00:00'
---

# Prepr CMS y Astro <a id="_top"></a>

[Prepr CMS](https://www.prepr.io/) es un CMS headless con personalización integrada.
## Integración con Astro <a id="integración-con-astro"></a>
[Sección titulada «Integración con Astro»](#integración-con-astro)

Prepr CMS proporciona una [API GraphQL](https://docs.prepr.io/reference/graphql/v1/overview) para conectar tus datos a Astro.
### Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para comenzar, necesitarás lo siguiente:
- Un proyecto de Astro nuevo o existente configurado para [renderizado bajo demanda](/es/guides/on-demand-rendering/).
- [Una cuenta gratuita de Prepr](https://signup.prepr.io/)
- [Un entorno de Prepr con publicaciones de blog existentes](https://docs.prepr.io/project-setup/setting-up-environments#create-an-environment). Estas publicaciones deben incluir un `title` y `content`. Otros campos son opcionales.

### Configuración de credenciales <a id="configuración-de-credenciales"></a>
[Sección titulada «Configuración de credenciales»](#configuración-de-credenciales)

Para agregar el endpoint de Prepr a tu proyecto de Astro, crea un archivo `.env` en la raíz de tu proyecto si aún no existe y agrega la siguiente variable:
*.env*

```ini
PREPR_ENDPOINT=YOUR_PREPR_API_URL
```

Encontrarás tu valor `YOUR_PREPR_API_URL` en la configuración de tu cuenta Prepr:
1. Ve a  **Settings \> Access tokens** para ver tus tokens de acceso de vista previa y producción.
2. Usa el valor **API URL** del token de acceso **GraphQL Production** para solo recuperar elementos de contenido publicados para tu sitio de Astro.

### Configuración del endpoint de Prepr <a id="configuración-del-endpoint-de-prepr"></a>
[Sección titulada «Configuración del endpoint de Prepr»](#configuración-del-endpoint-de-prepr)

Crea una nueva carpeta `src/lib/` y agrega un nuevo archivo llamado `prepr.js`. Aquí es donde configurarás el endpoint de Prepr. Agrega el siguiente código para obtener tus datos de Prepr CMS:
*src/lib/prepr.js*

```js
export async function Prepr(query, variables) {    const response = await fetch(import.meta.env.PREPR_ENDPOINT, {        method: 'POST',        headers: {            'Content-Type': 'application/json',        },        body: JSON.stringify({ query, variables }),    })    return response}
```

Tu directorio raíz ahora debería incluir estos archivos:
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - **prepr.js**
- **.env**
- astro.config.mjs
- package.json

### Obtención de datos <a id="obtención-de-datos"></a>
[Sección titulada «Obtención de datos»](#obtención-de-datos)

Obtendrás tus datos de Prepr escribiendo consultas para interactuar con su API GraphQL.
#### Crea una consulta GraphQL para recuperar tus artículos de blog: <a id="crea-una-consulta-graphql-para-recuperar-tus-artículos-de-blog"></a>
[Sección titulada «Crea una consulta GraphQL para recuperar tus artículos de blog:»](#crea-una-consulta-graphql-para-recuperar-tus-artículos-de-blog)

1. Crea una nueva carpeta `src/queries/` y agrega un archivo llamado `get-articles.js`.
2. Agrega la siguiente consulta a este archivo para recuperar todos los artículos:

*src/queries/get-articles.js*

```js
const GetArticles = `query {    Articles {      items {        _id        _slug        title    }  }}`export default GetArticles
```
3. Para mostrar una lista enlazada de tus publicaciones de blog en una página, importa y ejecuta tu consulta, incluyendo el endpoint de Prepr. Luego tendrás acceso a todos los títulos de tus publicaciones y sus slugs para renderizar en la página. (En el siguiente paso, [crearás páginas individuales para tus publicaciones de blog](#creaci%C3%B3n-de-p%C3%A1ginas-individuales-para-publicaciones-de-blog).)

*src/pages/index.astro*

```text
---import Layout from "../layouts/Layout.astro";import { Prepr } from "../lib/prepr.js";import GetArticles from "../queries/get-articles.js";
const response = await Prepr(GetArticles);const { data } = await response.json();const articles = data.Articles;---
<Layout title="Mi sitio blog">  <h1>Mi sitio blog</h1>  <ul>    {      articles.items.map((post: any) => (        <li>          <a href={post._slug}>{post.title}</a>        </li>      ))    }  </ul></Layout>
```

Tu directorio raíz ahora debería incluir estos archivos:
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - prepr.js
  - 

> **Directoriopages/**

    - index.astro
  - 

> **Directorio**queries** /**

    - **get-articles.js**
- .env
- astro.config.mjs
- package.json

#### Creación de páginas individuales para publicaciones de blog <a id="creación-de-páginas-individuales-para-publicaciones-de-blog"></a>
[Sección titulada «Creación de páginas individuales para publicaciones de blog»](#creación-de-páginas-individuales-para-publicaciones-de-blog)

Para crear una página por cada publicación de blog, ejecutarás una nueva consulta GraphQL en una página `.astro` de [enrutamiento dinámico](/es/guides/routing/#rutas-din%C3%A1micas-bajo-demanda). Esta consulta obtendrá un artículo específico por su slug y se creará una nueva página para cada publicación de blog individual.
1. Crea un archivo llamado `get-article-by-slug.js` en la carpeta `queries` y agrega lo siguiente para consultar un artículo específico por su slug y devolver datos como el `title` y `content` del artículo:

*src/queries/get-article-by-slug.js*

```js
const GetArticleBySlug = `query ($slug: String) {   Article (slug: $slug) {     _id     title     content {       __typename       ... on Text {         body         text       }       ... on Assets {         items {           url         }       }     }   }}`
export default GetArticleBySlug
```
2. Dentro de la carpeta `src/pages`, crea un archivo llamado `[…slug].astro`. Agrega el siguiente código para importar y ejecutar la consulta del paso anterior y mostrar el artículo recuperado:

*src/pages/\[...slug\].astro*

```text
---import Layout from "../layouts/Layout.astro";import { Prepr } from "../lib/prepr.js";import GetArticleBySlug from "../queries/get-article-by-slug.js";
const { slug } = Astro.params;const response = await Prepr(GetArticleBySlug, { slug });const { data } = await response.json();const article = data.Article;---
<Layout title={article.title}>  <main>    <h1>{article.title}</h1>    {      article.content.map((content: any) => (        <div>          {content.__typename === "Assets" && (            <img src={content.items[0].url} width="300" height="250" />          )}          {content.__typename === "Text" && <div set:html={content.body} />}        </div>      ))    }  </main></Layout>
```

Tu directorio raíz ahora debería incluir estos nuevos archivos:
- 

> **Directoriosrc/**

  - 

> **Directoriolib/**

    - prepr.js
  - 

> **Directoriopages/**

    - index.astro
    - **\[…slug\].astro**
  - 

> **Directorioqueries/**

    - get-articles.js
    - **get-article-by-slug.js**
- .env
- astro.config.mjs
- package.json

Ahora, cuando hagas clic en un enlace de artículo desde la lista principal de publicaciones de blog, se te llevará a una página con su contenido individual.
### Publicar tu sitio <a id="publicar-tu-sitio"></a>
[Sección titulada «Publicar tu sitio»](#publicar-tu-sitio)

Para desplegar tu blog de Prepr, visita nuestras [guías de despliegue](/es/guides/deploy/) y sigue las instrucciones para tu proveedor de alojamiento preferido.
## Recursos oficiales <a id="recursos-oficiales"></a>
[Sección titulada «Recursos oficiales»](#recursos-oficiales)

- Sigue la [guía de inicio rápido de Prepr CMS Astro](https://github.com/preprio/astro-quick-start) para hacer un blog simple con Astro y Prepr CMS.
- Consulta la guía [Conectar Prepr CMS a Astro](https://docs.prepr.io/connecting-front-end-apps/astro) para obtener una descripción general de los recursos de Astro y Prepr CMS.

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