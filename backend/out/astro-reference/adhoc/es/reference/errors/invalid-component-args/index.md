---
title: Invalid component arguments. | Docs
source_url: https://docs.astro.build/es/reference/errors/invalid-component-args
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:00.985029Z'
content_hash: 93c19063584a260bb172d7d9284cd465b02f95a7969e5c4466b37638b54ebd0b
breadcrumbs: []
parent: null
order: 76
license: null
source_type: file
extracted_at: '2026-11-30T21:40:00.985029+00:00'
---

# Invalid component arguments. <a id="_top"></a>

>
> **Mensaje de error de ejemplo:**  

InvalidComponentArgs: Invalid arguments passed to `<MyAstroComponent>` component.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Los componentes de Astro no pueden ser renderizados manualmente a través de una llamada a una función, como por ejemplo `Component()` o `{items.map(Component)}`. Preferiblemente usa la sintaxis de un componente `` <Component /> `` o `` {items.map(item => <Component {...item} />)} ``.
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