---
title: La función getStaticPaths() es necesaria para las rutas dinámicas. | Docs
source_url: https://docs.astro.build/es/reference/errors/get-static-paths-required
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:57.307521Z'
content_hash: bb96bec9f0e7b12c701041321330afaf968bef42b8185a2abb64acd86789e83f
breadcrumbs: []
parent: null
order: 69
license: null
source_type: file
extracted_at: '2026-11-30T21:39:57.307521+00:00'
---

# La función getStaticPaths() es necesaria para las rutas dinámicas. <a id="_top"></a>

>
> **GetStaticPathsRequired**: `getStaticPaths()` function is required for dynamic routes. Make sure that you `export` a `getStaticPaths()` function from your dynamic route.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

En [modo estático](/es/guides/routing/#modo-est%C3%A1tico-ssg), todas las rutas deben determinarse en el momento de la compilación. Como tal, las rutas dinámicas deben `exportar` una función `getStaticPaths` que devuelva las diferentes rutas para generar.
**Ver también:**
- [Rutas Dinámicas](/es/guides/routing/#rutas-din%C3%A1micas)
- [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths)
- [Renderizado en el servidor](/es/guides/on-demand-rendering/)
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