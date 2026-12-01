---
title: Formato de imagen no soportado. | Docs
source_url: https://docs.astro.build/es/reference/errors/unsupported-image-format
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:53.736439Z'
content_hash: 123f908036bc714928dbbdddb84242fcff5f965cdf0d51c162db008bf5bf7994
breadcrumbs: []
parent: null
order: 159
license: null
source_type: file
extracted_at: '2026-11-30T21:39:53.736439+00:00'
---

# Formato de imagen no soportado. <a id="_top"></a>

>
> **UnsupportedImageFormat**: Received unsupported format `FORMAT` from `IMAGE_PATH`. Currently only SUPPORTED\_FORMATS.JOIN(’, ’) are supported by our image services.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Los servicios integrados de imagen no tienen soporte para optimizar todos los formatos de imagen.
Para formatos no admitidos como los GIFs, puedes usar una etiqueta `img` directamente:
```text
---import rocket from '../assets/images/rocket.gif';---
<img src={rocket.src} width={rocket.width} height={rocket.height} alt="Un cohete en el espacio." />
```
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