---
title: Referencia de la API de enrutamiento de Hono | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-hono
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:09.058768Z'
content_hash: 7a15cb579a4b2481124ffa890ac9e89fc66b9cc762c00472229313d6976765c4
breadcrumbs: []
parent: null
order: 183
license: null
source_type: file
extracted_at: '2026-11-30T21:40:09.058768+00:00'
---

# Referencia de la API de enrutamiento de Hono <a id="_top"></a>


	**Agregado en:**
	`astro@7.0.0`
El módulo `astro/hono` proporciona manejadores de [enrutamiento avanzado](/es/guides/routing/#enrutamiento-avanzado) construidos como envoltorios compatibles con Hono.
## Importaciones de `astro/hono` <a id="importaciones-de-astrohono"></a>
[Sección titulada «Importaciones de astro/hono»](#importaciones-de-astrohono)

```ts
import {  FetchState,  astro,  actions,  cache,  i18n,  middleware,  notFound,  pages,  redirects,  sessions,  trailingSlash,} from "astro/hono";
```

El módulo `astro/hono` exporta los mismos nombres de manejadores que [`astro/fetch`](/es/reference/modules/astro-fetch/), pero cada uno devuelve una función de middleware de Hono. Esto te permite mezclar los manejadores de Astro con cualquier middleware de Hono del ecosistema.
Aprende cómo [usar Hono](/es/guides/routing/#uso-con-hono) con Astro en la guía de enrutamiento avanzado.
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