---
title: Prerenderizado experimental en paralelo | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags/parallel-prerender
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:07.963814Z'
content_hash: a8ec307318c4849feff3a332c81198398fdb1b6d64337a066152be03c3710791
breadcrumbs: []
parent: null
order: 166
license: null
source_type: file
extracted_at: '2026-11-30T21:40:07.963814+00:00'
---

# Prerenderizado experimental en paralelo <a id="_top"></a>

**Tipo:** `` boolean | { workers?: number } ``  

**Por defecto:** `false`

	**Agregado en:**
	`astro@7.4.0`
	Nuevo
	

Esta funcionalidad experimental hace que `` astro build `` renderice tus páginas estáticas en paralelo, utilizando múltiples núcleos de CPU a la vez en lugar de uno solo. En sitios con muchas páginas, esto puede reducir significativamente los tiempos de compilación.
Para habilitar el prerenderizado en paralelo, añade la opción a tu configuración de Astro:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";
export default defineConfig({  experimental: {    parallelPrerender: true,  },});
```

## Elegir el número de workers <a id="elegir-el-número-de-workers"></a>
[Sección titulada «Elegir el número de workers»](#elegir-el-número-de-workers)

Por defecto, Astro utiliza todos los núcleos de CPU disponibles excepto uno. Para usar menos, establece `workers` en el número de núcleos de CPU que Astro debe usar:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";
export default defineConfig({  experimental: {    parallelPrerender: {      workers: 4,    },  },});
```

Cada worker adicional aumenta la memoria utilizada por tu compilación. Si tu compilación se queda sin memoria, o no se vuelve más rápida, prueba con un número menor.
## Limitaciones <a id="limitaciones"></a>
[Sección titulada «Limitaciones»](#limitaciones)

El prerenderizado en paralelo tiene actualmente las siguientes limitaciones:
- Las páginas renderizadas en paralelo no comparten variables a nivel de módulo. Por ejemplo, un valor almacenado en caché en una variable mientras se renderiza una página puede no estar necesariamente disponible al renderizar otra.
- Las páginas cuyas props de [`getStaticPaths()` (EN)](/es/reference/routing-reference/#getstaticpaths) contengan valores no serializables como funciones o instancias de clase no se pueden renderizar en paralelo.
- Esta funcionalidad no tiene efecto cuando tu adaptador proporciona su propia forma de prerenderizar páginas. Entre los adaptadores oficiales, esto solo se aplica a [`@astrojs/cloudflare` (EN)](/es/guides/integrations-guide/cloudflare/). Astro registra una advertencia durante la compilación cuando se ignora la opción.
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