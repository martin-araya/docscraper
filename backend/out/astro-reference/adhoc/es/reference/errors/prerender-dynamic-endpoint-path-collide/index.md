---
title: El endpoint dinámico prerenderizado presenta una colisión de rutas. | Docs
source_url: https://docs.astro.build/es/reference/errors/prerender-dynamic-endpoint-path-collide
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:03.276138Z'
content_hash: 3320cfd729999842d960527b4dfce5b09963a988fcd68031a44f3aac1eea2e0f
breadcrumbs: []
parent: null
order: 126
license: null
source_type: file
extracted_at: '2026-11-30T21:40:03.276138+00:00'
---

# El endpoint dinámico prerenderizado presenta una colisión de rutas. <a id="_top"></a>

>
> **PrerenderDynamicEndpointPathCollide**: Could not render `PATHNAME` with an `undefined` param as the generated path will collide during prerendering. Prevent passing `undefined` as `params` for the endpoint’s `getStaticPaths()` function, or add an additional extension to the endpoint’s filename.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El endpoint se prerrenderiza con un parámetro `undefined`, por lo que la ruta generada entrará en conflicto con otra ruta.
Si no puedes evitar pasar `undefined`, entonces se puede agregar una extensión adicional al nombre del archivo endpoint para generar el archivo con un nombre diferente. Por ejemplo, renombrar `pages/api/[slug].ts` a `pages/api/[slug].json.ts`.
**Ver también:**
- [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths)
- [`params` (EN)](/es/reference/api-reference/#params)
Error Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)