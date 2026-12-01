---
title: Astro.glob() usado fuera de un archivo Astro. | Docs
source_url: https://docs.astro.build/es/reference/errors/astro-glob-used-outside
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:53.607022Z'
content_hash: 516c7deba2b98c7270de9fd818c611752db7cd7eb2cd1b2fd7494caa09eecf64
breadcrumbs: []
parent: null
order: 20
license: null
source_type: file
extracted_at: '2026-11-30T21:39:53.607022+00:00'
---

# Astro.glob() usado fuera de un archivo Astro. <a id="_top"></a>

>
> **AstroGlobUsedOutside**: `Astro.glob(GLOB_STR)` solo puede usarse en archivos `.astro`. En su lugar, puedes usar `import.meta.glob(GLOB_STR)` para lograr un resultado similar.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

`Astro.glob()` solo puede usarse en archivos `.astro`. Puedes usar [`import.meta.glob()`](https://es.vite.dev/guide/features#importaciones-glob) para conseguir el mismo resultado.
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