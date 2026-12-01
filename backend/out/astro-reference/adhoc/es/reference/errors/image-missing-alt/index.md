---
title: Falta la propiedad "alt" en la imagen. | Docs
source_url: https://docs.astro.build/es/reference/errors/image-missing-alt
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:54.362689Z'
content_hash: 24921f7040f911c9cf577dc3c7d1c75a568f84801c1d885fa91c7a181badabbd
breadcrumbs: []
parent: null
order: 72
license: null
source_type: file
extracted_at: '2026-11-30T21:39:54.362689+00:00'
---

# Falta la propiedad "alt" en la imagen. <a id="_top"></a>

>
> **ImageMissingAlt**: Falta la propiedad “alt” en la imagen. El texto “alt” es necesario para describir las imágenes importantes de la página.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La propiedad `alt` te permite proporcionar texto alternativo descriptivo a los usuarios de lectores de pantalla y otras tecnologías de asistencia. Para garantizar que tus imágenes sean accesibles, el componente `Image` requiere que se especifique un `alt`.
Si la imagen es meramente decorativa (es decir, no contribuye a la comprensión de la página), establece `alt=""` para que los lectores de pantalla sepan ignorar la imagen.
**Ver también:**
- [Images](/es/guides/images/)
- [Componente Image](/es/reference/modules/astro-assets/#image-)
- [Componente Image#alt](/es/reference/modules/astro-assets/#alt-required)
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