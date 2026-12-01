---
title: Se deben importar las imágenes locales. | Docs
source_url: https://docs.astro.build/es/reference/errors/local-image-used-wrongly
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:05.489995Z'
content_hash: 102b530d4f5482a5dade233caa3a85a9869d95da680c459ad07c548af57d7bcc
breadcrumbs: []
parent: null
order: 93
license: null
source_type: file
extracted_at: '2026-11-30T21:40:05.489995+00:00'
---

# Se deben importar las imágenes locales. <a id="_top"></a>

>
> **LocalImageUsedWrongly**: `Image`’s and `getImage`’s `src` parameter must be an imported image or a URL, it cannot be a string filepath. Received `IMAGE_FILE_PATH`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Cuando se utilizan los servicios de imagen predeterminados, el parámetro `src` de `Image` y `getImage` debe ser una imagen importada o una URL, no puede ser una cadena de caracteres con una ruta de archivo.
Para imágenes locales de colecciones de contenido, puedes usar el [helper de esquema image()](/es/guides/images/#im%C3%A1genes-en-colecciones-de-contenido) para resolver las imágenes.
```text
---import { Image } from 'astro:assets';import myImage from '../my_image.png';---
<!-- BIEN: `src` es la imagen completa importada. --><Image src={myImage} alt="Imagen genial" />
<!-- BIEN: `src` es una URL. --><Image src="https://example.com/my_image.png" alt="Imagen genial" />
<!-- MAL: `src` es la ruta `src` de la imagen en lugar de la imagen completa. --><Image src={myImage.src} alt="Imagen genial" />
<!-- MAL: `src` es una cadena de caracteres con una ruta de archivo. --><Image src="../my_image.png" alt="Imagen genial" />
```

**Ver también:**
- [Images](/es/guides/images/)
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