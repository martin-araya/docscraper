---
title: Una ruta prerenderizada genera la misma ruta que otra. | Docs
source_url: https://docs.astro.build/es/reference/errors/prerender-route-conflict
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:10.914175Z'
content_hash: e3b58ad592f46e4de53d04c77cef8fdbf6fecb6a5854a542a943b3fabf818dc1
breadcrumbs: []
parent: null
order: 127
license: null
source_type: file
extracted_at: '2026-11-30T21:40:10.914175+00:00'
---

# Una ruta prerenderizada genera la misma ruta que otra. <a id="_top"></a>

>
> **PrerenderRouteConflict**: Could not render `PATHNAME` from route `THIS_ROUTE` as it conflicts with higher priority route `WINNING_ROUTE`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Dos rutas prerenderizadas generan la misma ruta, provocando una colisión.
Una ruta estática solo puede ser generada por una única ruta.
**Ver también:**
- [Orden de prioridad de las rutas](/es/guides/routing/#orden-de-prioridad-de-las-rutas)
- [`prerenderConflictBehavior` (EN)](/es/reference/configuration-reference/#prerenderconflictbehavior)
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