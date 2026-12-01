---
title: Intellisense Experimental para colecciones de contenido | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags/content-intellisense
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:03.297815Z'
content_hash: 116d51023e033a5e5f2b405057af7ea8ba4a9023d3379745e3f0d651d8e7a923
breadcrumbs: []
parent: null
order: 164
license: null
source_type: file
extracted_at: '2026-11-30T21:40:03.297815+00:00'
---

# Intellisense Experimental para colecciones de contenido <a id="_top"></a>

**Tipo:** `boolean`  

**Predeterminado:** `false`

	**Agregado en:**
	`astro@4.14.0`
	
	

Habilita las funciones de Intellisense (por ejemplo, autocompletado de código, sugerencias rápidas) para las entradas de tu colección de contenido en editores compatibles.
Cuando está habilitada, esta función generará y agregará esquemas JSON al directorio `.astro` en tu proyecto. Estos archivos pueden ser utilizados por el servidor de lenguaje Astro para proporcionar Intellisense dentro de los archivos de contenido (`.md`, `.mdx`, `.mdoc`).
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  experimental: {    contentIntellisense: true,  },});
```

Para usar esta función con la extensión de Astro VS Code, también debes habilitar la opción `astro.content-intellisense` en tu configuración de VS Code. Para los editores que utilizan el servidor de lenguaje Astro directamente, pasa el parámetro de inicialización `` contentIntellisense: true `` para habilitar esta función.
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