---
title: Astro.response.headers must not be reassigned. | Docs
source_url: https://docs.astro.build/es/reference/errors/astro-response-headers-reassigned
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:56.345260Z'
content_hash: 80b5c7045741b73ee358ae4d0473d4480d1719a5396141ce151fb2a8e6261515
breadcrumbs: []
parent: null
order: 21
license: null
source_type: file
extracted_at: '2026-11-30T21:39:56.345260+00:00'
---

# Astro.response.headers must not be reassigned. <a id="_top"></a>

>
> **AstroResponseHeadersReassigned**: Se pueden añadir y eliminar cabeceras individuales de `Astro.response.headers`, pero no se debe sustituir por otra instancia de `Headers`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Se produce cuando se establece un valor como campo `headers` en el objeto `ResponseInit` disponible como `Astro.response`.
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