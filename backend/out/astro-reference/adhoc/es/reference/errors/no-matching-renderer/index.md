---
title: No matching renderer found. | Docs
source_url: https://docs.astro.build/es/reference/errors/no-matching-renderer
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:52.758704Z'
content_hash: 31a22b6c9f815f0f5c2da640a41d6391eab00c9e46976fa9204ab9833d9b8cec
breadcrumbs: []
parent: null
order: 120
license: null
source_type: file
extracted_at: '2026-11-30T21:39:52.758704+00:00'
---

# No matching renderer found. <a id="_top"></a>

>
> No se puede renderizar el `COMPONENT_NAME`. Hay renderizadores `RENDERER_COUNT` configurados en tu archivo `astro.config.mjs`, pero ninguno pudo renderizar `COMPONENT_NAME` en el servidor.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Ninguna de las integraciones instaladas pudo renderizar el componente que importó. Asegúrate de instalar la integración adecuada para el tipo de componente que intenta incluir en su página.
Para archivos JSX/TSX, [@astrojs/react](/es/guides/integrations-guide/react/), [@astrojs/preact](/es/guides/integrations-guide/preact/) o [@astrojs/ solid-js (EN)](/es/guides/integrations-guide/solid-js/). Para archivos Vue y Svelte, se pueden usar las integraciones [@astrojs/vue (EN)](/es/guides/integrations-guide/vue/) y [@astrojs/svelte (EN)](/es/guides/integrations-guide/svelte/) respectivamente
**Ver también:**
- [Componentes de framework](/es/guides/framework-components/)
- [Frameworks oficiales](/es/guides/integrations/#integraciones-oficiales)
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