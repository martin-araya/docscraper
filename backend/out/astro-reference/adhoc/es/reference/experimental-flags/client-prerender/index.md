---
title: Prerenderizado experimental del cliente | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags/client-prerender
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:00.641724Z'
content_hash: 3dcf6c7a1a880363df87630c6b1957d50979b9dfc215220bfd7a51192b904a3f
breadcrumbs: []
parent: null
order: 162
license: null
source_type: file
extracted_at: '2026-11-30T21:40:00.641724+00:00'
---

# Prerenderizado experimental del cliente <a id="_top"></a>

**Tipo:** `boolean`  

**Predeterminado:** `false`

	**Agregado en:**
	`astro@4.2.0`
	
	

Habilita el prerenderizado de tus páginas prefetched en el cliente en navegadores compatibles.
Esta función utiliza la experimental [API Web de Reglas de Especulación](https://developer.mozilla.org/es/docs/Web/API/Speculation_Rules_API) y mejora el comportamiento predeterminado de `prefetch` globalmente para prerenderizar enlaces en el cliente.
Es posible que desees revisar los [posibles riesgos al prerenderizar en el cliente](https://developer.mozilla.org/es/docs/Web/API/Speculation_Rules_API#unsafe_prefetching) antes de habilitar esta función.
Habilita el prerenderizado del lado del cliente en tu `astro.config.mjs` junto con las opciones de configuración de `prefetch` deseadas:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  prefetch: {    prefetchAll: true,    defaultStrategy: 'viewport',  },  experimental: {    clientPrerender: true,  },});
```

Continúa usando el atributo `data-astro-prefetch` en cualquier enlace `` <a /> `` en tu sitio para optar por el prefetching.
En lugar de agregar una etiqueta `<link>` al encabezado del documento o buscar la página con JavaScript, se agregará una etiqueta `<script>` con las reglas de especulación correspondientes.
El prerenderizado del lado del cliente requiere compatibilidad con el navegador. Si la API de Reglas de Especulación no es compatible, `prefetch` recurrirá a la estrategia compatible.
Consulta la [Guía de Prefetch](/es/guides/prefetch/) para obtener más opciones y uso de `prefetch`.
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