---
title: El esquema de contenido no debe contener el slug. | Docs
source_url: https://docs.astro.build/es/reference/errors/content-schema-contains-slug-error
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:54.535731Z'
content_hash: 9b7e346999d3ccfc0823aa7dc999cc34e183f916c984173f852bad07b3b7b0a4
breadcrumbs: []
parent: null
order: 41
license: null
source_type: file
extracted_at: '2026-11-30T21:39:54.535731+00:00'
---

# El esquema de contenido no debe contener el slug. <a id="_top"></a>

>
> **ContentSchemaContainsSlugError**: A content collection schema should not contain `slug` since it is reserved for slug generation. Remove this from your COLLECTION\_NAME collection schema.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Un esquema de colección de contenido no debe contener la propiedad `slug`. Esto está reservado por Astro para generar slugs. Elimina `slug` de tu esquema. Aún puedes usar slugs personalizados en tu frontmatter.
**Ver también:**
- [La propiedad reservada `slug` (EN)](/es/guides/upgrade-to/v5/#updating-existing-collections)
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