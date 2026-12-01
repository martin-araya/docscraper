---
title: No puedes usar la función actual con la estrategia actual. | Docs
source_url: https://docs.astro.build/es/reference/errors/incorrect-strategy-for-i18n
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:09.966790Z'
content_hash: a0d2e1f25f53e4a1c52ed200ec25341c6e00eaefbcea0247468319353b5ce9e4
breadcrumbs: []
parent: null
order: 75
license: null
source_type: file
extracted_at: '2026-11-30T21:40:09.966790+00:00'
---

# No puedes usar la función actual con la estrategia actual. <a id="_top"></a>

>
> **IncorrectStrategyForI18n**: The function `FUNCTION_NAME` can only be used when the `i18n.routing.strategy` is set to `"manual"`.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Algunas funciones de internacionalización sólo están disponibles cuando el enrutamiento de Astro está deshabilitado por la configuración `` i18n.routing: "manual" ``.
**Ver también:**
- [Enrutamiento con `i18n` (EN)](/es/guides/internationalization/#routing)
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