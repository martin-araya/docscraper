---
title: Configuración conflictiva de la consulta de caché. | Docs
source_url: https://docs.astro.build/es/reference/errors/cache-query-config-conflict
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:07.140910Z'
content_hash: f4d9da97f84214b4b78915bf1d35c82a06966a1d2bc8b78583963fb0d560619a
breadcrumbs: []
parent: null
order: 24
license: null
source_type: file
extracted_at: '2026-11-30T21:40:07.140910+00:00'
---

# Configuración conflictiva de la consulta de caché. <a id="_top"></a>

>
> `query.include` y `query.exclude` no pueden usarse juntos.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

Las opciones `query.include` y `query.exclude` del proveedor de caché en memoria son mutuamente excluyentes.
Usa `include` para permitir explícitamente parámetros de consulta que afectan a la clave de caché, o `exclude` para bloquear parámetros.
Cuando se establece `include`, todos los demás parámetros se ignoran automáticamente.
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