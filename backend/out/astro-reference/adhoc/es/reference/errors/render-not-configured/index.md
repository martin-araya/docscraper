---
title: No se ha cargado ningún componente compilado por astro(). | Docs
source_url: https://docs.astro.build/es/reference/errors/render-not-configured
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:11.788179Z'
content_hash: 6db656dba2102e133cd62bd82b1e6b19b927f78e388f47411e802cc931fade1f
breadcrumbs: []
parent: null
order: 130
license: null
source_type: file
extracted_at: '2026-11-30T21:40:11.788179+00:00'
---

# No se ha cargado ningún componente compilado por astro(). <a id="_top"></a>

>
> **RenderNotConfigured**: `renderToString()` y `renderToResponse()` renderizan componentes compilados por el plugin de Vite `astro()`, y no se ha cargado ninguno.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

`renderToString()` y `renderToResponse()` de `@astrojs/runtime` renderizan componentes compilados por el plugin de Vite `astro()` de `@astrojs/vite-plugin-astro`, el cual registra los renderers, directivas de cliente y assets de componentes que necesitan. No se ha cargado ningún componente compilado por `astro()` en este entorno, por lo que no hay nada con qué renderizar.
Para renderizar componentes compilados sin `astro()`, crea un renderer con `createRenderer()` de `@astrojs/runtime` y usa sus funciones `renderToString()` y `renderToResponse()`.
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