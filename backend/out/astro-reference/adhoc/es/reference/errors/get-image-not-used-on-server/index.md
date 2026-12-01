---
title: getImage() debe usarse en el servidor. | Docs
source_url: https://docs.astro.build/es/reference/errors/get-image-not-used-on-server
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:01.041774Z'
content_hash: d4a31bd05fd9fa35c1c55b2f86bb41944bd74a9358125ab6bfa2e6d272d4cf70
breadcrumbs: []
parent: null
order: 65
license: null
source_type: file
extracted_at: '2026-11-30T21:40:01.041774+00:00'
---

# getImage() debe usarse en el servidor. <a id="_top"></a>

>
> **GetImageNotUsedOnServer**: `getImage()` should only be used on the server. To use images on the client, render the `src` from `getImage()` during the server render, then pass it to the client for usage.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La función `getImage()` solo está disponible en el servidor. Para usar imágenes en el cliente, renderiza el `src` de `getImage()` durante el renderizado del servidor para usarlo en scripts del cliente, o utiliza una etiqueta `<img>` estándar.
```text
---import { getImage } from 'astro:assets';import myImage from '../assets/my_image.png';
const optimizedImage = await getImage({ src: myImage, width: 300 });---
<script define:vars={{ imageSrc: optimizedImage.src }}>  // Usa imageSrc en codigo del cliente  document.getElementById('myImage').src = imageSrc;</script>
```

**Ver también:**
- [Imágenes](/es/guides/images/)
- [`getImage()`](/es/reference/modules/astro-assets/#getimage)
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