---
title: No se puede usar Astro.rewrite después de leer el cuerpo de la solicitud. |
  Docs
source_url: https://docs.astro.build/es/reference/errors/rewrite-with-body-used
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:04.685222Z'
content_hash: 8fdf5588a1386fdd5bd159cb215897f2c9ee76cf6fdb1e0224d7a9116cb9a6be
breadcrumbs: []
parent: null
order: 135
license: null
source_type: file
extracted_at: '2026-11-30T21:40:04.685222+00:00'
---

# No se puede usar Astro.rewrite después de leer el cuerpo de la solicitud. <a id="_top"></a>

>
> **RewriteWithBodyUsed**: `Astro.rewrite()` cannot be used if the request body has already been read. If you need to read the body, first clone the request.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

`Astro.rewrite()` no puede usarse si el cuerpo de la solicitud ya fue leído. Si necesitas leer el cuerpo, clona primero la solicitud. Por ejemplo:
```js
const data = await Astro.request.clone().formData();
Astro.rewrite('/target')
```

**Ver también:**
- [Request.clone()](https://developer.mozilla.org/en-US/docs/Web/API/Request/clone)
- [Astro.rewrite (EN)](/es/reference/api-reference/#rewrite)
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