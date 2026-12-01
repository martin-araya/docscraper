---
title: No client entrypoint specified in renderer. | Docs
source_url: https://docs.astro.build/es/reference/errors/no-client-entrypoint
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:03.804018Z'
content_hash: e07f747090a6366f0528bd6bd888ef659e9195b4c9c8d583fa8fd119498324d8
breadcrumbs: []
parent: null
order: 115
license: null
source_type: file
extracted_at: '2026-11-30T21:40:03.804018+00:00'
---

# No client entrypoint specified in renderer. <a id="_top"></a>

>
> **NoClientEntrypoint**: El componente `COMPONENT_NAME` tiene una directiva `client:CLIENT_DIRECTIVE`, pero `RENDERER_NAME` no proporcionó ningún punto de entrada del cliente.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Astro intentó hidratar un componente en el cliente, pero el renderizador utilizado no proporciona un punto de entrada del cliente para hidratar.
**Ver también:**
- [Opción addRenderer (EN)](/es/reference/integrations-reference/#addrenderer-option)
- [Hidratando componentes de framework](/es/guides/framework-components/#hidrataci%C3%B3n-de-componentes-interactivos)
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