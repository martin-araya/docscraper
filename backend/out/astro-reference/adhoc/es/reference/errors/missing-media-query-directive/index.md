---
title: Falta el valor de la directiva client:media. | Docs
source_url: https://docs.astro.build/es/reference/errors/missing-media-query-directive
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:09.366932Z'
content_hash: 4f26cb4cb94241f625469753d734b2d2e4ee406baf0367e06dd9dd87f0da304e
breadcrumbs: []
parent: null
order: 109
license: null
source_type: file
extracted_at: '2026-11-30T21:40:09.366932+00:00'
---

# Falta el valor de la directiva client:media. <a id="_top"></a>

>
> **MissingMediaQueryDirective**: Media query not provided for `client:media` directive. A media query similar to `` client:media="(max-width: 600px)" `` must be provided.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Se requiere un parámetro [media query](https://developer.mozilla.org/es/docs/Web/CSS/Media_Queries/Using_media_queries) cuando se utiliza la directiva `client:media`.
```text
<Counter client:media="(max-width: 640px)" />
```

**Ver también:**
- [`client:media`](/es/reference/directives-reference/#clientmedia)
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