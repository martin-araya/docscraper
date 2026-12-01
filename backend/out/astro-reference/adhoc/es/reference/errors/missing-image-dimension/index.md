---
title: Faltan las dimensiones de la imagen. | Docs
source_url: https://docs.astro.build/es/reference/errors/missing-image-dimension
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:57.125127Z'
content_hash: fb956712574279fdb53db7ca0e54b63a4a113e140cfeece1bf92f8bf85c474ef
breadcrumbs: []
parent: null
order: 106
license: null
source_type: file
extracted_at: '2026-11-30T21:39:57.125127+00:00'
---

# Faltan las dimensiones de la imagen. <a id="_top"></a>

>
> Missing width and height attributes for `IMAGE_URL`. When using remote images, both dimensions are required in order to avoid cumulative layout shift (CLS).

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Para imágenes remotas, `width` y `height` no se pueden inferir automáticamente del archivo original. Para evitar el desplazamiento acumulativo de diseño (CLS), especifica estas dos propiedades o establece [`inferSize`](/es/reference/modules/astro-assets/#infersize) en `true` para obtener las dimensiones originales de una imagen remota.
Si tu imagen está dentro de tu carpeta `src`, probablemente quieras importarla en su lugar. Consulta [la guía de importaciones para obtener más información](/es/guides/imports/#otros-recursos).
**Ver también:**
- [Images](/es/guides/images/)
- [Componente Image#width-and-height-required](/es/reference/modules/astro-assets/#width-and-height-required-for-images-in-public)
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