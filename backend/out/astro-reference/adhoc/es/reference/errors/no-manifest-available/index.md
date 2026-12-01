---
title: No hay ningún manifiesto disponible. | Docs
source_url: https://docs.astro.build/es/reference/errors/no-manifest-available
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:52.718137Z'
content_hash: 27cd1dec0dfc4c26008a09eaef535719f521121d7d0b6288c0257688070e9db5
breadcrumbs: []
parent: null
order: 118
license: null
source_type: file
extracted_at: '2026-11-30T21:39:52.718137+00:00'
---

# No hay ningún manifiesto disponible. <a id="_top"></a>

>
> Se llamó a `` new FetchState(request) `` fuera de un servidor de Astro, por lo que no hay ningún manifiesto disponible.

## ¿Qué salió mal? <a id="qué-salió-mal"></a>
[Sección titulada «¿Qué salió mal?»](#qué-salió-mal)

`` new FetchState(request) `` solo se puede usar dentro de un servidor de Astro — la salida del servidor compilado o el servidor de desarrollo — donde Astro proporciona el manifiesto que describe tu sitio. Este error significa que fue llamado en otro lugar, por ejemplo, en un script básico de Node que importa `astro/fetch`.
Si este error ocurre dentro de un servidor compilado con Astro, por favor [abre una incidencia](https://astro.build/issues/).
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