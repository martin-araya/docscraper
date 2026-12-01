---
title: An invalid Action query string was passed by a form. | Docs
source_url: https://docs.astro.build/es/reference/errors/action-query-string-invalid-error
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:58.148333Z'
content_hash: 011ea5062554e5f39a7e783abb75143ce439a9f4b6afbc4ba2a66b9615315c1d
breadcrumbs: []
parent: null
order: 13
license: null
source_type: file
extracted_at: '2026-11-30T21:39:58.148333+00:00'
---

# An invalid Action query string was passed by a form. <a id="_top"></a>

>
> **ActionQueryStringInvalidError**: El servidor recibió la cadena de consulta `?_astroAction=NOMBRE_DE_ACCIÓN`, pero no pudo encontrar una acción con ese nombre. Si cambiaste el nombre de una acción durante el desarrollo, elimina este parámetro de la URL y actualiza la página.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El servidor recibió la cadena de consulta `?_astroAction=name`, pero no pudo encontrar una acción con ese nombre. Usa la propiedad `.queryString` de la función de acción para obtener la URL de `action` del formulario.
**Ver También:**
- [Acciones RFC](https://github.com/withastro/roadmap/blob/actions/proposals/0046-actions.md)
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