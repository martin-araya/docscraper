---
title: Referencia de la API de Internacionalización | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-i18n
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:03.769439Z'
content_hash: b344915d991c273770e06bbe5036ddf7b1067376b9bb0e700e9f68f1cf7f0927
breadcrumbs: []
parent: null
order: 184
license: null
source_type: file
extracted_at: '2026-11-30T21:40:03.769439+00:00'
---

# Referencia de la API de Internacionalización <a id="_top"></a>


	**Agregado en:**
	`astro@3.5.0`
Este módulo proporciona funciones para ayudarte a crear URLs utilizando las configuraciones regionales de tu proyecto.
La creación de rutas para tu proyecto con el enrutador i18n dependerá de ciertos valores de configuración que hayas establecido que afectan las rutas de tu página. Al crear rutas con estas funciones, asegúrate de tener en cuenta tus configuraciones individuales para:
- [`base` (EN)](/es/reference/configuration-reference/#base)
- [`trailingSlash` (EN)](/es/reference/configuration-reference/#trailingslash)
- [`build.format` (EN)](/es/reference/configuration-reference/#buildformat)
- [`site` (EN)](/es/reference/configuration-reference/#site)

Además, ten en cuenta que las URLs devueltas creadas por estas funciones para tu `defaultLocale` reflejarán tu configuración de `i18n.routing`.
Para obtener ejemplos de características y uso, [consulta nuestra guía de enrutamiento i18n (EN)](/es/guides/internationalization/).
## Importaciones de `astro:i18n` <a id="importaciones-de-astroi18n"></a>
[Sección titulada «Importaciones de astro:i18n»](#importaciones-de-astroi18n)

```js
import {  getRelativeLocaleUrl,  getAbsoluteLocaleUrl,  getRelativeLocaleUrlList,  getAbsoluteLocaleUrlList,  getPathByLocale,  getLocaleByPath,  redirectToDefaultLocale,  redirectToFallback,  notFound,  middleware,  requestHasLocale,  normalizeTheLocale,  pathHasLocale,  toCodes,  toPaths} from 'astro:i18n';
```

### `getRelativeLocaleUrl()` <a id="getrelativelocaleurl"></a>
[Sección titulada «getRelativeLocaleUrl()»](#getrelativelocaleurl)

**Tipo:** `` (locale: string, path?: string, options?: GetLocaleOptions) => string ``
Utiliza esta función para recuperar una ruta relativa para una configuración regional. Si la configuración regional no existe, Astro arroja un error.
```text
---import { getRelativeLocaleUrl } from 'astro:i18n';
getRelativeLocaleUrl("fr");// devuelve /fr
getRelativeLocaleUrl("fr", "");// devuelve /fr/
getRelativeLocaleUrl("fr", "getting-started");// devuelve /fr/getting-started
getRelativeLocaleUrl("fr_CA", "getting-started", {  prependWith: "blog",});// devuelve /blog/fr-ca/getting-started
getRelativeLocaleUrl("fr_CA", "getting-started", {  prependWith: "blog",  normalizeLocale: false,});// devuelve /blog/fr_CA/getting-started---
```

### `getAbsoluteLocaleUrl()` <a id="getabsolutelocaleurl"></a>
[Sección titulada «getAbsoluteLocaleUrl()»](#getabsolutelocaleurl)

**Tipo:** `` (locale: string, path?: string, options?: GetLocaleOptions) => string ``
Utiliza esta función para recuperar una ruta absoluta para una configuración regional cuando \[`site`\] tiene un valor. Si \[`site`\] no está configurado, la función devuelve una URL relativa. Si la configuración regional no existe, Astro arroja un error.
*src/pages/index.astro*

```text
---import { getAbsoluteLocaleUrl } from 'astro:i18n';
// Si `site` está configurado como `https://example.com`
getAbsoluteLocaleUrl("fr");// devuelve https://example.com/fr
getAbsoluteLocaleUrl("fr", "");// devuelve https://example.com/fr/
getAbsoluteLocaleUrl("fr", "getting-started");// devuelve https://example.com/fr/getting-started
getAbsoluteLocaleUrl("fr_CA", "getting-started", {  prependWith: "blog",});// devuelve https://example.com/blog/fr-ca/getting-started
getAbsoluteLocaleUrl("fr_CA", "getting-started", {  prependWith: "blog",  normalizeLocale: false,});// devuelve https://example.com/blog/fr_CA/getting-started---
```

### `getRelativeLocaleUrlList()` <a id="getrelativelocaleurllist"></a>
[Sección titulada «getRelativeLocaleUrlList()»](#getrelativelocaleurllist)

**Tipo:** `` (path?: string, options?: GetLocaleOptions) => string[] ``
Utiliza esto como [`getRelativeLocaleUrl`](#getrelativelocaleurl) para devolver una lista de rutas relativas para todas las configuraciones regionales.
### `getAbsoluteLocaleUrlList()` <a id="getabsolutelocaleurllist"></a>
[Sección titulada «getAbsoluteLocaleUrlList()»](#getabsolutelocaleurllist)

**Tipo:** `` (path?: string, options?: GetLocaleOptions) => string[] ``
Utiliza esto como [`getAbsoluteLocaleUrl` (EN)](/es/guides/internationalization/#custom-locale-paths) para devolver una lista de rutas absolutas para todas las configuraciones regionales.
### `getPathByLocale()` <a id="getpathbylocale"></a>
[Sección titulada «getPathByLocale()»](#getpathbylocale)

**Tipo:** `` (locale: string) => string ``
Una función que devuelve el `path` asociado a uno o más `codes` cuando se configuran [rutas de configuración regional personalizadas (EN)](/es/guides/internationalization/#custom-locale-paths).
*astro.config.mjs*

```js
export default defineConfig({  i18n: {    locales: ["es", "en", {      path: "french",      codes: ["fr", "fr-BR", "fr-CA"]    }]  }});
```

*src/pages/index.astro*

```text
---import { getPathByLocale } from 'astro:i18n';
getPathByLocale("fr"); // devuelve "french"getPathByLocale("fr-CA"); // devuelve "french"---
```

### `getLocaleByPath()` <a id="getlocalebypath"></a>
[Sección titulada «getLocaleByPath()»](#getlocalebypath)

**Tipo:** `` (path: string) => string ``
Una función que devuelve el `code` asociado a un `path` de configuración regional.
*astro.config.mjs*

```js
export default defineConfig({  i18n: {    locales: ["es", "en", {      path: "french",      codes: ["fr", "fr-BR", "fr-CA"]    }]  }});
```

*src/pages/index.astro*

```text
---import { getLocaleByPath } from 'astro:i18n';
getLocaleByPath("french"); // devuelve "fr" porque ese es el primer código configurado---
```

### `redirectToDefaultLocale()` <a id="redirecttodefaultlocale"></a>
[Sección titulada «redirectToDefaultLocale()»](#redirecttodefaultlocale)

**Tipo:** `` (context: APIContext, statusCode?: ValidRedirectStatus) => Response ``

	**Agregado en:**
	`astro@4.6.0`
	
	

Una función que devuelve una `Response` que redirige a la `defaultLocale` configurada. Acepta un código de estado de redirección válido opcional.
*middleware.js*

```js
import { defineMiddleware } from "astro:middleware";import { redirectToDefaultLocale } from "astro:i18n";
export const onRequest = defineMiddleware((context, next) => {  if (context.url.pathname.startsWith("/about")) {    return next();  } else {    return redirectToDefaultLocale(context, 302);  }});
```

### `redirectToFallback()` <a id="redirecttofallback"></a>
[Sección titulada «redirectToFallback()»](#redirecttofallback)

**Tipo:** `` (context: APIContext, response: Response) => Promise<Response> ``

	**Agregado en:**
	`astro@4.6.0`
	
	

Una función que te permite utilizar tu configuración de [`i18n.fallback` (EN)](/es/reference/configuration-reference/#i18nfallback) en tu propio middleware.
*middleware.js*

```js
import { defineMiddleware } from "astro:middleware";import { redirectToFallback } from "astro:i18n";
export const onRequest = defineMiddleware(async (context, next) => {  const response = await next();  if (response.status >= 300) {    return redirectToFallback(context, response);  }  return response;});
```

### `notFound()` <a id="notfound"></a>
[Sección titulada «notFound()»](#notfound)

**Tipo:** `` (context: APIContext, response?: Response) => Response | undefined ``

	**Agregado en:**
	`astro@4.6.0`
	
	

Utiliza esta función en tu middleware de enrutamiento para devolver un 404 cuando:
- la ruta actual no es una raíz. ej. `/` o `/<base>`
- la URL no contiene una configuración regional

Cuando se pasa una `Response`, la nueva `Response` emitida por esta función contendrá los mismos encabezados de la respuesta original.
*middleware.js*

```js
import { defineMiddleware } from "astro:middleware";import { notFound } from "astro:i18n";
export const onRequest = defineMiddleware((context, next) => {  const pathNotFound = notFound(context);  if (pathNotFound) {    return pathNotFound;  }  return next();});
```

### `middleware()` <a id="middleware"></a>
[Sección titulada «middleware()»](#middleware)

**Tipo:** `` (options: { fallbackType: "redirect" | "rewrite", prefixDefaultLocale: boolean, redirectToDefaultLocale: boolean }) => MiddlewareHandler ``

	**Agregado en:**
	`astro@4.6.0`
	
	

Una función que te permite crear programáticamente el middleware de Astro i18n.
Esto es útil cuando aún deseas utilizar la lógica i18n predeterminada, pero agregar solo algunas excepciones a tu sitio web.
*middleware.js*

```js
import { middleware } from "astro:i18n";import { sequence, defineMiddleware } from "astro:middleware";
const customLogic = defineMiddleware(async (context, next) => {  const response = await next();
  // Lógica personalizada después de resolver la respuesta.  // Es posible capturar la respuesta proveniente del middleware Astro i18n.
  return response;});
export const onRequest = sequence(  customLogic,  middleware({    prefixDefaultLocale: true,    redirectToDefaultLocale: false,    fallbackType: "redirect",  }),);
```

### `requestHasLocale()` <a id="requesthaslocale"></a>
[Sección titulada «requestHasLocale()»](#requesthaslocale)

**Tipo:** `` (context: APIContext) => boolean ``

	**Agregado en:**
	`astro@4.6.0`
	
	

Verifica si la URL actual contiene una configuración regional configurada. Internamente, esta función utilizará `APIContext#url.pathname`.
*middleware.js*

```js
import { defineMiddleware } from "astro:middleware";import { requestHasLocale } from "astro:i18n";
export const onRequest = defineMiddleware(async (context, next) => {  if (requestHasLocale(context)) {    return next();  }  return new Response("Not found", { status: 404 });});
```

### `normalizeTheLocale()` <a id="normalizethelocale"></a>
[Sección titulada «normalizeTheLocale()»](#normalizethelocale)

**Tipo:** `` (locale: string) => string ``
Reemplaza los guiones bajos (`_`) por guiones (`-`) en la configuración regional dada antes de devolver una versión en minúsculas.
*src/pages/index.astro*

```text
---import { normalizeTheLocale } from 'astro:i18n';
normalizeTheLocale("it_VT"); // devuelve `it-vt`// Asumiendo que el idioma actual es `"pt-PT"`:if (Astro.currentLocale) {  normalizeTheLocale(Astro.currentLocale); // devuelve `pt-pt`}---
```

### `pathHasLocale()` <a id="pathhaslocale"></a>
[Sección titulada «pathHasLocale()»](#pathhaslocale)

**Tipo:** `` (path: string) => boolean ``

	**Agregado en:**
	`astro@4.6.0`
	
	

Revisa si la ruta dada contiene una configuración regional.
Esto es útil para prevenir errores antes de utilizar una herramienta de i18n que depende de una configuración regional obtenida de la ruta URL.
*astro.config.mjs*

```js
export default defineConfig({  i18n: {    locales: [      { codes: ["it-VT", "it"], path: "italiano" },      "es"    ]  }});
```

*src/pages/index.astro*

```text
---import { pathHasLocale } from 'astro:i18n';
pathHasLocale("italiano"); // devuelve `true`pathHasLocale("es"); // devuelve `true`pathHasLocale('/es/blog/'); // devuelve `true`pathHasLocale("it-VT"); // devuelve `false`---
```

### `toCodes()` <a id="tocodes"></a>
[Sección titulada «toCodes()»](#tocodes)

**Tipo:** `` (locales: Locales) => string[] ``

	**Agregado en:**
	`astro@4.0.0`
	
	

Obtiene los códigos de configuración regional dada por cada región definida en tu configuración. Sí multiples códigos se asocian a una configuración regional, solo el primero sera añadido al arreglo.
*astro.config.mjs*

```js
export default defineConfig({  i18n: {    locales: [      { codes: ["it-VT", "it"], path: "italiano" },      "es"    ]  }});
```

*src/pages/index.astro*

```text
---import { i18n } from 'astro:config/client';import { toCodes } from 'astro:i18n';
toCodes(i18n!.locales); // ["it-VT", "es"]---
```

### `toPaths()` <a id="topaths"></a>
[Sección titulada «toPaths()»](#topaths)

**Tipo:** `` (locales: Locales) => string[] ``

	**Agregado en:**
	`astro@4.0.0`
	
	

Obtiene las rutas de configuración regional dadas por cada región definida en tu configuración.
*astro.config.mjs*

```js
export default defineConfig({  i18n: {    locales: [      { codes: ["it-VT", "it"], path: "italiano" },      "es"    ]  }});
```

*src/pages/index.astro*

```text
---import { i18n } from 'astro:config/client';import { toPaths } from 'astro:i18n';
toPaths(i18n!.locales); // ["italiano", "es"]---
```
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