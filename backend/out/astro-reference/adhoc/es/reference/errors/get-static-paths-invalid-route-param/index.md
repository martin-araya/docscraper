---
title: Valor no válido para el parámetro de ruta getStaticPaths. | Docs
source_url: https://docs.astro.build/es/reference/errors/get-static-paths-invalid-route-param
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:53.646776Z'
content_hash: aeab12b10c730852040bfe4b228070d106bdcb3b2fe4cf5f856c572b79046b59
breadcrumbs: []
parent: null
order: 67
license: null
source_type: file
extracted_at: '2026-11-30T21:39:53.646776+00:00'
---

# Valor no válido para el parámetro de ruta getStaticPaths. <a id="_top"></a>

>
> **GetStaticPathsInvalidRouteParam**: Invalid `getStaticPaths()` route parameter for `KEY`. Expected a string or undefined, received `VALUE_TYPE` (`VALUE`).

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Dado que los `parámetros` están codificados en la URL, solo se admiten ciertos tipos como valores.
*/route/\[id\].astro*

```text
---export async function getStaticPaths() {  return [    { params: { id: '1' } } // Funciona    { params: { id: 2 } } // Funciona    { params: { id: false } } // No funciona  ];}---
```

En las rutas que usan [parámetros rest](/es/guides/routing/#par%C3%A1metros-rest), `undefined` se puede usar para representar una ruta sin parámetros pasados en la URL:
*/route/\[...id\].astro*

```text
---export async function getStaticPaths() {  return [    { params: { id: 1 } } // /route/1    { params: { id: 2 } } // /route/2    { params: { id: undefined } } // /route/  ];}---
```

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