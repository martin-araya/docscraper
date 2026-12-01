---
title: Expected image options, not an ESM-imported image. | Docs
source_url: https://docs.astro.build/es/reference/errors/expected-not-esmimage
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:00.099255Z'
content_hash: ad1ee5156ee5d1824a461c4c98c95b0311518ccad0f78938787bebc2f4489a28
breadcrumbs: []
parent: null
order: 54
license: null
source_type: file
extracted_at: '2026-11-30T21:40:00.099255+00:00'
---

# Expected image options, not an ESM-imported image. <a id="_top"></a>

>
> **ExpectedNotESMImage**: Una imagen importada con ESM no se puede pasar directamente a `getImage()`. En su lugar, pasa un objeto con la imagen en la propiedad `src`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Una imagen importada con ESM no se puede pasar directamente a `getImage()`. En su lugar, pasa un objeto con la imagen en la propiedad `src`.
```diff
import { getImage } from "astro:assets";import myImage from "../assets/my_image.png"; const optimizedImage = await getImage( myImage ); const optimizedImage = await getImage({ src: myImage });
```

**Ver también:**
- [Imágenes](/es/guides/images/)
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