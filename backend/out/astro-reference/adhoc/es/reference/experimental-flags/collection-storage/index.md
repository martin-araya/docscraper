---
title: Almacenamiento experimental de colecciones | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags/collection-storage
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:10.665794Z'
content_hash: 27ac2a041f6b1bff8278622a8e7fe820fa4ca8602f95e8027dd492c56fe65488
breadcrumbs: []
parent: null
order: 163
license: null
source_type: file
extracted_at: '2026-11-30T21:40:10.665794+00:00'
---

# Almacenamiento experimental de colecciones <a id="_top"></a>

**Tipo:** `` "single-file" | "chunked" | { type: "chunked", chunkSize: number } ``  

**Por defecto:** `"single-file"`

	**Agregado en:**
	`astro@7.1.0`
	
	

Esta funcionalidad experimental te permite cambiar cómo se almacenan los datos de las colecciones de contenido.
Por defecto, Astro almacena estos datos en un único archivo en `.astro/data-store.json`. Cuando se establece en `"chunked"`, Astro divide los datos en múltiples archivos dentro de la carpeta `.astro/data-store/`.
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";
export default defineConfig({  experimental: {    collectionStorage: "chunked"  }});
```

En el modo fragmentado (`chunked`), los archivos se dividen en múltiples fragmentos. Astro crea un nuevo fragmento cuando el fragmento actual es mayor a 20 MB.
Alternativamente, puedes cambiar el límite. Esto es útil si tienes límites particulares establecidos por tu runtime o host.
El siguiente ejemplo reduce el límite a 1 MB:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";
export default defineConfig({  experimental: {    collectionStorage: {      type: "chunked",      chunkSize: 1024 * 1024    }  }});
```

Esta opción se recomienda al desplegar en plataformas que tienen un límite de tamaño para recursos individuales.
Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)