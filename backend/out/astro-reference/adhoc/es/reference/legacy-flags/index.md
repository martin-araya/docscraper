---
title: Banderas heredadas | Docs
source_url: https://docs.astro.build/es/reference/legacy-flags
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:05.658052Z'
content_hash: 28a244a03371b182a5ebc72e57d943dbbc45ec4849a044b2414e00e5a499c956
breadcrumbs: []
parent: null
order: 172
license: null
source_type: file
extracted_at: '2026-11-30T21:40:05.658052+00:00'
---

# Banderas heredadas <a id="_top"></a>

Para ayudar a algunos usuarios a migrar entre versiones de Astro, ocasionalmente introducimos banderas `legacy`.
Estas banderas te permiten optar por un comportamiento obsoleto o desactualizado de Astro en la última versión, para que puedas seguir actualizando y aprovechando las nuevas versiones de Astro hasta que puedas actualizar completamente el código de tu proyecto.
## collectionsBackwardsCompat <a id="collectionsbackwardscompat"></a>
[Sección titulada «collectionsBackwardsCompat»](#collectionsbackwardscompat)

**Tipo:** `boolean`  

**Predeterminado:** `false`

	**Agregado en:**
	`astro@6.0.0`
	
	

Proporciona compatibilidad con versiones anteriores de forma temporal para proyectos que no pueden migrar a la API de Content Layer introducida en v5.0.
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";
export default defineConfig({  legacy: {    collectionsBackwardsCompat: true,  },});
```

Cuando está habilitado, conserva las siguientes características de colecciones de contenido heredadas de v4:
- Permite la ubicación heredada del archivo de configuración: `src/content/config.ts`
- Permite colecciones sin loaders explícitos (se envuelve automáticamente con el loader glob)
- Admite `` type: 'content' `` y `` type: 'data' `` sin loaders
- Conserva la API de entrada heredada: `entry.slug` y `entry.render()`
- Utiliza IDs de entrada basados en rutas en lugar de IDs basados en slugs

Este es un asistente de migración temporal. Migra las colecciones a la API de Content Layer y luego deshabilita esta opción.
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