---
title: La página Astro devuelve un tipo no válido. | Docs
source_url: https://docs.astro.build/es/reference/errors/only-response-can-be-returned
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:02.903931Z'
content_hash: 3ad0b4307a97fdd06795ec3f4129a76fe6748448d10aa566a6662c5dfa24e349
breadcrumbs: []
parent: null
order: 123
license: null
source_type: file
extracted_at: '2026-11-30T21:40:02.903931+00:00'
---

# La página Astro devuelve un tipo no válido. <a id="_top"></a>

>
> Route returned a `RETURNED_VALUE`. Only a Response can be returned from Astro files.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Solo las instancias de [Response](https://developer.mozilla.org/es/docs/Web/API/Response) pueden devolverse dentro de los archivos de Astro.
*pages/login.astro*

```text
---return new Response(null, { status: 404, statusText: 'Not found'});
// Alternativamente, para redireccionamientos, Astro.redirect también devuelve una instancia de Respuestareturn Astro.redirect('/login');---
```

**Ver también:**
- [Response](/es/guides/on-demand-rendering/#response)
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