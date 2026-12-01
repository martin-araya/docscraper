---
title: Referencia de la API de enrutamiento de búsquedas | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-fetch
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:09.547484Z'
content_hash: 21e4c780c32f62d89310d37382a5d3538085b6efbc553121a74127db70b54ffb
breadcrumbs: []
parent: null
order: 182
license: null
source_type: file
extracted_at: '2026-11-30T21:40:09.547484+00:00'
---

# Referencia de la API de enrutamiento de búsquedas <a id="_top"></a>


	**Agregado en:**
	`astro@7.0.0`
El módulo `astro/fetch` ofrece controladores de [enrutamiento avanzado](/es/guides/routing/#enrutamiento-avanzado) basados en la API estándar de búsqueda.
## Importaciones desde `astro/fetch` <a id="importaciones-desde-astrofetch"></a>
[Sección titulada «Importaciones desde astro/fetch»](#importaciones-desde-astrofetch)

```ts
import {  FetchState,  astro,  cache,  i18n,  middleware,  notFound,  pages,  redirects,  sessions,  trailingSlash,} from 'astro/fetch';
```

### `FetchState` <a id="fetchstate"></a>
[Sección titulada «FetchState»](#fetchstate)

El objeto de estado por solicitud. Crea uno al inicio de tu método `fetch`:
*src/fetch.ts*

```ts
import { FetchState } from 'astro/fetch';
export default {  async fetch(request: Request): Promise<Response> {    const state = new FetchState(request);    // Tu lógica de enrutamiento avanzado...  },};
```

`FetchState` registra la ruta coincidente, las cookies, los proveedores de sesión y otros datos específicos de cada solicitud. Todas las funciones de control lo requieren como primer argumento.
Aprende a [componer controladores](/es/guides/routing/#composici%C3%B3n-de-controladores-individuales) con `FetchState` en la guía de enrutamiento avanzado.
#### Propiedades <a id="propiedades"></a>
[Sección titulada «Propiedades»](#propiedades)

##### `state.request` <a id="staterequest"></a>
[Sección titulada «state.request»](#staterequest)

**Tipo:** `Request`
El objeto [Request](https://developer.mozilla.org/es/docs/Web/API/Request) entrante.
##### `state.url` <a id="stateurl"></a>
[Sección titulada «state.url»](#stateurl)

**Tipo:** `URL`
Una [URL](https://developer.mozilla.org/es/docs/Web/API/URL) normalizada derivada de la solicitud.
##### `state.pathname` <a id="statepathname"></a>
[Sección titulada «state.pathname»](#statepathname)

**Tipo:** `string`
La ruta de la solicitud sin la base y descodificada (p. ej., `/sobre-mí` o `/blog/mi-artículo`).
##### `state.routeData` <a id="stateroutedata"></a>
[Sección titulada «state.routeData»](#stateroutedata)

**Tipo:** `` RouteData | undefined ``
La ruta coincidente para esta solicitud, si la hay. Esto se resuelve automáticamente al crear el `FetchState`.
##### `state.cookies` <a id="statecookies"></a>
[Sección titulada «state.cookies»](#statecookies)

**Tipo:** `AstroCookies`
Una instancia de [`AstroCookies` (EN)](/es/reference/api-reference/#cookies) para leer y configurar cookies en esta solicitud.
##### `state.locals` <a id="statelocals"></a>
[Sección titulada «state.locals»](#statelocals)

**Tipo:** `App.Locals`
Un objeto con ámbito de solicitud para almacenar datos personalizados. Se trata del mismo objeto [`locals` (EN)](/es/reference/api-reference/#locals) disponible en [middleware (EN)](/es/guides/middleware/) y en [rutas de la API (EN)](/es/guides/endpoints/#server-endpoints-api-routes).
##### `state.params` <a id="stateparams"></a>
[Sección titulada «state.params»](#stateparams)

**Tipo:** `` Params | undefined ``
Parámetros de ruta derivados de la ruta y el nombre de ruta coincidentes (p. ej., `` { slug: 'mi-artículo' } ``). `undefined` cuando la ruta no coincide o no tiene parámetros.
##### `state.session` <a id="statesession"></a>
[Sección titulada «state.session»](#statesession)

**Tipo:** `` AstroSession | undefined ``
El objeto de sesión para esta solicitud. Solo está disponible después de llamar al controlador [`sessions()`](#sessions).
### `astro()` <a id="astro"></a>
[Sección titulada «astro()»](#astro)

**Tipo:** `` (state: FetchState) => Promise<Response> ``
El controlador de enrutamiento predeterminado. Gestiona la caché, las redirecciones, las barras diagonales finales, la internacionalización, las sesiones y el renderizado en el orden estándar de Astro:
*src/fetch.ts*

```ts
import { FetchState, astro } from 'astro/fetch';
export default {  async fetch(request: Request): Promise<Response> {    const state = new FetchState(request);    return astro(state);  },};
```

`astro()` equivale a encadenar manualmente todos los controladores individuales en el orden recomendado. Usa controladores individuales cuando necesites insertar lógica personalizada entre los pasos de enrutamiento.
### `cache()` <a id="cache"></a>
[Sección titulada «cache()»](#cache)

**Tipo:** `` (state: FetchState) => Promise<Response> | undefined ``
Comprueba si la solicitud entrante puede ser atendida por la caché. Si es así, devuelve una `Response` en caché. Si la ruta es dinámica o la página no está en caché, devuelve `undefined`.
### `i18n()` <a id="i18n"></a>
[Sección titulada «i18n()»](#i18n)

**Tipo:** `` (state: FetchState) => Promise<Response> | undefined ``
Gestiona la redirección y el enrutamiento [i18n (EN)](/es/guides/internationalization/). Devuelve una respuesta de redirección si la solicitud coincide con una regla de redirección de idioma (p. ej., redirigir a un prefijo de idioma predeterminado), o `undefined` si el procesamiento de la solicitud debe continuar. Llama a esta función al principio de tu pipeline (después de `cache()`):
*src/fetch.ts*

```ts
import { FetchState, i18n } from 'astro/fetch';
export default {  async fetch(request: Request): Promise<Response> {    const state = new FetchState(request);    const redirect = await i18n(state);    if (redirect) return redirect;    // ...resto del pipeline...  },};
```

### `middleware()` <a id="middleware"></a>
[Sección titulada «middleware()»](#middleware)

**Tipo:** `` (state: FetchState, next: (state: FetchState) => Promise<Response>) => Promise<Response> ``
Ejecuta el [middleware (EN)](/es/guides/middleware/) del proyecto. Acepta la función `FetchState` y una función `next` que se llama con el estado (potencialmente modificado) para continuar con el pipeline. Normalmente, envolverías `pages(state)`:
*src/fetch.ts*

```ts
import { FetchState, middleware, pages } from 'astro/fetch';
export default {  async fetch(request: Request): Promise<Response> {    const state = new FetchState(request);    const response = await middleware(state, (s) => pages(s));    return response;  },};
```

### `notFound()` <a id="notfound"></a>
[Sección titulada «notFound()»](#notfound)

**Tipo:** `` (state: FetchState) => Promise<Response> | undefined ``

	**Agregado en:**
	`astro@7.4.0`
	Nuevo
	

Renderiza tu [página 404 personalizada](/es/basics/astro-pages/#p%C3%A1gina-de-error-404-personalizada), incluyendo un `404.astro` prerenderizado, cuando ninguna ruta coincide. Esto devuelve `undefined` para una ruta coincidente o una respuesta `400` vacía para una ruta de solicitud con codificación excesiva. La función que la invoca puede decidir entonces si continuar con el procesamiento.
[`astro()`](#astro) ya incluye este manejo. Cuando compongas controladores individuales en su lugar, añade `notFound()` antes de [`middleware()`](#middleware) y [`pages()`](#pages) para renderizar la página 404 para rutas no coincidentes:
*src/fetch.ts*

```ts
import { FetchState, middleware, notFound, pages } from 'astro/fetch';
export default {  async fetch(request: Request): Promise<Response> {    const state = new FetchState(request);    const notFoundResponse = await notFound(state);    if (notFoundResponse) return notFoundResponse;    return middleware(state, (s) => pages(s));  },};
```

### `pages()` <a id="pages"></a>
[Sección titulada «pages()»](#pages)

**Tipo:** `` (state: FetchState) => Promise<Response> ``
Envía la solicitud a la ruta de Astro correspondiente (página, endpoint o fallback). Este es el controlador de renderizado principal, y la mayoría de los pipelines personalizados lo incluirán.
Añade [`notFound()`](#notfound) antes de `pages()` para renderizar tu página 404 personalizada para rutas no coincidentes.
### `redirects()` <a id="redirects"></a>
[Sección titulada «redirects()»](#redirects)

**Tipo:** `` (state: FetchState) => Promise<Response> | undefined ``
Gestiona las rutas de redirección definidas en tu [configuración de Astro (EN)](/es/reference/configuration-reference/#redirects). Devuelve una `Response` de redirección si la ruta coincidente es una redirección, o `undefined` si la función que la invoca debe continuar con el procesamiento.
### `sessions()` <a id="sessions"></a>
[Sección titulada «sessions()»](#sessions)

**Tipo:** `` (state: FetchState) => Promise<void> | void ``
Registra el proveedor de una [sesión](/es/guides/sessions/). Las sesiones se crean de forma diferida cuando tu código accede a `ctx.session` y se guardan automáticamente al final de la solicitud. Llama a esta función al principio del pipeline (antes de que se ejecute el middleware):
*src/fetch.ts*

```ts
import { FetchState, sessions } from 'astro/fetch';
export default {  async fetch(request: Request): Promise<Response> {    const state = new FetchState(request);    await sessions(state);    // ...pipeline de renderizado...  },};
```

Este controlador no registra ningún proveedor cuando no hay ningún controlador de sesión configurado, o cuando [las sesiones están deshabilitadas](/es/guides/sessions/). En ambos casos, `ctx.session` será `undefined`.
### `trailingSlash()` <a id="trailingslash"></a>
[Sección titulada «trailingSlash()»](#trailingslash)

**Tipo:** `` (state: FetchState) => Response | undefined ``
Comprueba si la ruta de la solicitud necesita normalización con [barra final (EN)](/es/reference/configuration-reference/#trailingslash) y, en caso afirmativo, devuelve una `Response` de redireccionamiento. Devuelve `undefined` cuando no es necesario ningún redireccionamiento.
Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)