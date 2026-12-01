---
title: Invalid prerender export. | Docs
source_url: https://docs.astro.build/es/reference/errors/invalid-prerender-export
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:01.123919Z'
content_hash: 4731bc616db0df770c2298822b7ae1d64a2af8b4f3b7cb754dc35d4a76a0f438
breadcrumbs: []
parent: null
order: 88
license: null
source_type: file
extracted_at: '2026-11-30T21:40:01.123919+00:00'
---

# Invalid prerender export. <a id="_top"></a>

>
> **Mensaje de error de ejemplo:**  

InvalidPrerenderExport: Se ha detectado una exportación `prerender`, pero su valor no se puede analizar estáticamente.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La función `prerender` solo admite un subconjunto de JavaScript válido; asegúrate de usar exactamente `` export const prerender = true `` para que nuestro compilador pueda detectar esta directiva en el momento de la compilación. No se admiten las declaraciones de variables, `let` y `var`.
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