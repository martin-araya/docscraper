---
title: Se esperaba que src fuera una imagen. | Docs
source_url: https://docs.astro.build/es/reference/errors/expected-image
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:10.367561Z'
content_hash: aaa136695bf975b3051a4cf6c25dace2d390f017764b8eb52c254fb8a66d4322
breadcrumbs: []
parent: null
order: 53
license: null
source_type: file
extracted_at: '2026-11-30T21:40:10.367561+00:00'
---

# Se esperaba que src fuera una imagen. <a id="_top"></a>

>
> **ExpectedImage**: Se esperaba que la propiedad `src` de `getImage` o `` <Image /> `` fuera o bien una imagen importada como ESM o una cadena de texto con la ruta de una imagen remota. Se recibió `SRC` (tipo: `TYPEOF_OPTIONS`).  
  
Se recibieron todas las opciones serializadas: `FULL_OPTIONS`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

La propiedad `src` de la imagen no es válida. El componente Image requiere que el atributo `src` sea una imagen que se haya importado con ESM o una cadena de texto. Esto también es válido para el primer parámetro de `getImage()`.
```text
---import { Image } from "astro:assets";import myImage from "../assets/my_image.png";---
<Image src={myImage} alt="..." /><Image src="https://example.com/logo.png" width={300} height={300} alt="..." />
```

En la mayoría de los casos, este error ocurre cuando el valor pasado a `src` es undefined.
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