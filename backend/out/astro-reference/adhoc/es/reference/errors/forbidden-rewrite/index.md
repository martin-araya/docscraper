---
title: No está permitido reescribir una ruta estática. | Docs
source_url: https://docs.astro.build/es/reference/errors/forbidden-rewrite
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:56.705283Z'
content_hash: d7bc77f9be3b44fad2231bb485033cd7055907da53d7f7ccec77ddb0478ff6fc
breadcrumbs: []
parent: null
order: 62
license: null
source_type: file
extracted_at: '2026-11-30T21:39:56.705283+00:00'
---

# No está permitido reescribir una ruta estática. <a id="_top"></a>

>
> **ForbiddenRewrite**: You tried to rewrite the on-demand route ‘FROM’ with the static route ‘TO’, when using the ‘server’ output.   
  
The static route ‘TO’ is rendered by the component
‘COMPONENT’, which is marked as prerendered. This is a forbidden operation because during the build, the component ‘COMPONENT’ is compiled to an
HTML file, which can’t be retrieved at runtime by Astro.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

`Astro.rewrite()` no puede ser usado para reescribir una ruta de servidor con una ruta estática cuando se utiliza la salida `"server"`.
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