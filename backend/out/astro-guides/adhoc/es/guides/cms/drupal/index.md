---
title: Drupal y Astro | Docs
source_url: https://docs.astro.build/es/guides/cms/drupal
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:35.076443Z'
content_hash: d9a9b75359ee98cabc27e1cba7a08c002df0559b0638df612fd2f13c18518059
breadcrumbs: []
parent: null
order: 30
license: null
source_type: file
extracted_at: '2026-11-30T21:39:35.076443+00:00'
---

# Drupal y Astro <a id="_top"></a>

[Drupal](https://www.drupal.org/) es una herramienta de gestión de contenido de código abierto.
## Prerrequisitos <a id="prerrequisitos"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos)

Para comenzar, necesitarás tener lo siguiente:
1. **Un proyecto Astro** - Si aún no tienes un proyecto Astro, nuestra [guía de instalación](/es/install-and-setup/) te pondrá en marcha en poco tiempo.
2. **Un sitio Drupal** - Si no has configurado un sitio Drupal, puedes seguir las directrices oficiales [Instalación de Drupal](https://www.drupal.org/docs/getting-started/installing-drupal).

## Integración de Drupal con Astro <a id="integración-de-drupal-con-astro"></a>
[Sección titulada «Integración de Drupal con Astro»](#integración-de-drupal-con-astro)

### Instalación del módulo JSON:API de Drupal <a id="instalación-del-módulo-jsonapi-de-drupal"></a>
[Sección titulada «Instalación del módulo JSON:API de Drupal»](#instalación-del-módulo-jsonapi-de-drupal)

Para poder obtener contenido de Drupal, necesitas habilitar el [módulo JSON:API de Drupal](https://www.drupal.org/docs/core-modules-and-themes/core-modules/jsonapi-module).
1. Navega a la página Extender `admin/modules` a través del menú administrativo Administrar.
2. Localiza el módulo JSON:API y marca la casilla junto a él.
3. Haz clic en Instalar para instalar el nuevo módulo.

Ahora puedes hacer solicitudes `GET` a tu aplicación Drupal a través de JSON:API.
### Agregar la URL de Drupal en `.env` <a id="agregar-la-url-de-drupal-en-env"></a>
[Sección titulada «Agregar la URL de Drupal en .env»](#agregar-la-url-de-drupal-en-env)

Para agregar tu URL de Drupal a Astro, crea un archivo `.env` en la raíz de tu proyecto (si aún no existe) y agrega la siguiente variable:
*.env*

```ini
DRUPAL_BASE_URL="[https://drupal.ddev.site/](https://drupal.ddev.site/)"
```

Reinicia el servidor de desarrollo para usar esta variable de entorno en tu proyecto Astro.
### Configuración de credenciales <a id="configuración-de-credenciales"></a>
[Sección titulada «Configuración de credenciales»](#configuración-de-credenciales)

De forma predeterminada, el punto de conexión JSON:API de Drupal es accesible para solicitudes de obtención de datos externas sin requerir autenticación. Esto te permite obtener datos para tu proyecto Astro sin credenciales, pero no permite a los usuarios modificar tus datos o la configuración del sitio.
Sin embargo, si deseas restringir el acceso y requerir autenticación, Drupal proporciona [varios métodos de autenticación](https://www.drupal.org/docs/contributed-modules/api-authentication) que incluyen:
- [Autenticación básica](https://www.drupal.org/docs/contributed-modules/api-authentication/setup-basic-authentication)
- [Autenticación basada en clave API](https://www.drupal.org/docs/contributed-modules/api-authentication/api-key-authentication)
- [Autenticación basada en token de acceso/OAuth](https://www.drupal.org/docs/contributed-modules/api-authentication/setup-access-token-oauth-based-authentication)
- [Autenticación basada en token JWT](https://www.drupal.org/docs/contributed-modules/api-authentication/jwt-authentication)
- [Autenticación de token de proveedor de terceros](https://www.drupal.org/docs/contributed-modules/api-authentication/rest-api-authentication-using-external-identity-provider)

Puedes agregar tus credenciales a tu archivo `.env`.
*.env*

```ini
DRUPAL_BASIC_USERNAME="editor"DRUPAL_BASIC_PASSWORD="editor"DRUPAL_JWT_TOKEN="abc123"...
```
Lee más sobre [el uso de variables de entorno](/es/guides/environment-variables/) y archivos `.env` en Astro.

Tu directorio raíz ahora debería incluir estos nuevos archivos:
- **.env**
- astro.config.mjs
- package.json

### Instalación de dependencias <a id="instalación-de-dependencias"></a>
[Sección titulada «Instalación de dependencias»](#instalación-de-dependencias)

Las solicitudes y respuestas JSON:API a menudo pueden ser complejas y estar profundamente anidadas. Para simplificar el trabajo con ellas, puedes usar dos paquetes npm que agilizan tanto las solicitudes como el manejo de respuestas:
- [`JSONA`](https://www.npmjs.com/package/jsona): Serializador y deserializador de la especificación JSON API v1.0 para usar en el servidor y en el navegador.
- [`` Drupal JSON-API Params ``](https://www.npmjs.com/package/drupal-jsonapi-params): Este módulo proporciona una clase auxiliar para crear la consulta requerida. Al hacerlo, también intenta optimizar la consulta utilizando la forma abreviada, siempre que sea posible.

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
npm install jsona drupal-jsonapi-params
```

*Ventana de terminal*

```shell
pnpm add jsona drupal-jsonapi-params
```

*Ventana de terminal*

```shell
yarn add jsona drupal-jsonapi-params
```

## Obtención de datos de Drupal <a id="obtención-de-datos-de-drupal"></a>
[Sección titulada «Obtención de datos de Drupal»](#obtención-de-datos-de-drupal)

Tu contenido se obtiene de una URL JSON:API.
### Estructura de la URL JSON:API de Drupal <a id="estructura-de-la-url-jsonapi-de-drupal"></a>
[Sección titulada «Estructura de la URL JSON:API de Drupal»](#estructura-de-la-url-jsonapi-de-drupal)

La estructura básica de la URL es: `/jsonapi/{entity_type_id}/{bundle_id}`
La URL siempre está prefijada por `jsonapi`.
- El `entity_type_id` se refiere al Tipo de entidad, como nodo, bloque, usuario, etc.
- El `bundle_id` se refiere a los Paquetes de entidad. En el caso de un tipo de entidad Nodo, el paquete podría ser artículo.
- En este caso, para obtener la lista de todos los artículos, la URL será `[DRUPAL_BASE_URL]/jsonapi/node/article`.

Para recuperar una entidad individual, la estructura de la URL será `/jsonapi/{entity_type_id}/{bundle_id}/{uuid}`, donde uuid es el UUID de la entidad. Por ejemplo, la URL para obtener un artículo específico será de la forma `/jsonapi/node/article/2ee9f0ef-1b25-4bbe-a00f-8649c68b1f7e`.
#### Recuperación de ciertos campos solamente <a id="recuperación-de-ciertos-campos-solamente"></a>
[Sección titulada «Recuperación de ciertos campos solamente»](#recuperación-de-ciertos-campos-solamente)

Recupera ciertos campos solamente agregando el campo Cadena de consulta a la solicitud.
GET: `/jsonapi/{entity_type_id}/{bundle_id}?field[entity_type]=field_list`
Ejemplos:
- `/jsonapi/node/article?fields[node--article]=title,created`
- `/jsonapi/node/article/2ee9f0ef-1b25-4bbe-a00f-8649c68b1f7e?fields[node--article]=title,created,body`

#### Filtrado <a id="filtrado"></a>
[Sección titulada «Filtrado»](#filtrado)

Agrega un filtro a tu solicitud agregando la Cadena de consulta de filtro.
El filtro más simple y común es un filtro de clave-valor:
GET: `/jsonapi/{entity_type_id}/{bundle_id}?filter[field_name]=value&filter[field_other]=value`
Ejemplos:
- `` /jsonapi/node/article?filter[title]=Testing JSON:API&filter[status]=1 ``
- `` /jsonapi/node/article/2ee9f0ef-1b25-4bbe-a00f-8649c68b1f7e?fields[node--article]=title&filter[title]=Testing JSON:API ``

Puedes encontrar más opciones de consulta en la [Documentación de JSON:API](https://www.drupal.org/docs/core-modules-and-themes/core-modules/jsonapi-module).
### Construcción de una consulta de Drupal <a id="construcción-de-una-consulta-de-drupal"></a>
[Sección titulada «Construcción de una consulta de Drupal»](#construcción-de-una-consulta-de-drupal)

Los componentes Astro pueden obtener datos de tu sitio Drupal utilizando el paquete `drupal-jsonapi-params` para construir la consulta.
El siguiente ejemplo muestra un componente con una consulta para un tipo de contenido “artículo” que tiene un campo de texto para un título y un campo de texto enriquecido para el contenido:
```text
---import { Jsona } from "jsona";import { DrupalJsonApiParams } from "drupal-jsonapi-params";import type { TJsonApiBody } from "jsona/lib/JsonaTypes";
// Obtener la URL base de Drupalexport const baseUrl: string = import.meta.env.DRUPAL_BASE_URL;
// Generar la consulta JSON:API. Obtener todos los títulos y cuerpos de los artículos publicados.const params: DrupalJsonApiParams = new DrupalJsonApiParams();params.addFields("node--article", [        "title",        "body",    ])    .addFilter("status", "1");// Genera la cadena de consulta.const path: string = params.getQueryString();const url: string = baseUrl + "/jsonapi/node/article?" + path;
// Obtener los artículosconst request: Response = await fetch(url);const json: string | TJsonApiBody = await request.json();// Iniciar Jsona.const dataFormatter: Jsona = new Jsona();// Deserializar la respuesta.const articles = dataFormatter.deserialize(json);---
<body> {articles?.length ? articles.map((article: any) => (    <section>      <h2>{article.title}</h2>      <article set:html={article.body.value}></article>    </section> )): <div><h1>No se encontró contenido</h1></div> }</body>
```

Puedes encontrar más opciones de consulta en la [Documentación de JSON:API de Drupal](https://www.drupal.org/docs/core-modules-and-themes/core-modules/jsonapi-module/jsonapi)
## Creación de un blog con Astro y Drupal <a id="creación-de-un-blog-con-astro-y-drupal"></a>
[Sección titulada «Creación de un blog con Astro y Drupal»](#creación-de-un-blog-con-astro-y-drupal)

Con la configuración anterior, ahora puedes crear un blog que use Drupal como CMS.
### Prerrequisitos <a id="prerrequisitos-1"></a>
[Sección titulada «Prerrequisitos»](#prerrequisitos-1)

1. **Un proyecto Astro** con [`JSONA`](https://www.npmjs.com/package/jsona) y [`` Drupal JSON-API Params ``](https://www.npmjs.com/package/drupal-jsonapi-params) instalados.
2. **Un sitio Drupal con al menos una entrada** - Para este tutorial, recomendamos comenzar con un nuevo sitio Drupal con instalación estándar.
En la sección **Contenido** de tu sitio Drupal, crea una nueva entrada haciendo clic en el botón **Agregar**. Luego, elige Artículo y completa los campos:

Haz clic en **Guardar** para crear tu primer Artículo. Siéntete libre de agregar tantos artículos como desees.

  - **Título:** `` ¡Mi primer artículo para Astro! ``
  - **Alias:** `` /articles/first-article-for astro ``
  - **Descripción:** `` ¡Este es mi primer artículo de Astro! ¡Veamos cómo se verá! ``

### Visualización de una lista de artículos <a id="visualización-de-una-lista-de-artículos"></a>
[Sección titulada «Visualización de una lista de artículos»](#visualización-de-una-lista-de-artículos)

1. Crea `src/types.ts` si aún no existe y agrega dos nuevas interfaces llamadas `DrupalNode` y `Path` con el siguiente código. Estas interfaces coincidirán con los campos de tu tipo de contenido de artículo en Drupal y los campos Path. Las usarás para tipar tu respuesta de entradas de artículo.

Tu directorio src ahora debería incluir el nuevo archivo:
.envastro.config.mjspackage.jsonDirectoriosrc/
**types.ts**

*src/types.ts*

```ts
export interface Path {    alias: string    pid: number    langcode: string}
export interface DrupalNode extends Record<string, any> {    id: string    type: string    langcode: string    status: boolean    drupal_internal__nid: number    drupal_internal__vid: number    changed: string    created: string    title: string    default_langcode: boolean    sticky: boolean    path: Path}
```
2. Crea un nuevo archivo llamado `drupal.ts` en `src/api` y agrega el siguiente código:

Esto importará las bibliotecas requeridas, como `Jsona` para deserializar la respuesta, `DrupalJsonApiParams` para formatear la URL de la solicitud y los tipos Node y Jsona. También obtendrá el `baseUrl` del archivo `.env`.
Tu directorio src/api ahora debería incluir el nuevo archivo:
.envastro.config.mjspackage.jsonDirectoriosrc/
Directorioapi/
**drupal.ts**types.ts

*src/api/drupal.ts*

```ts
import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {DrupalNode} from "../types.ts";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
// Obtener la URL base de Drupal.export const baseUrl: string = import.meta.env.DRUPAL_BASE_URL;
```
3. En ese mismo archivo, crea la función `fetchUrl` para realizar la solicitud de obtención y deserializar la respuesta.

*src/api/drupal.ts*

```ts
import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {DrupalNode} from "../types.ts";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
// Obtener la URL base de Drupal.export const baseUrl: string = import.meta.env.DRUPAL_BASE_URL;
/** * Obtener url de Drupal. * * @param url * * @return Promise<TJsonaModel | TJsonaModel[]> as Promise<any> */export const fetchUrl = async (url: string): Promise<any> => {    const request: Response = await fetch(url);    const json: string | TJsonApiBody = await request.json();    const dataFormatter: Jsona = new Jsona();    return dataFormatter.deserialize(json);}
```
4. Crea la función `getArticles()` para obtener todos los artículos publicados.

Ahora puedes usar la función `getArticles()` en un componente `.astro` para obtener todos los artículos publicados con datos para cada título, cuerpo, ruta y fecha de creación.

*src/api/drupal.ts*

```ts
import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {DrupalNode} from "../types.ts";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
// Obtener la URL base de Drupal.export const baseUrl: string = import.meta.env.DRUPAL_BASE_URL;
/** * Obtener url de Drupal. * * @param url * * @return Promise<TJsonaModel | TJsonaModel[]> as Promise<any> */export const fetchUrl = async (url: string): Promise<any> => {    const request: Response = await fetch(url);    const json: string | TJsonApiBody = await request.json();    const dataFormatter: Jsona = new Jsona();    return dataFormatter.deserialize(json);}
/** * Obtener todos los artículos publicados. * * @return Promise<DrupalNode[]> */export const getArticles = async (): Promise<DrupalNode[]> => {    const params: DrupalJsonApiParams = new DrupalJsonApiParams();    params        .addFields("node--article", [            "title",            "path",            "body",            "created",        ])        .addFilter("status", "1");    const path: string = params.getQueryString();    return await fetchUrl(baseUrl + '/jsonapi/node/article?' + path);}
```
5. Ve a la página Astro donde obtendrás datos de Drupal. El siguiente ejemplo crea una página de inicio de artículos en `src/pages/articles/index.astro`.
Importa las dependencias necesarias y obtén todas las entradas de Drupal con un tipo de contenido de `article` usando `getArticles()`, mientras pasas la interfaz `DrupalNode` para tipar tu respuesta.

Esta llamada de obtención usando getArticles() devolverá una matriz tipada de entradas que se pueden usar en tu plantilla de página.
Tu directorio `src/pages/` ahora debería incluir el nuevo archivo, si usaste el mismo archivo de página:
.envastro.config.mjspackage.jsonDirectoriosrc/
Directorioapi/
drupal.tsDirectoriopages/
Directorioarticles/
**index.astro**types.ts

*src/pages/articles/index.astro*

```text
---import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
import type { DrupalNode } from "../../types";import {getArticles} from "../../api/drupal";
// Obtener todos los artículos publicados.const articles = await getArticles();---
```
6. Agrega contenido a tu página, como un título. Usa `articles.map()` para mostrar tus entradas de Drupal como elementos de línea en una lista.

*src/pages/articles/index.astro*

```text
---import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
import type { DrupalNode } from "../../types";import { getArticles } from "../../api/drupal";
// Obtener todos los artículos publicados.const articles = await getArticles();---<html lang="es">  <head>    <title>Mi sitio de noticias</title>  </head>  <body>    <h1>Mi sitio de noticias</h1>    <ul>      {        articles.map((article: DrupalNode) => (          <li>            <a href={article.path.alias.replace("internal:en/", "")}>              <h2>{article.title}</h2>              <p>Publicado el {article.created}</p>            </a>          </li>        ))      }    </ul>  </body></html>
```

### Generación de publicaciones de blog individuales <a id="generación-de-publicaciones-de-blog-individuales"></a>
[Sección titulada «Generación de publicaciones de blog individuales»](#generación-de-publicaciones-de-blog-individuales)

Usa el mismo método para obtener tus datos de Drupal como arriba, pero esta vez, en una página que creará una ruta de página única para cada artículo.
Este ejemplo utiliza el modo estático predeterminado de Astro y crea [un archivo de página de enrutamiento dinámico](/es/guides/routing/#rutas-din%C3%A1micas) con la función `getStaticPaths()`. Esta función se llamará en tiempo de compilación para generar la lista de rutas que se convierten en páginas.
1. Crea un nuevo archivo `src/pages/articles/[path].astro` e importa la interfaz `DrupalNode` y `getArticle()` desde `src/api/drupal.ts`. Obtén tus datos dentro de una función `getStaticPaths()` para crear rutas para tu blog.

Tu directorio src/pages/articles ahora debería incluir el nuevo archivo:
.envastro.config.mjspackage.jsonDirectoriosrc/
Directorioapi/
drupal.tsDirectoriopages/
Directorioarticles/
index.astro**\[path\].astro**types.ts

*src/pages/articles/\[path\].astro*

```text
---import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
import type { DrupalNode } from "../../types";import {getArticles} from "../../api/drupal";
// Obtener todos los artículos publicados.export async function getStaticPaths() {  const articles = await getArticles();}---
```
2. En el mismo archivo, asigna cada entrada de Drupal a un objeto con una propiedad `params` y `props`. La propiedad `params` se utilizará para generar la URL de la página y los valores `props` se pasarán al componente de la página como props.

La propiedad dentro de `params` debe coincidir con el nombre de la ruta dinámica. Dado que el nombre del archivo es `[path].astro`, el nombre de la propiedad pasada a `params` debe ser `path`.
En nuestro ejemplo, el objeto `props` pasa tres propiedades a la página:

*src/pages/articles/\[path\].astro*

```text
---import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
import type { DrupalNode } from "../../types";import {getArticles} from "../../api/drupal";
// Obtener todos los artículos publicados.export async function getStaticPaths() {    const articles = await getArticles();    return articles.map((article: DrupalNode) => {        return {            params: {                // Elige `path` para que coincida con el valor de enrutamiento `[path]`                path: article.path.alias.split('/')[2]            },            props: {                title: article.title,                body: article.body,                date: new Date(article.created).toLocaleDateString('es-ES', {                    day: "numeric",                    month: "long",                    year: "numeric"                })            }        }    });}---
```

  - `title`: una cadena, que representa el título de tu publicación.
  - `body`: una cadena, que representa el contenido de tu entrada.
  - `date`: una marca de tiempo, basada en la fecha de creación de tu archivo.
3. Usa los `props` de la página para mostrar tu publicación de blog.

*src/pages/articles/\[path\].astro*

```text
---import {Jsona} from "jsona";import {DrupalJsonApiParams} from "drupal-jsonapi-params";import type {TJsonApiBody} from "jsona/lib/JsonaTypes";
import type { DrupalNode } from "../../types";import {getArticles} from "../../api/drupal";
// Obtener todos los artículos publicados.export async function getStaticPaths() {    const articles = await getArticles();    return articles.map((article: DrupalNode) => {        return {            params: {                path: article.path.alias.split('/')[2]            },            props: {                title: article.title,                body: article.body,                date: new Date(article.created).toLocaleDateString('es-ES', {                    day: "numeric",                    month: "long",                    year: "numeric"                })            }        }    });}
const {title, date, body} = Astro.props;---<html lang="es">  <head>    <title>{title}</title>  </head>  <body>    <h1>{title}</h1>    <time>{date}</time>    <article set:html={body.value} />  </body></html>
```
4. Navega a la vista previa de tu servidor de desarrollo y haz clic en una de tus publicaciones para asegurarte de que tu ruta dinámica esté funcionando.

### Publicación de tu sitio <a id="publicación-de-tu-sitio"></a>
[Sección titulada «Publicación de tu sitio»](#publicación-de-tu-sitio)

Para desplegar tu sitio web, visita nuestras [guías de despliegue](/es/guides/deploy/) y sigue las instrucciones para tu proveedor de alojamiento preferido.
## Recursos de la comunidad <a id="recursos-de-la-comunidad"></a>
[Sección titulada «Recursos de la comunidad»](#recursos-de-la-comunidad)

		[
			Crea una aplicación web con Astro y Drupal
		](https://www.linkedin.com/pulse/create-web-application-astrojs-website-generator-using-gambino-kx6cf)
		
	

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