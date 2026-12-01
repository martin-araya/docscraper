---
title: Opciones de imagen esperadas. | Docs
source_url: https://docs.astro.build/es/reference/errors/expected-image-options
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:07.347480Z'
content_hash: e47f2e0773a46af598e7cd8ad81adfa07dbaa250822308bd199e89c47eb2c176
breadcrumbs: []
parent: null
order: 52
license: null
source_type: file
extracted_at: '2026-11-30T21:40:07.347480+00:00'
---

# Opciones de imagen esperadas. <a id="_top"></a>

>
> **ExpectedImageOptions**: Expected `getImage()` parameter to be an object. Received `OPTIONS`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El primer parámetro de `getImage()` debería ser un objeto con las diferentes propiedades que se aplicarán a tu imagen.
```ts
import { getImage } from 'astro:assets';import myImage from '../assets/my_image.png';
const optimizedImage = await getImage({ src: myImage, width: 300, height: 300 });
```

En la mayoría de los casos, este error se produce porque los parámetros se han pasado directamente en lugar de dentro de un objeto.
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