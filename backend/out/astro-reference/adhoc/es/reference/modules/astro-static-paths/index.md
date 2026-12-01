---
title: Referencia de la API de Rutas Estáticas | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-static-paths
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:07.767107Z'
content_hash: abd51f382e828bdf101cdffa01ac955c3d1af74725632389c328696ad64bf376
breadcrumbs: []
parent: null
order: 186
license: null
source_type: file
extracted_at: '2026-11-30T21:40:07.767107+00:00'
---

# Referencia de la API de Rutas Estáticas <a id="_top"></a>


	**Agregado en:**
	`astro@6.0.0`
Este módulo proporciona utilidades para ayudar a los adaptadores a recopilar las rutas estáticas desde su entorno de ejecución de destino (p. ej., `workerd`). Solo proporciona una implementación real en el entorno de Vite `prerender`. En otros entornos, devuelve una implementación que no realiza ninguna operación.
## Importaciones desde `astro:static-paths` <a id="importaciones-desde-astrostatic-paths"></a>
[Sección titulada «Importaciones desde astro:static-paths»](#importaciones-desde-astrostatic-paths)

```js
import {  StaticPaths,} from 'astro:static-paths';
```

### `StaticPaths` <a id="staticpaths"></a>
[Sección titulada «StaticPaths»](#staticpaths)

Permite a los adaptadores recopilar todas las rutas que necesita para prerenderizarlas desde su entorno de ejecución de destino. Esto es útil al [implementar un prerenderizado personalizado (EN)](/es/reference/adapter-reference/#custom-prerenderer) que se ejecuta en un entorno que no sea Node:
El constructor de  `StaticPaths` acepta un [SSR manifiesto (EN)](/es/reference/integrations-reference/#ssrmanifest) obligatorio y un objeto que describe la cache de rutas y proporciona un método para acceder al componente utilizado para renderizar la ruta. El método de preferencia para inicializar una instancia de `StaticPaths` es mandarle una [instancia de la aplicación (EN)](/es/reference/modules/astro-app/#the-app-instance).
El siguiente ejemplo inicializa una instancia de `StaticPaths` desde una aplicación en un entrypoint del servidor del adaptador:
*my-adapter/server.js*

```js
import { createApp } from 'astro/app/entrypoint';import { StaticPaths } from 'astro:static-paths';
const app = createApp();const staticPaths = new StaticPaths(app);
export const handler = (event, context) => {  // hacer algo con `staticPaths`};
```

#### `StaticPaths.getAll()` <a id="staticpathsgetall"></a>
[Sección titulada «StaticPaths.getAll()»](#staticpathsgetall)

**Tipo:** `` () => Promise<Array<{ pathname: string, route: RouteData }>> ``
Recupera todas las rutas que deben prerenderizarse. Esto devuelve una promesa que se resuelve en un arreglo de objetos que describen la ruta y sus datos.
El siguiente ejemplo recopila todas las rutas estáticas para ser prerenderizadas antes de devolverlas como `Response` en un controlador del adaptador:
*my-adapter/handler.js*

```js
import { StaticPaths } from 'astro:static-paths';
export function createHandler(app) {  return async (request) => {    const { pathname } = new URL(request.url);
    // Endpoint que recopila las rutas estáticas durante el build    if (pathname === '/__astro_static_paths') {      const staticPaths = new StaticPaths(app);      const paths = await staticPaths.getAll();      // Devuelve un arreglo de { pathname: string, route: RouteData }      return new Response(JSON.stringify({ paths }));    }
    // ... maneja otras solicitudes  };}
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