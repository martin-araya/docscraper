---
title: Los patrones Glob no son compatibles con el cargador de archivos. | Docs
source_url: https://docs.astro.build/es/reference/errors/file-glob-not-supported
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:02.501477Z'
content_hash: ab7c323bd4885ad980dd7781016597222d08aba2c9e588a1b9463a65579cd69c
breadcrumbs: []
parent: null
order: 58
license: null
source_type: file
extracted_at: '2026-11-30T21:40:02.501477+00:00'
---

# Los patrones Glob no son compatibles con el cargador de archivos. <a id="_top"></a>

>
> **FileGlobNotSupported**: Glob patterns are not supported in the `file` loader. Use the `glob` loader instead.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Al cargador `file` debes pasarle un único archivo local. Los patrones glob no son compatibles. Usa el cargador integrado `glob` para crear entradas a partir de patrones de múltiples archivos locales.
**Ver también:**
- [Cargador integrado `file()` de Astro (EN)](/es/reference/content-loader-reference/#file-loader)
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