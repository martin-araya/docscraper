---
title: El encabezado de la entrada de contenido no se ajusta al esquema. | Docs
source_url: https://docs.astro.build/es/reference/errors/invalid-content-entry-frontmatter-error
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:09.522202Z'
content_hash: c763efa1d95c8388512df064418405ba9ea19e1f1191e023792cf60aa25f3555
breadcrumbs: []
parent: null
order: 78
license: null
source_type: file
extracted_at: '2026-11-30T21:40:09.522202+00:00'
---

# El encabezado de la entrada de contenido no se ajusta al esquema. <a id="_top"></a>

>
> **Mensaje de error de ejemplo:**  

**blog** → **post.md** frontmatter does not match collection schema.  

“title” is required.  

“date” must be a valid date.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Un archivo Markdown o MDX en `src/content/` no coincide con tu esquema de colección.
Asegúrate que todos los campos requeridos estén presentes y que todos las propiedades sean del tipo correcto.
Puedes verificar el esquema de colección en tu archivo `src/content/config.*`.
Consulta la [documentación de colecciones de contenido (EN)](/es/guides/content-collections/) para más información.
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