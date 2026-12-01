---
title: No se pudo encontrar Sharp. | Docs
source_url: https://docs.astro.build/es/reference/errors/missing-sharp
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:06.403761Z'
content_hash: b9cf55fa0e836b8403ae58a0b6248ea7dd7ff73fd7cb433c4d3c63dafb7abe98
breadcrumbs: []
parent: null
order: 111
license: null
source_type: file
extracted_at: '2026-11-30T21:40:06.403761+00:00'
---

# No se pudo encontrar Sharp. <a id="_top"></a>

>
> **MissingSharp**: No se pudo encontrar Sharp. Instala Sharp (`sharp`) manualmente en tu proyecto o migra a otro servicio de imagen.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Sharp es el servicio de imagen predeterminado utilizado para `astro:assets`. Cuando se utiliza un [administrador de paquetes estricto](https://pnpm.io/pnpm-vs-npm#npms-flat-tree) como pnpm, Sharp debe instalarse manualmente en tu proyecto para utilizar el procesamiento de imágenes.
Si no estás usando `astro:assets` para procesar imágenes y no deseas instalar Sharp, puedes configurar el siguiente servicio de imagen para que no realice ningún procesamiento:
```js
import { defineConfig, passthroughImageService } from "astro/config";export default defineConfig({ image: {   service: passthroughImageService(), },});
```

**Ver también:**
- [Servicio de Imágenes Predeterminado](/es/guides/images/#servicio-de-imagen-predeterminado)
- [API de Servicios de Imágenes (EN)](/es/reference/image-service-reference/)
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