---
title: Destino de redirección no válido. | Docs
source_url: https://docs.astro.build/es/reference/errors/invalid-redirect-destination
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:06.256965Z'
content_hash: c7c4eeeec2e6dbf7e0f059e87672280eb5064509f4a438cc0988047b973eb2b8
breadcrumbs: []
parent: null
order: 89
license: null
source_type: file
extracted_at: '2026-11-30T21:40:06.256965+00:00'
---

# Destino de redirección no válido. <a id="_top"></a>

>
> **Ejemplo de mensaje de error:**  

InvalidRedirectDestination: The redirect from “/posts” to “/blog” is invalid. The destination “/blog” does not match any existing route in your project.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

El destino de una redirección dinámica debe coincidir con un patrón de ruta existente e incluir
todos los parámetros dinámicos de la ruta de origen.
Este error se produce cuando una redirección con parámetros dinámicos apunta a un destino
que no se corresponde con ninguna página de tu proyecto, o cuando la ruta de destino
tiene menos parámetros dinámicos que la ruta de origen.
**Ver también:**
- [Redirecciones configuradas](/es/guides/routing/#redireccionamientos-configurados)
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